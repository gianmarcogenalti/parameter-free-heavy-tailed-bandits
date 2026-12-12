# Sanity check: known-order versus order-free AdaR-ETC

Checked on 1 November 2026. **No implementation or result error was found in this check.** Four of the five validation instances have supplied epsilon=1. With the configured balanced exponents and identical theoretical constants, the two variants are exactly the same policy there.

## Why equality is expected

The known-order balanced calibration uses alpha=beta=(1+epsilon)/(1+2 epsilon) and q=epsilon/(1+2 epsilon). At epsilon=1 these become alpha=beta=2/3 and q=1/3, exactly the fixed order-free design. Both use the same round-robin schedule, B=ceil(8 log(K T^3)), lower-median MoM estimator, and deterministic first-index tie rule. The simulator deliberately pairs the nth reward of each arm across algorithms. Consequently the whole trajectories coincide, rather than merely having similar expected regret.

This equality applies to the configured balanced defaults; different permitted alpha/q overrides or independent randomized tie-breaking can change that statement. The two learner IDs have separate algorithm RNG seeds, but the deterministic tie rule does not use those RNGs.

## Direct checks

- Audited all **2,000 paired ETC runs** in the fresh-seed validation (4,000 saved learner trajectories).
- All **1,600 epsilon=1 pairs** have identical schedules, MoM diagnostics, committed arms, pull counts, complete action arrays and complete cumulative pseudo-regret arrays.
- All **400 epsilon=0.4 pairs** have different exploration lengths and different action arrays. The variants were not aliased across all instances.
- Computed the polynomial exploration budgets independently using exact integer nth roots; computed the block count with 70-digit decimal arithmetic. All saved budgets match.
- Reconstructed MoM estimates and commitments for **120 saved learner runs** independently from recorded reward seeds and direct sorting of consecutive block means. All match the saved diagnostics.
- On the finite-variance shifted Pareto instance, changed only supplied epsilon from 1 to 0.4, keeping the reward and algorithm seeds fixed. Known-order ETC changes its trajectory; order-free ETC keeps identical actions, rewards, estimates and regret. Both supplied orders are valid for this distribution.
- Original algorithm and reference hashes still match the campaign manifest. No learner source, hyperparameter, original configuration or saved campaign result was changed.
- Added regression tests; the complete suite passes **105 tests**.

## The case that should differ

For epsilon=0.4, the known-order exponents are alpha=beta=7/9 and q=2/9. Order-free ETC remains calibrated to beta=2/3 and q=1/3. In S_df1p5_mu2 the gap is 0.5, arm 0 is optimal, and all runs commit correctly. Their observed regret is entirely round-robin exploration: 0.5 times floor(L/2).

| Horizon | Blocks | Known-order L (epsilon=0.4) | Order-free L | Known-order regret | Order-free regret |
|---:|---:|---:|---:|---:|---:|
| 2,000 | 188 | 807 | 576 | 201.50 | 144.00 |
| 10,000 | 227 | 1,961 | 1,039 | 490.00 | 259.50 |
| 50,000 | 266 | 5,801 | 2,242 | 1,450.00 | 560.50 |
| 100,000 | 282 | 9,597 | 3,279 | 2,399.00 | 819.50 |

At T=100,000, known-order ETC explores for **9,597** pulls (4,799 on the optimal arm and 4,798 on the suboptimal arm); order-free ETC explores for **3,279** pulls (1,640 and 1,639). Hence regret is exactly **2,399** versus **819.5**.

## Why different instances can also have regret 819.5

With K=2, the order-free design at T=100,000 always has L=3,279. If arm 0 is optimal, the gap is 0.5 and commitment is correct, it incurs 1,639 suboptimal exploratory pulls, giving 1,639 × 0.5=819.5. Reward variability does not add realized reward noise to pseudo-regret. This explains the equal entries for shifted Pareto, finite-variance Student-t and order-free infinite-variance Student-t. It is not evidence that reward samples were reused across different instances.

## Implication for the rebuttal

Add the caption sentence: **“The two ETC calibrations coincide by design when epsilon=1.”** Those four instances cannot measure a cost of not knowing epsilon; the epsilon<1 cases distinguish the calibrations. Lower finite-horizon regret of the order-free design here reflects shorter exploration on instances where it still identifies the optimum, rather than a general advantage from withholding information.

Reproduce this audit with `python -m analysis.check_etc`. Detailed evidence is in [check.json](results/etc_sanity_check/check.json), [paired_trajectories.csv](results/etc_sanity_check/paired_trajectories.csv), and [pytest.txt](results/etc_sanity_check/pytest.txt).
