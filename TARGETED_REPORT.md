# Targeted instances: independent validation

Copy-ready results, uncertainty, controls and sensitivity tables are in
[REBUTTAL_TABLES.md](REBUTTAL_TABLES.md).

**Both theoretical AdaR-ETC variants outperform AdaR-UCB and uniINF on all five frozen cases at T=100,000. All 20 primary paired comparisons remain favorable after the prespecified Bonferroni adjustment.** Their mean regrets are also lower at every smaller configured horizon. The original benchmark results and counterexamples remain available.

## Search and validation

A complete 37-instance grid and a declared 15-instance extension screened scale, offsets, Student-t locations, event probabilities, rare bonuses and zero arms. All **52 cases and 2,496 screening runs** are retained in the [full screening table](results/instance_search_validation/SCREENING.md) and [CSV](results/instance_search_validation/all_screened_instances.csv). Twenty-four passed all four exploratory intervals at T=50,000. Five simple cases spanning different mechanisms were then frozen before validation.

The validation uses **fresh base seed 20261115, 100 repetitions, and T=[2000,10000,50000,100000]**: 8,000 runs. No learner implementation or principal hyperparameter was changed; [source and parameter checks](results/instance_search_validation/algorithm_integrity.json) match the original campaign. Both ETC versions use the exact theoretical constants. The [protocol](INSTANCE_SEARCH.md), [frozen selection and hashes](results/instance_search_validation/selection.json), and [JSON configuration](configs/assumption_validation.json) make the selection explicit.

## Results

Mean final pseudo-regret at T=100,000, over 100 fresh repetitions. Each row is a distinct fixed instance; raw regret is compared only within a row. Student-t scales are 1. Supplied epsilon is 0.4 for df=1.5 and 1 for the other four cases.

| Instance | ETC, known epsilon | ETC, order-free | AdaR-UCB | uniINF |
|---|---:|---:|---:|---:|
| Pareto(shape 3, scale 100) vs zero | 245,850.00 | 245,850.00 | 14,943,000.00 | 437,842.50 |
| 5 + Pareto(shape 3, scale 1) vs 6 | 819.50 | 819.50 | 11,466.32 | 49,786.22 |
| Student-t df=3, locations 5 vs 4.5 | 819.50 | 819.50 | 22,519.00 | 29,998.31 |
| Student-t df=1.5, locations 2 vs 1.5 | 2,399.00 | 819.50 | 21,526.60 | 26,497.38 |
| Reward 55 (p=.01), otherwise 5, vs 4.5 | 1,639.00 | 1,639.00 | 5,702.16 | 99,678.90 |

The clean common-offset example gives **14.0x lower regret than AdaR-UCB and 60.8x lower regret than uniINF**. Its gap is still 0.5, as in original P1. The Student-t arms have fully overlapping support, so the advantage also occurs without separated reward supports. Both ETC variants commit correctly in all 100 repetitions of every selected case at T=100,000. The two calibrations coincide by design when epsilon=1, which applies to four of these cases; [the independent sanity check](ETC_SANITY_CHECK.md) verified identical trajectories there and distinct schedules at epsilon=0.4. Zero-width empirical ETC intervals on the Student-t cases reflect those observed successes and do not establish zero population failure probability.

[All marginal means and 95% intervals](results/assumption_validation/summary.csv) and [all paired horizon contrasts](results/assumption_validation/all_horizon_contrasts.csv) are saved. The 20 primary contrasts use two-sided Bonferroni approximate t intervals, with critical value **3.1026** at family alpha=0.05. Every adjusted upper bound for ETC-minus-competitor regret is negative: see [primary_contrasts.csv](results/assumption_validation/primary_contrasts.csv). The other 60 smaller-horizon contrasts also have negative pointwise upper bounds; these are descriptive and were not added to the primary inferential family. Normal/t approximations are across repetitions of bounded finite-horizon pseudo-regret, not exact distribution-free coverage.

## Why the instances expose an advantage

All five optimal reward means are positive, so the competitors' truncated-sign requirement fails already at M=0. ETC's decisions are invariant to common positive affine reward transformations. The prescribed trimming and skipping rules depend on the absolute reward level. The common-offset and rare-bonus examples expose that dependence; the exact algorithms receive no scale or moment bound.

On scaled Pareto versus zero, the zero arm permanently lacks a trimming threshold and keeps an infinite UCB index. uniINF remains uniform while its positive Pareto rewards are all skipped. At T=100,000 its S-squared grows by a factor 1+1/(32 log T) on each such Pareto observation, requiring about **2,887 Pareto observations** before its threshold reaches the support minimum 100. The uniform stage costs a comparable number of zero pulls, while ETC spends only **1,639**. This is a finite-horizon scale-adaptation example; the uncensored stage expectation and calculation are [recorded separately](results/instance_search_validation/scale_mechanism.json). The complete scale sweep also retains scale 1, where uniINF wins.

The rare-bonus case keeps p=0.01 but has background reward 5, already above the comparator 4.5. MoM can therefore identify the optimum without discovering a bonus. It demonstrates robustness to rare favorable bonuses. Original R1, where the rare event is essential to identification, remains a failure for theoretical ETC in the [original campaign](results/rebuttal/REPORT.md).

## Matched assumption controls and ordering checks

Unscreened negative Student-t controls sign-reflect and swap the positive location pairs: best/suboptimal locations -4.5/-5 and -1.5/-2. This preserves df, scale, gap and the set of absolute moment distributions, hence the same valid moment bound. Their tail-sign condition holds analytically. With 30 fresh repetitions at T=100,000, uniINF regret falls from **29,998.31 to 1,665.85** for df=3 and from **26,497.38 to 1,441.48** for df=1.5. In the latter control uniINF beats known-order ETC (2,399), while order-free ETC remains lower (819.5). Holding the sign condition does not guarantee that a method wins every finite-horizon comparison. These controls are descriptive; [complete control results](results/assumption_controls/summary.csv) and all four horizons are retained.

Another 600 runs reverse the arm order in the scaled-zero and offset-Pareto examples and compare original versus randomized UCB ties. ETC remains ahead of both competitors in every tested ordering/tie setting. For reversed zero-arm order, deterministic UCB never reaches the positive arm and incurs 15,000,000 regret; randomized ties reduce that to 14,943,000, still far above ETC's 246,000. The offset example remains essentially unchanged: ETC about 820, UCB about 11,470 and uniINF about 49,787. [All sensitivity means and intervals](results/assumption_sensitivity/summary.csv) are saved; this is a separate sensitivity analysis.

## Reproduction and supported claim

All **12,056 follow-up runs** completed without numerical warnings or failures. Every saved action/regret array was audited against its horizon, counts and analytic gap decomposition, and all source/reference hashes were checked. The extended suite passes **97 tests**, including paired matching and the simultaneous correction. The original results were preserved. The [figure collection](results/assumption_validation/figures/assumption_figures.pdf) includes fresh-seed comparisons, matched controls, allocation diagnostics, log-scale views, the complete screened scale sweep and fixed-horizon trajectories.

```bash
source .venv/bin/activate
python -m experiments.run --config configs/assumption_validation.json
python -m analysis.instance_search --validation results/assumption_validation --controls results/assumption_controls --audit results/assumption_validation
```

Run the control campaign first if rebuilding it from scratch, using configs/assumption_controls.json; ordering checks use configs/assumption_sensitivity.json. The original configs/rebuttal.json remains unchanged.

Suggested paper claim: *Following transparent exploratory screening, independent validation on five fixed synthetic instances violating the competing methods' truncated-sign condition found lower mean pseudo-regret for both theoretical AdaR-ETC variants over the evaluated horizons. At T=100,000, all 20 prespecified paired comparisons remained favorable under a Bonferroni adjustment. Matched sign-satisfying Student-t controls substantially reduced uniINF's regret, illustrating the practical relevance of the additional assumption.*

These are validated existence examples. The screens include settings where ETC loses, and finite-horizon slopes are not used to establish asymptotic exponents.
