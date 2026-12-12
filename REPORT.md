# Experimental evaluation report

## Targeted follow-up: independently validated examples

Copy-ready Markdown tables, including confidence intervals and controls, are in
[REBUTTAL_TABLES.md](REBUTTAL_TABLES.md).

The [ETC sanity check](ETC_SANITY_CHECK.md) confirms that both calibrations are
identical by design at epsilon=1 and differ at epsilon=0.4.

The follow-up found **five fixed instances where both theoretical AdaR-ETC
variants outperform both competitors**. After screening 52 fully retained
cases, validation used fresh seeds, 100 repetitions and all four original
horizons. All 20 primary paired comparisons at T=100,000 remain favorable after
the prespecified Bonferroni adjustment; mean regret is also lower at the smaller
configured horizons. No learner implementation or principal hyperparameter changed.

A simple example is **5 + Pareto(shape=3, scale=1) versus constant 6**:
mean regret at T=100,000 is **819.50 for either ETC variant**, **11,466.32 for
AdaR-UCB**, and **49,786.22 for uniINF**. Positive-location Student-t examples
include overlapping supports and infinite variance. Matched negative controls
and ordering/tie checks are reported alongside the wins.

See [TARGETED_REPORT.md](TARGETED_REPORT.md), the
[new figure collection](results/assumption_validation/figures/assumption_figures.pdf),
[validation config](configs/assumption_validation.json), and
[full search protocol](INSTANCE_SEARCH.md). The original results below, including
ETC's failures on essential rare-event discovery, are retained.

## Original benchmark campaign

All four mandatory algorithms are implemented and the full configured campaign is complete. The results show clear strengths and finite-horizon weaknesses for each approach, including failures of AdaR-ETC on the optimal rare-spike arm.

## Scope and validation

The principal campaign contains 30 repetitions at each of T=2,000, 10,000, 50,000, and 100,000 on all seven requested instances plus two explicitly labeled controls: **4,320 completed runs and 174,960,000 individual reward observations**. There were **zero numerical warnings and zero failures**. The smoke campaign completed 144 runs, the pilot 432, and the separate ETC sensitivity campaign 432.

All **91 unit tests passed**. An independent audit checked every full-campaign action and regret array against its horizon, pull counts and exact mean-gap decomposition. Serial and parallel smoke execution produced identical actions, regret, seeds and diagnostics in all 144 runs. Resuming the smoke campaign reused every checkpoint without rerunning simulations. See [validation evidence](results/validation/full_campaign_audit.json), [test output](results/validation/pytest.txt), and [reproducibility check](results/validation/reproducibility.json).

All horizon results come from separate experiments. Comparisons within a horizon/repetition share the nth reward of each arm, with separate algorithm random streams. Reported confidence intervals use mean +/- 1.96 sample SD / sqrt(n), without pooling regret across instances.

## Principal results

Mean final pseudo-regret at T=100,000 (30 repetitions each; both ETC columns use the exact theoretical constants). Full 95% intervals, allocation counts and every smaller horizon are in [summary.csv](results/rebuttal/summary.csv) and the [detailed campaign report](results/rebuttal/REPORT.md).

| Instance | ETC, known epsilon | ETC, order-free | AdaR-UCB | uniINF |
|---|---:|---:|---:|---:|
| P1 | 819.50 | 819.50 | 1,105.57 | 21,685.43 |
| P2 | 44,587.07 | 49,180.00 | 49,810.00 | 9.47 |
| P3 | 2,458.50 | 2,458.50 | 149,430.00 | 39.50 |
| S1 | 1,199.50 | 409.75 | 8,365.00 | 61.52 |
| S2 | 409.75 | 409.75 | 10,846.00 | 53.40 |
| R1 | 49,180.00 | 49,180.00 | 190.00 | 49,980.58 |
| R2 | 819.50 | 819.50 | 42,076.20 | 19.27 |
| C1 | 409.75 | 409.75 | 5,048.75 | 436.51 |
| C2 | 49,180.00 | 49,180.00 | 49,782.20 | 49,354.47 |

ETC committed correctly in all 30 runs on P1, P3, S1, S2, C1 and R2 at T=100,000. On S1, knowing epsilon increases exploration: regret is 1,199.50 versus 409.75 for the order-free calibration, with both committing correctly. On P2, the extra exploration helps identification: known-order ETC succeeds in 2/30 runs, versus 0/30 for order-free ETC, but both remain weak at these horizons. Thus removing epsilon does not have a uniform finite-horizon cost. The two versions coincide exactly when the supplied epsilon is 1.

**The rare-event weakness of theoretical ETC is substantial.** On R1 both versions commit incorrectly in all 30 runs. At T=100,000 they use B=282 blocks and L=3,279 exploration pulls. An arm contributes only five samples per block, discarding leftovers. A spike-arm block is zero with probability 0.99^5, about 95.1%, so the median remains zero even when several spikes have been observed overall. The mean-1 constant then defeats the optimal mean-1.5 spike arm. This is a finite-horizon limitation of these constants, not evidence against the asymptotic theorem.

**AdaR-UCB exposes the zero-arm pathology.** On P3 every T=100,000 run spends 380 pulls on the optimal Pareto arm and 99,620 on the zero arm: optimal allocation is 0.38% and regret is 149,430. The zero arm never satisfies threshold existence and retains an infinite index. On R1 its average regret is only 190; on R2 it is 42,076.20. Forced exploration, rare nonzero observations and the deterministic lowest-index tie rule explain part of this contrast. In particular, the early favorable allocation on R1 must not be interpreted as evidence that rare optimal arms are easy for the method in general.

uniINF is strong on P2, P3, S1, S2 and R2, but has mean regret 21,685.43 on P1 (95% interval [12,683.34, 30,687.52]) and 49,980.58 on R1. Its prescribed skipping can suppress the large favorable rewards needed for identification. The negative-reward C2 control also remains difficult for every algorithm at these horizons, despite satisfying the competitors' structural assumption; rare losses and their large scale are costly at finite T. On C1, theoretical ETC and uniINF have mean regrets 409.75 and 436.51, respectively, while AdaR-UCB has 5,048.75.

## Assumptions and interpretation

All seven requested benchmarks violate the AdaR-UCB truncated reward non-positivity assumption and uniINF's corresponding loss assumption: their optimal reward mean is positive, so the condition already fails at M=0. These comparisons therefore demonstrate behavior outside those guarantees. C1 satisfies the condition through its negative-location symmetric unimodal Student-t density; C2 through nonpositive support. Every configured instance has a unique optimum and a finite raw moment at its supplied order. Fixed-amplitude spikes are bounded rare-event stress tests.

The AdaR-UCB PDF contains a material internal inconsistency in its forced-exploration guard. We retain c=(1+sqrt(2))^2 and the exact Eq. (13)/Proposition 9 existence condition, keeping the index infinite whenever a root does not exist. The printed logarithm sign and guard constant cannot both be used literally with that equation. This choice, the lower-median convention in ETC, all original uniINF constants, the scalar FTRL solution, and odd-horizon handling are explained in [IMPLEMENTATION_NOTES.md](IMPLEMENTATION_NOTES.md).

## Secondary sensitivity analysis and artifacts

The practical ETC profile uses block coefficient 1 and polynomial-budget multiplier 0.5, retaining the minimum block allocation. It is explicitly labeled practical and drawn dashed. In the six-repetition T=10,000 sensitivity analysis it reduces P1 mean regret from 259.50 to 87.50, but order-free ETC on S1 rises from 129.75 to 847.83 because 2/6 commitments are wrong. R1 remains difficult for both profiles. These small pilot comparisons are exploratory, with their own intervals; practical constants do not replace the principal theoretical comparison.

All individual PDF/PNG figures are under [results/rebuttal/figures](results/rebuttal/figures). A [six-page figure collection](results/rebuttal/figures/rebuttal_figures.pdf) includes every principal family, allocation diagnostics, both controls and fixed-design-horizon trajectories. [Paired differences](results/rebuttal/paired_differences.csv), [raw run metrics](results/rebuttal/runs.csv), [sensitivity summaries](results/sensitivity/summary.csv), complete configs, seed namespaces, source/PDF hashes and per-pull compressed arrays are retained. No configured instances or unexpected outcomes were omitted. The optional oracle baseline and random-amplitude spike extension were not implemented.

Run or resume the principal campaign with `python -m experiments.run --config configs/rebuttal.json` after activating the virtual environment. For 100-200 repetitions, edit JSON and choose a new output directory. Finite-horizon empirical slopes are not used to establish asymptotic regret exponents.
