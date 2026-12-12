"""Paper algorithms. Learners receive only K, T, allowed calibration and feedback.

See IMPLEMENTATION_NOTES.md for the AdaR-UCB pseudocode inconsistency.
"""
from bisect import bisect_left, bisect_right, insort
from dataclasses import dataclass, asdict
import math
import numpy as np
from scipy.optimize import brentq
from .distributions import validate_epsilon


class NumericalError(RuntimeError):
    pass


def argmax(values, rng, tie_break="first"):
    a = np.asarray(values)
    if np.any(np.isnan(a)):
        raise NumericalError("NaN in selection scores")
    ties = np.flatnonzero(a == np.max(a))
    if tie_break == "first":
        return int(ties[0])
    if tie_break == "random":
        return int(rng.choice(ties))
    raise ValueError("tie_break must be 'first' or 'random'")


def median_of_means(samples, blocks):
    x = np.asarray(samples, dtype=float)
    if not isinstance(blocks, (int, np.integer)) or not 1 <= blocks <= len(x):
        raise ValueError("MoM needs an integer block count in [1,n]")
    size = len(x) // blocks
    means = x[:blocks * size].reshape(blocks, size).mean(axis=1)
    index = (blocks - 1) // 2  # ceil(B/2)-1, lower median for even B.
    return float(np.partition(means, index)[index])


@dataclass(frozen=True)
class ETCSchedule:
    alpha: float
    q: float
    beta: float
    blocks: int
    exploration_length: int
    block_coefficient: float
    budget_multiplier: float


def etc_schedule(k, horizon, *, epsilon=None, order_free=False, alpha=None, q=None,
                 block_coefficient=8.0, budget_multiplier=1.0):
    if k < 1 or horizon < 1:
        raise ValueError("K and T must be positive")
    if order_free:
        if epsilon is not None or alpha is not None or q is not None:
            raise ValueError("Order-free ETC must not receive true epsilon or exponent overrides")
        e, alpha, q = 1.0, 2/3, 1/3
    else:
        validate_epsilon(epsilon)
        e = epsilon
        lower = (1 + e) / (1 + 2 * e)
        alpha = lower if alpha is None else alpha
        q = e / (1 + 2 * e) if q is None else q
        if not lower <= alpha < 1 or not 0 <= q <= e / (1 + 2 * e):
            raise ValueError("ETC alpha or q outside the paper's admissible range")
    if not (math.isfinite(block_coefficient) and block_coefficient > 0
            and math.isfinite(budget_multiplier) and budget_multiplier > 0):
        raise ValueError("ETC block coefficient and budget multiplier must be positive finite numbers")
    # Use the explicit balanced exponent to avoid a floating error at integer ceilings.
    beta = (1 + e) / (1 + 2 * e) if alpha == (1 + e)/(1 + 2*e) else (1-alpha)*(1+e)/e
    b = max(1, math.ceil(block_coefficient * (math.log(k) + 3 * math.log(horizon))))
    length = min(horizon, k*b + math.ceil(budget_multiplier * k**q * horizon**beta))
    return ETCSchedule(alpha, q, beta, b, length, block_coefficient, budget_multiplier)


class AdaRETC:
    pull_size = 1

    def __init__(self, k, horizon, rng, *, epsilon=None, order_free=False,
                 alpha=None, q=None, block_coefficient=8.0, budget_multiplier=1.0,
                 tie_break="first"):
        self.k, self.horizon, self.rng = k, horizon, rng
        self.schedule = etc_schedule(k, horizon, epsilon=epsilon, order_free=order_free,
                                     alpha=alpha, q=q, block_coefficient=block_coefficient,
                                     budget_multiplier=budget_multiplier)
        self.tie_break = tie_break
        self.t, self.committed_arm, self.estimates = 0, None, None
        self.samples = [[] for _ in range(k)]

    def select(self):
        if self.t < self.schedule.exploration_length:
            return self.t % self.k
        if self.committed_arm is None:
            self.estimates = [median_of_means(s, self.schedule.blocks) for s in self.samples]
            self.committed_arm = argmax(self.estimates, self.rng, self.tie_break)
        return self.committed_arm

    def observe(self, arm, rewards):
        if self.t < self.schedule.exploration_length:
            self.samples[arm].extend(rewards)
        self.t += len(rewards)

    def diagnostics(self):
        return {**asdict(self.schedule), "committed_arm": self.committed_arm,
                "entered_commitment": self.committed_arm is not None,
                "estimates": self.estimates,
                "discarded_samples": [len(s) % self.schedule.blocks for s in self.samples]
                if self.estimates is not None else None}


class SortedMoments:
    """Sorted observations and incrementally maintained prefix moments.

    Insertion shifts contiguous NumPy slices; capacity grows geometrically.
    Queries are logarithmic, with no repeated Python-list conversions.
    """
    def __init__(self):
        self.values = []
        self.prefix = np.zeros(16, dtype=np.longdouble)
        self.squares = np.zeros(16, dtype=np.longdouble)

    def append(self, value):
        value = float(value)
        if not math.isfinite(value):
            raise NumericalError("Nonfinite observed reward")
        n = len(self.values)
        index = bisect_right(self.values, value)
        if n+2 > len(self.prefix):
            prefix = np.empty(2*len(self.prefix), dtype=np.longdouble)
            squares = np.empty_like(prefix)
            prefix[:n+1], squares[:n+1] = self.prefix[:n+1], self.squares[:n+1]
            self.prefix, self.squares = prefix, squares
        square = np.longdouble(value)*value
        self.prefix[index+2:n+2] = self.prefix[index+1:n+1]+value
        self.squares[index+2:n+2] = self.squares[index+1:n+1]+square
        self.prefix[index+1] = self.prefix[index]+value
        self.squares[index+1] = self.squares[index]+square
        if not np.isfinite(self.prefix[n+1]) or not np.isfinite(self.squares[n+1]):
            raise NumericalError("Overflow in observed reward moments")
        self.values.insert(index, value)

    def snapshot(self):
        n = len(self.values)
        return self.values, self.prefix[:n+1], self.squares[:n+1]


def trimming_threshold(data, target, residual_tolerance=1e-9):
    """Exact piecewise solution of Eq. (13), target=c*log(delta^-1).

    On each interval between observed magnitudes, the equation is
    prefix_squares/M^2 + count_above = target. Binary search identifies
    that interval. None denotes nonexistence, never a finite replacement.
    """
    values = data.values
    n = len(values)
    zeros = bisect_right(values, 0.0)
    if target <= 0 or n - zeros <= target:
        return None
    if values[zeros] == values[-1]:
        # Exact solution for a single nonzero magnitude (including spikes).
        root = values[-1]*math.sqrt((n-zeros)/target)
        if not math.isfinite(root):
            raise NumericalError("Nonfinite trimming threshold")
        return root
    values, _, squares = data.snapshot()
    low, high = zeros, n
    while low < high:
        middle = (low + high) // 2
        value = np.longdouble(values[middle])
        f = squares[middle+1] / value / value + (n-middle-1) - target
        if f >= 0:
            low = middle + 1
        else:
            high = middle
    count = low
    denominator = np.longdouble(target) - (n-count)
    if denominator <= 0:
        raise NumericalError("Invalid interval in trimming-threshold solve")
    root = float(np.sqrt(squares[count] / denominator))
    if not math.isfinite(root) or root <= 0:
        raise NumericalError("Nonfinite/nonpositive trimming threshold")
    j = bisect_right(values, root)
    residual = float(squares[j] / np.longdouble(root) / root + (n-j) - target)
    if abs(residual) > residual_tolerance * max(1, target):
        raise NumericalError(f"Trimming-threshold equation residual {residual}")
    return root


def trimmed_statistics(data, threshold):
    a = data.values
    n = len(a)
    if n < 2:
        raise NumericalError("Trimmed sample variance requires at least two observations")
    if a[0] == a[-1]:
        return (a[0] if abs(a[0]) <= threshold else 0.0), 0.0
    a, sums, squares = data.snapshot()
    lo, hi = bisect_left(a, -threshold), bisect_right(a, threshold)
    total, total_sq = sums[hi]-sums[lo], squares[hi]-squares[lo]
    centered = total_sq - total*total/n
    # Only eliminate a negative value consistent with floating roundoff.
    bound = 32*np.finfo(np.longdouble).eps*max(1, abs(total_sq), abs(total*total/n))
    if centered < -bound:
        raise NumericalError("Negative trimmed variance beyond roundoff tolerance")
    return float(total/n), float(max(0, centered)/(n-1))


class AdaRUCB:
    pull_size = 2

    def __init__(self, k, horizon, rng, *, c=(1+math.sqrt(2))**2,
                 confidence_multiplier=10.0, delta_power=3.0,
                 residual_tolerance=1e-9, tie_break="first"):
        if not c > 2 or confidence_multiplier <= 0 or delta_power <= 0 or residual_tolerance <= 0:
            raise ValueError("Invalid AdaR-UCB constants")
        self.k, self.horizon, self.rng = k, horizon, rng
        self.c, self.confidence_multiplier, self.delta_power = c, confidence_multiplier, delta_power
        self.residual_tolerance, self.tie_break = residual_tolerance, tie_break
        self.mean_data = [SortedMoments() for _ in range(k)]
        self.threshold_data = [SortedMoments() for _ in range(k)]
        self.counts = np.zeros(k, dtype=int)
        self.tau, self.forced_selections, self.odd_tail_arm = 1, 0, None
        self.threshold_nonexistence = np.zeros(k, dtype=int)

    def indices(self):
        result = np.full(self.k, np.inf)
        log_inverse_delta = self.delta_power * math.log(self.tau)
        for arm in range(self.k):
            if self.counts[arm] < 2:
                self.threshold_nonexistence[arm] += 1
                continue
            threshold = trimming_threshold(self.threshold_data[arm], self.c*log_inverse_delta,
                                           self.residual_tolerance)
            if threshold is None:
                self.threshold_nonexistence[arm] += 1
                continue
            mean, variance = trimmed_statistics(self.mean_data[arm], threshold)
            n = self.counts[arm]
            result[arm] = (mean + math.sqrt(2*variance*log_inverse_delta/n)
                           + self.confidence_multiplier*threshold*log_inverse_delta/n)
        return result

    def select(self):
        scores = self.indices()
        arm = argmax(scores, self.rng, self.tie_break)
        self.forced_selections += int(math.isinf(scores[arm]))
        return arm

    def observe(self, arm, rewards):
        if len(rewards) == 1:
            self.odd_tail_arm = arm
            return  # Final unpaired reward; no next index will be evaluated.
        if len(rewards) != 2:
            raise ValueError("AdaR-UCB observes exactly a pair, except at an odd final horizon")
        self.mean_data[arm].append(rewards[0])
        self.threshold_data[arm].append(abs(rewards[1]))
        self.counts[arm] += 1
        self.tau += 1

    def diagnostics(self):
        return {"paired_selections": int(self.counts.sum()), "pair_counts": self.counts.tolist(),
                "forced_selections": self.forced_selections, "odd_tail_arm": self.odd_tail_arm,
                "threshold_nonexistence": self.threshold_nonexistence.tolist(),
                "existence_guard": "nonzero_count > c * delta_power * log(tau)"}


def ftrl_probabilities(losses, s, *, xtol=1e-12, rtol=1e-12,
                       maxiter=100, optimality_tolerance=1e-9):
    losses = np.asarray(losses, dtype=float)
    if not np.all(np.isfinite(losses)) or not math.isfinite(s) or s <= 0:
        raise NumericalError("FTRL needs finite losses and positive finite S")
    k = len(losses)
    if k == 1:
        return np.ones(1)
    if k == 2:
        # Stable scalar quadratic solution, no iterative solver for two arms.
        difference = (float(losses[0])-float(losses[1])) / s
        magnitude = abs(difference)
        small = 1 / (0.5*magnitude + 1 + 0.5*math.hypot(magnitude, 2))
        x = np.array([small, 1-small] if difference >= 0 else [1-small, small])
    else:
        d = (losses-losses.min()) / s
        if not np.all(np.isfinite(d)):
            raise NumericalError("Overflow in scaled FTRL loss differences")
        root = brentq(lambda r: np.sum(1/(d+r))-1, 1, k,
                      xtol=xtol, rtol=rtol, maxiter=maxiter)
        x = 1/(d+root)
    if not np.all(np.isfinite(x)) or np.any(x <= 0) or abs(x.sum()-1) > optimality_tolerance:
        raise NumericalError("Invalid FTRL simplex solution")
    # Stationarity after subtracting a common loss constant, scale invariant.
    d = (losses-losses.min()) / s
    multipliers = 1/x-d
    if np.ptp(multipliers) > optimality_tolerance * max(1, float(np.max(d))):
        raise NumericalError("FTRL stationarity residual exceeds tolerance")
    return x


class UniINF:
    pull_size = 1

    def __init__(self, k, horizon, rng, *, initial_s=4.0, threshold_divisor=4.0,
                 xtol=1e-12, rtol=1e-12, maxiter=100, optimality_tolerance=1e-9):
        if initial_s <= 0 or threshold_divisor <= 0 or xtol <= 0 or rtol < 4*np.finfo(float).eps or maxiter < 1 or optimality_tolerance <= 0:
            raise ValueError("Invalid uniINF constants or numerical tolerances")
        self.k, self.horizon, self.rng = k, horizon, rng
        self.s, self.threshold_divisor = float(initial_s), threshold_divisor
        self.solver = dict(xtol=xtol, rtol=rtol, maxiter=maxiter,
                           optimality_tolerance=optimality_tolerance)
        self.losses = np.zeros(k)
        self.skipped, self.clipped, self.t = 0, 0, 0
        self.probabilities = np.full(k, 1/k)

    def select(self):
        self.probabilities = ftrl_probabilities(self.losses, self.s, **self.solver)
        if self.k == 2:
            return int(self.rng.random() >= self.probabilities[0])
        return int(self.rng.choice(self.k, p=self.probabilities))

    def observe(self, arm, rewards):
        if len(rewards) != 1:
            raise ValueError("uniINF observes one reward per action")
        loss = -float(rewards[0])
        probability = self.probabilities[arm]
        # Summing other coordinates avoids cancellation when x_i is near 1.
        complement = float(self.probabilities.sum()-probability) if self.k != 2 else float(self.probabilities[1-arm])
        if self.k != 2:
            complement = math.fsum(self.probabilities[j] for j in range(self.k) if j != arm)
        threshold = self.s / (self.threshold_divisor*complement) if complement > 0 else math.inf
        skip = abs(loss) >= threshold
        self.skipped += int(skip)
        self.clipped += int(abs(loss) > threshold)
        if not skip:
            self.losses[arm] += loss/probability
        clipped = max(-threshold, min(threshold, loss))
        if self.horizon > 1:
            self.s = math.hypot(self.s, clipped*complement/math.sqrt(self.k*math.log(self.horizon)))
        self.t += 1
        if not math.isfinite(self.s) or not np.all(np.isfinite(self.losses)):
            raise NumericalError("Nonfinite uniINF update")

    def diagnostics(self):
        return {"final_s": self.s, "skipped_observations": self.skipped,
                "clipped_observations": self.clipped, "cumulative_loss_estimates": self.losses.tolist()}


def make_algorithm(spec, k, horizon, rng, epsilon, calibrations):
    params = dict(spec.get("parameters", {}))
    kind = spec["type"]
    if kind in ("adar_etc_known", "adar_etc_free"):
        profile = calibrations[spec.get("calibration", "theoretical")]
        params = {**profile, **params}
        if spec.get("calibration", "theoretical") == "theoretical" and (
            params["block_coefficient"] != 8 or params["budget_multiplier"] != 1
        ):
            raise ValueError("Theoretical ETC must retain block_coefficient=8 and budget_multiplier=1")
        if kind == "adar_etc_known":
            params["epsilon"] = epsilon
        else:
            if "epsilon" in params:
                raise ValueError("True epsilon may not be passed to order-free ETC")
            params["order_free"] = True
        return AdaRETC(k, horizon, rng, **params)
    if kind == "adar_ucb":
        return AdaRUCB(k, horizon, rng, **params)
    if kind == "uniinf":
        return UniINF(k, horizon, rng, **params)
    raise ValueError(f"Unknown algorithm {kind!r}")
