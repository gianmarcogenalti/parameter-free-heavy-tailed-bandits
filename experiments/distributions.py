"""Small immutable reward distributions; raw moment validation is strict."""
from dataclasses import dataclass, asdict
import math
import numpy as np


def validate_epsilon(epsilon):
    if isinstance(epsilon, bool) or not math.isfinite(epsilon) or not 0 < epsilon <= 1:
        raise ValueError("epsilon must be in (0,1]")


@dataclass(frozen=True)
class RewardDistribution:
    family: str
    parameters: dict

    def __post_init__(self):
        p = self.parameters
        allowed = {
            "pareto": ({"shape", "scale"}, {"shift"}),
            "student_t": ({"df", "location", "scale"}, set()),
            "rare_spike": ({"p", "spike_value", "background_value"}, set()),
            "deterministic": ({"value"}, set()),
        }
        if self.family not in allowed:
            raise ValueError(f"Unknown reward family {self.family!r}")
        required, optional = allowed[self.family]
        if not required <= p.keys() or p.keys() - required - optional:
            raise ValueError(f"Invalid {self.family} parameters: {p}")
        if any(isinstance(v, bool) or not math.isfinite(v) for v in p.values()):
            raise ValueError("Distribution parameters must be finite numbers")
        if self.family == "pareto" and (p["shape"] <= 1 or p["scale"] <= 0):
            raise ValueError("Pareto needs shape>1 and scale>0")
        if self.family == "student_t" and (p["df"] <= 1 or p["scale"] <= 0):
            raise ValueError("Student-t needs df>1 and scale>0")
        if self.family == "rare_spike" and not 0 <= p["p"] <= 1:
            raise ValueError("Spike probability must be in [0,1]")
        if not math.isfinite(self.mean):
            raise ValueError("The analytic reward mean must be finite")

    @property
    def mean(self):
        p = self.parameters
        if self.family == "pareto":
            return p["shape"] * p["scale"] / (p["shape"] - 1) + p.get("shift", 0)
        if self.family == "student_t":
            return float(p["location"])
        if self.family == "rare_spike":
            return p["p"] * p["spike_value"] + (1 - p["p"]) * p["background_value"]
        return float(p["value"])

    def sample(self, rng, size=None):
        p = self.parameters
        if self.family == "pareto":
            return p["scale"] * (1 + rng.pareto(p["shape"], size=size)) + p.get("shift", 0)
        if self.family == "student_t":
            return p["location"] + p["scale"] * rng.standard_t(p["df"], size=size)
        if self.family == "rare_spike":
            return np.where(rng.random(size) < p["p"], p["spike_value"], p["background_value"])
        return float(p["value"]) if size is None else np.full(size, p["value"], dtype=float)

    def validate_moment(self, epsilon):
        validate_epsilon(epsilon)
        boundary = self.parameters.get("shape") if self.family == "pareto" else (
            self.parameters.get("df") if self.family == "student_t" else math.inf
        )
        if 1 + epsilon >= boundary:
            raise ValueError(f"{self.family}: finite (1+epsilon)-moment requires 1+epsilon < {boundary}")

    def metadata(self):
        return {**asdict(self), "mean": self.mean}


def from_spec(spec):
    return RewardDistribution(spec["family"], {k: v for k, v in spec.items() if k != "family"})


def sign_assumption(distributions):
    """Conservative analytic certificate for at least one optimal reward arm."""
    best = max(d.mean for d in distributions)
    optimal = [d for d in distributions if d.mean == best]
    if best > 0:
        return {"status": "violated", "reason": "Optimal mean > 0 violates the tail-sign inequality at M=0."}
    for d in optimal:
        p = d.parameters
        if d.family == "deterministic" and p["value"] <= 0:
            return {"status": "established", "reason": "An optimal arm has nonpositive support."}
        if d.family == "rare_spike" and all(
            v <= 0 for v, prob in [(p["spike_value"], p["p"]), (p["background_value"], 1-p["p"])] if prob > 0
        ):
            return {"status": "established", "reason": "An optimal arm has nonpositive support."}
        if d.family == "student_t" and p["location"] <= 0:
            return {"status": "established", "reason": "Symmetric unimodal density shifted to nonpositive location has f(-x)>=f(x), x>0."}
    return {"status": "not_established", "reason": "No analytic tail-sign certificate implemented for this optimal distribution."}
