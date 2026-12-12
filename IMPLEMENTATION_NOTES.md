# Mathematical implementation notes

Reference audit completed before implementation (27 October 2026). The supplied
PDFs, including their proofs, are the specifications. Page numbers below are PDF
page numbers. All logarithms are natural. Arm indices in files are zero based.

## AdaR-ETC

`our_paper.pdf`, Algorithm 1 and the estimator definition, pp. 4-5;
Theorems 5-7, pp. 5-6; `our_supplement.pdf`, Lemma 11 and proofs of
Theorems 5-7, pp. 4-9.

For a supplied order epsilon in (0,1], alpha is in
[(1+epsilon)/(1+2 epsilon),1) and q is in [0,epsilon/(1+2 epsilon)].
beta=(1-alpha)(1+epsilon)/epsilon. Defaults balance the two frontiers.
The order-free algorithm uses the fixed design order 1, independently of the
instance's true order. It receives no true epsilon. Neither version receives u,
means, distribution objects, or a reward support bound.

B=ceil(c_B log(K T^3)), L=min(T,K B+ceil(m K^q T^beta)).
The theoretical calibration is c_B=8, m=1 exactly. The separately named
practical calibration changes c_B and/or the multiplier m on the polynomial
term only; the K B floor is retained to keep MoM defined. Practical settings
have no claim to the paper's constants or finite-sample guarantee.

Explore in fixed round-robin order starting with arm 0. Compute estimates only
if L<T. For n samples of an arm, s=floor(n/B); use the first B*s samples in
B consecutive, equal-size blocks, discarding the final n-B*s samples. Sort the
block means and take element ceil(B/2) in one-based indexing. In particular,
for even B this is the **lower median**, not NumPy's average of the middle two.
An exploration-only run has no committed arm or commitment estimate. Ties
default to the lowest arm index; seeded uniform ties are optional.

## AdaR-UCB: two samples, threshold and a genuine pseudocode inconsistency

`adar_ucb_2024.pdf`, Eqs. (10)-(13), pp. 8-9; Section 5.1, p. 11;
Algorithm 1, p. 12; Proposition 9, p. 24; proof of Theorem 7, pp. 28-30;
Appendix C, pp. 33-34. The equation and pseudocode pages were also visually
inspected, because text extraction loses exponents and fraction bars.

At selection tau (starting at 1), delta=tau^-3, hence
log(delta^-1)=log(tau^3)=3 log(tau), **not** (log tau)^3 or log(tau^-3).
Each selection obtains X and X' independently: X enters the mean/variance
dataset, X' the threshold dataset; n counts pairs, not individual pulls.

The default c=(1+sqrt(2))^2 in Eq. (13) is retained. Multiplying that equation
by n gives

    sum_j min((X'_j/M)^2,1) = c * 3 log(tau).

For a positive right-hand side, a unique positive root exists precisely when
the nonzero count in X' is strictly greater than that right-hand side
(Proposition 9). Otherwise the index is +infinity.

There are TWO problems in printed line 4: it says `4 log(tau^-3)`, whose sign
contradicts the surrounding text and proof, and even correcting the sign gives
`4 log(tau^3)`, which is smaller than the actual existence boundary
`c log(tau^3)` since c is about 5.828. The proof's event (51) also uses 4.
Those literals cannot all be implemented simultaneously: line 7 would sometimes
request a nonexistent root. We use the exact Eq. (13)/Proposition 9 existence
test, following the requested infinite-index behavior on nonexistence. This is
an explicit resolution of an internal inconsistency, not a claimed erratum
from the authors. At tau=1 empty datasets force exploration. No arbitrary
finite index or zero-arm exception is substituted. This interpretation's guard
constant differs from the printed proof, so we do not claim its stated
forced-exploration constants verbatim.

The sample mean of trimmed values Y=X*1{|X|<=M} has denominator n, including
zeros from trimming. Variance is sum((Y-mean)^2)/(n-1), Eq. (12). The index is

    mean + sqrt(2 variance * 3 log(tau)/n) + 10 M * 3 log(tau)/n.

The additive threshold term is outside the square root (Lemma 1 and the
rendered Algorithm 1). Neither samples nor their squares are winsorized.
Numerical threshold solving targets Eq. (13), rather than Appendix C's
factor-two upper approximation. All numerical failures are explicit failures.

The equation is piecewise analytic: between consecutive sorted magnitudes it
is `prefix_sum_squares/M^2 + count_above = target`. Binary search finds the
interval and a square root gives its exact solution, checked by substitution.
For a single nonzero magnitude the solution is magnitude*sqrt(nonzero/target).
Cached sorted prefix moments avoid repeated root iterations over whole datasets.
Trimmed variance cancellation below zero is removed only within an explicit
roundoff bound; larger negative residuals raise a numerical failure.

The common horizon counts individual observations. Complete selections consume
two pulls and two regret increments. For odd T, make the usual next index
selection and take only its first reward as the last pull. No unavailable second
sample is synthesized, and no subsequent index needs that incomplete pair.
The odd-tail convention extends the even-horizon published algorithm and is
recorded in diagnostics.

## uniINF

`uniinf_2025.pdf`, Algorithm 1, Eqs. (2)-(4), p. 5; Sections 4.1-4.3,
pp. 5-6; Appendix C.1, p. 18. No distributional parameters enter this algorithm.

Convert each observed reward to loss ell=-reward without shifting or rescaling.
S_1=4. Let L be the cumulative importance-weighted **skipped** losses.
Minimize <L,x>-S sum log(x_i) over the simplex. KKT conditions give
x_i=S/(L_i+lambda), lambda>-min L. For numerical stability subtract min L and
solve the monotone scalar equation sum_i 1/(d_i+r)=1 with
d_i=(L_i-min L)/S and r in [1,K]. This is the same FTRL objective, using
translation invariance of losses. A two-arm algebraic solution is permissible;
general K uses a bracketed scalar solver. Verify the simplex constraint and
KKT conditions; do not add a probability floor or mix in uniform exploration.

C_i=S/[4(1-x_i)]. Skip ell when |ell|>=C_i (including equality), otherwise
use ell; add ell_skip/x_i to L_i for the observed arm only. Clip ell to
[-C_i,C_i] only for updating

    S_next^2 = S^2 + ell_clip^2 (1-x_i)^2 / (K log T).

The skipped value must not replace the clipped value in this update: a skipped
event still increases S. Evaluate the product ell_clip*(1-x_i) before squaring
to reduce overflow. For T=1 the final unused S update is omitted because
log T=0; action and observed loss follow the original initial state.

## Distributions and assumptions

Use raw absolute moments, not centered moments. Pareto is Type I:
scale*(1+Generator.pareto(shape))+shift. Mean=shape*scale/(shape-1)+shift.
Student-t uses Generator.standard_t(df), multiplied by scale and shifted by
location; mean=location. A finite (1+epsilon) raw moment exists iff
1+epsilon<shape or df, respectively. Shifts do not change this strict boundary.
Rare spikes and deterministic rewards have all finite moments. Fixed spikes
are bounded rare-event stress tests, even when p is extremely small.

Both competing sign assumptions become E[R*1{|R|>M}]<=0 for an optimal
reward arm, for every M>=0, after the reward-to-loss conversion. **All seven
requested instances violate this at M=0**, since their optimal mean is
positive. Consequently they test performance outside AdaR-UCB/uniINF's sign
assumption, not counterexamples to their guarantees. Every requested instance
has a unique optimal arm and the supplied order satisfies the moment condition.
Optional negative-location Student-t and nonpositive-spike controls are
configured separately to examine favorable conditions. A symmetric unimodal
Student-t with negative location has f(-x)>=f(x) for x>0, establishing the
tail-sign condition; a nonpositive-support optimal arm satisfies it directly.
Other configurations carry an explicit established/violated/not-established
assumption status, with justification, rather than inferring it from a family
name. No horizon-dependent distributions are in the default campaign.

## Simulation, statistics and numerical policy

Each (instance,horizon,repetition) is a separate experiment. SeedSequence with
fixed integer namespaces separates per-arm reward streams from algorithmic
randomness. Algorithms within an experiment share the same nth reward for each
arm, regardless of their action histories. Sampling occurs behind the simulator
interface; algorithms see only their own observed rewards. Horizons have
separate seed namespaces and are never truncated from larger experiments.
Stable hashes of instance and algorithm IDs avoid Python's randomized hash.

Pseudo-regret is accumulated from exact analytic mean gaps, not realized
rewards. Raw action and regret arrays, per-arm counts, checkpoints, final
metrics, ETC commitment details, timings, diagnostics, effective hyperparameters,
seed information, source hashes, package versions and full config are saved.
Failures produce explicit records and nonzero exit status; incomplete runs are
excluded from successful-run statistics and counts are shown. Warnings are
recorded; no numerical failure silently changes an action or estimate.

Reported intervals are mean +/-1.96*sample_sd/sqrt(n), using independent
repetitions. They are normal approximations, are unavailable for n=1, and are
not truncated at zero or one in CSV files. Paired differences use repetition
matching within a fixed instance and horizon. No pooling of raw regret across
instances and no empirical claim of established asymptotic exponents.
Main horizon figures plot final regret at independently simulated horizons.
Within-run trajectories are separately labeled by their design horizon.

## Milestones

- [x] Read references and audit equations, proofs, assumptions and ambiguities.
- [x] Write initial implementation notes before algorithm implementation.
- [x] Implement algorithms, distributions, simulation and JSON configurations.
- [x] Pass unit tests, including manual updates and numerical optimality checks (91 tests).
- [x] Run and inspect smoke campaign (144/144 runs, zero failures; rendered PDFs checked).
- [x] Run and inspect pilot campaign (432/432 runs, zero failures or warnings).
- [x] Run secondary practical/theoretical sensitivity campaign (432/432 runs, zero failures or warnings).
- [x] Complete full campaign: 4,320/4,320 runs, 174,960,000 observations, zero failures or warnings.
- [x] Audit every saved action/regret array and its gap decomposition; verify source hashes.
- [x] Verify serial/parallel equality and checkpoint resumption on all 144 smoke runs.
- [x] Render and inspect the six-page final figure collection; write REPORT.md.

## Targeted follow-up

The follow-up changes only JSON instances and the statistical analysis; all
original learner sources and principal hyperparameters match the original
campaign hashes. INSTANCE_SEARCH.md records the complete 52-case exploratory
screen, selection and frozen independent validation design. Both ETC variants
retain the exact theoretical constants. No reward normalization or shifting is
performed inside an algorithm; common offsets and scales define explicit fixed
reward instances, with means and moment assumptions checked as usual.

Fresh validation uses 100 repetitions per case/horizon. Twenty primary paired
contrasts at T=100,000 use two-sided Bonferroni approximate t intervals at family
alpha=0.05 (critical t=3.102616799, df=99). All 20 upper bounds are negative.
Smaller horizons and the separate controls/sensitivity analyses are descriptive.
The t/normal approximations concern bounded finite-horizon pseudo-regret across
repetitions, not raw heavy-tailed rewards. Zero sample variance in commitment
regret does not establish a zero population misidentification probability.

Matched Student-t controls sign-reflect and swap the positive-location arms,
preserving df, scale, gap and the set of raw absolute moment distributions while
establishing the truncated-sign condition. The rare-bonus case has an informative
background; the original essential-rare-event failure remains reported. All
screened failures to outperform remain in the retained screen. See
TARGETED_REPORT.md and results/assumption_validation/primary_contrasts.csv.
