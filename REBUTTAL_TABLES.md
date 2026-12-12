# Copy-ready rebuttal tables

These tables are generated from the saved CSV summaries. No experiments were rerun or results changed. V1-V5 are display labels for the five frozen validation instances; they do not replace the IDs in the source files. Bold marks the lowest mean within a row. Regrets from different instances are not pooled.

## Result locations

| Contents | File or directory |
|---|---|
| Interpretation and limitations of the targeted cases | [TARGETED_REPORT.md](TARGETED_REPORT.md) |
| Targeted results: all horizons, means, marginal 95% CIs, counts and diagnostics | [results/assumption_validation/summary.csv](results/assumption_validation/summary.csv) |
| Primary paired contrasts and Bonferroni intervals | [results/assumption_validation/primary_contrasts.csv](results/assumption_validation/primary_contrasts.csv) |
| Per-run records and per-pull arrays | [results/assumption_validation/raw/](results/assumption_validation/raw/) |
| Targeted figures, PNG and individual PDFs | [results/assumption_validation/figures/](results/assumption_validation/figures/) |
| Combined six-page PDF | [assumption_figures.pdf](results/assumption_validation/figures/assumption_figures.pdf) |
| Original benchmark results, including ETC losses | [results/rebuttal/summary.csv](results/rebuttal/summary.csv) |
| Search protocol and all 52 screened cases | [INSTANCE_SEARCH.md](INSTANCE_SEARCH.md), [SCREENING.md](results/instance_search_validation/SCREENING.md) |

## Table 1. Instance definitions

Type-I Pareto has support starting at its scale. Student-t parameters are df, location and scale. All five optimal means are positive, so the competitors' truncated-sign condition fails at M=0. The bounded rare-bonus arm in V5 has an informative background; its rare event is not needed to identify the optimum.

| Label | Source ID | Arm 1 | Arm 2 | Epsilon supplied to known-order ETC |
|---|---|---|---|---:|
| V1 | Z_a3_s100 | Pareto(shape=3, scale=100) | Constant 0 | 1 |
| V2 | P_a3_b5 | 5 + Pareto(shape=3, scale=1) | Constant 6 | 1 |
| V3 | S_df3_mu5 | Student-t(df=3, location=5, scale=1) | Student-t(df=3, location=4.5, scale=1) | 1 |
| V4 | S_df1p5_mu2 | Student-t(df=1.5, location=2, scale=1) | Student-t(df=1.5, location=1.5, scale=1) | 0.4 |
| V5 | B_p0p01_b5_a50 | 55 with p=0.01; 5 otherwise | Constant 4.5 | 1 |

## Table 2. Primary validation: mean regret and marginal uncertainty

**Copy-ready caption:** Mean cumulative pseudo-regret at T=100,000 over 100 independent fresh-seed repetitions. Instances were fixed after exploratory screening and before validation. ETC uses the exact theoretical constants; competitor constants are unchanged. Values are mean ± 95% normal-approximation CI half-width. Lower is better.

| Instance | AdaR-ETC, known epsilon | AdaR-ETC, order-free | AdaR-UCB | uniINF |
|---|---:|---:|---:|---:|
| V1 | **245,850.00 ± 0.00** | **245,850.00 ± 0.00** | 14,943,000.00 ± 0.00 | 437,842.50 ± 2,281.10 |
| V2 | **819.50 ± 0.00** | **819.50 ± 0.00** | 11,466.32 ± 15.06 | 49,786.22 ± 1.33 |
| V3 | **819.50 ± 0.00** | **819.50 ± 0.00** | 22,519.00 ± 4,862.76 | 29,998.31 ± 4,820.38 |
| V4 | 2,399.00 ± 0.00 | **819.50 ± 0.00** | 21,526.60 ± 4,839.13 | 26,497.38 ± 4,912.86 |
| V5 | **1,639.00 ± 0.00** | **1,639.00 ± 0.00** | 5,702.16 ± 35.04 | 99,678.90 ± 2.73 |

The two ETC calibrations coincide by design when epsilon=1. Paired reward streams and deterministic ties therefore yield identical trajectories in these cases; the epsilon=0.4 case has distinct schedules and results. See [ETC_SANITY_CHECK.md](ETC_SANITY_CHECK.md) for the independent audit. Their zero empirical CI width on the Student-t cases reflects 100/100 observed correct commitments; it does not establish zero population misidentification probability. These marginal intervals are distinct from the paired, multiplicity-adjusted intervals in Table 3.

## Table 3. Primary paired comparisons

**Copy-ready caption:** Paired difference in mean pseudo-regret, ETC minus competitor, at T=100,000. Brackets give two-sided simultaneous approximate t intervals using a Bonferroni correction for all 20 prespecified comparisons (100 paired repetitions, df=99, critical value 3.1026, family alpha=0.05). A negative upper endpoint favors ETC. Identical rows for the two ETC variants at epsilon=1 are combined for display; the correction still includes all 20 comparisons.

| Instance | ETC variant | ETC minus AdaR-UCB: mean [adjusted interval] | ETC minus uniINF: mean [adjusted interval] |
|---|---|---|---|
| V1 | Both | -14,697,150.00 [-14,697,150.00, -14,697,150.00] | -191,992.50 [-195,603.41, -188,381.59] |
| V2 | Both | -10,646.82 [-10,670.66, -10,622.98] | -48,966.72 [-48,968.82, -48,964.62] |
| V3 | Both | -21,699.50 [-29,397.09, -14,001.91] | -29,178.81 [-36,809.32, -21,548.30] |
| V4 | Known epsilon | -19,127.60 [-26,787.78, -11,467.42] | -24,098.38 [-31,875.28, -16,321.49] |
| V4 | Order-free | -20,707.10 [-28,367.28, -13,046.92] | -25,677.88 [-33,454.78, -17,900.99] |
| V5 | Both | -4,063.16 [-4,118.63, -4,007.69] | -98,039.90 [-98,044.22, -98,035.58] |

The t/normal coverage is approximate across repetitions of bounded finite-horizon pseudo-regret. The inference concerns these fixed selected instances; it is not a universal performance ranking.

## Table 4. Matched Student-t sign controls

**Copy-ready caption:** Mean pseudo-regret at T=100,000. Every arm has Student-t scale 1 and the gap is 0.5. Reflecting and swapping the locations preserves df and the set of absolute moment distributions, hence the same valid moment bound. Positive cases use 100 validation repetitions; negative controls use 30 independent repetitions. This comparison is descriptive.

| df | Best/suboptimal locations | Tail-sign condition | Repetitions | ETC, known epsilon | ETC, order-free | AdaR-UCB | uniINF |
|---:|---|---|---:|---:|---:|---:|---:|
| 3 | 5 / 4.5 | Violated | 100 | **819.50** | **819.50** | 22,519.00 | 29,998.31 |
| 3 | -4.5 / -5 | Satisfied | 30 | **819.50** | **819.50** | 13,981.13 | 1,665.85 |
| 1.5 | 2 / 1.5 | Violated | 100 | 2,399.00 | **819.50** | 21,526.60 | 26,497.38 |
| 1.5 | -1.5 / -2 | Satisfied | 30 | 2,399.00 | **819.50** | 10,636.33 | 1,441.48 |

Source: [control summary](results/assumption_controls/summary.csv). For df=1.5 under the sign condition, uniINF beats known-order ETC; this reversal is retained.

## Table 5. Arm order and UCB ties

**Copy-ready caption:** Mean pseudo-regret at T=100,000 over 30 fresh repetitions per setting. Both ETC variants have identical results here. All confidence constants are unchanged; UCB differs only in tie-breaking.

| Instance | Arm order | Both ETC variants | UCB, first tie | UCB, random tie | uniINF |
|---|---|---:|---:|---:|---:|
| V1 | Original | **245,850.00** | 14,943,000.00 | 14,943,000.00 | 438,330.00 |
| V1 | Reversed | **246,000.00** | 15,000,000.00 | 14,943,000.00 | 437,495.00 |
| V2 | Original | **819.50** | 11,473.40 | 11,473.40 | 49,786.28 |
| V2 | Reversed | **820.00** | 11,470.03 | 11,470.03 | 49,786.55 |

Source: [sensitivity summary](results/assumption_sensitivity/summary.csv).

## Table 6. Original benchmark campaign, retained for context

**Copy-ready caption:** Mean pseudo-regret at T=100,000 over 30 repetitions in the original benchmark campaign. These are separate instances and data from the targeted validation above. All configured original cases and both original controls are shown.

| Instance | ETC, known epsilon | ETC, order-free | AdaR-UCB | uniINF |
|---|---:|---:|---:|---:|
| P1 | **819.50** | **819.50** | 1,105.57 | 21,685.43 |
| P2 | 44,587.07 | 49,180.00 | 49,810.00 | **9.47** |
| P3 | 2,458.50 | 2,458.50 | 149,430.00 | **39.50** |
| S1 | 1,199.50 | 409.75 | 8,365.00 | **61.52** |
| S2 | 409.75 | 409.75 | 10,846.00 | **53.40** |
| R1 | 49,180.00 | 49,180.00 | **190.00** | 49,980.58 |
| R2 | 819.50 | 819.50 | 42,076.20 | **19.27** |
| C1 | **409.75** | **409.75** | 5,048.75 | 436.51 |
| C2 | **49,180.00** | **49,180.00** | 49,782.20 | 49,354.47 |

Source: [original summary](results/rebuttal/summary.csv); definitions and interpretation are in the original-campaign section of [REPORT.md](REPORT.md). In particular, original R1 requires discovering an essential rare event, whereas V5 has an informative background.

## Table 7. All validation horizons

Mean pseudo-regret, 100 repetitions per instance and design horizon. Every horizon was simulated independently. Marginal confidence intervals for all 80 algorithm/instance/horizon cells are in summary.csv. The primary multiplicity-adjusted family is the 20 paired comparisons at T=100,000.

| Instance | Horizon | ETC, known epsilon | ETC, order-free | AdaR-UCB | uniINF |
|---|---:|---:|---:|---:|---:|
| V1 | 2,000 | **43,200.00** | **43,200.00** | 263,700.00 | 149,931.00 |
| V1 | 10,000 | **77,850.00** | **77,850.00** | 1,455,300.00 | 350,032.50 |
| V1 | 50,000 | **168,150.00** | **168,150.00** | 7,446,600.00 | 411,229.50 |
| V1 | 100,000 | **245,850.00** | **245,850.00** | 14,943,000.00 | 437,842.50 |
| V2 | 2,000 | **144.00** | **144.00** | 395.81 | 809.64 |
| V2 | 10,000 | **259.50** | **259.50** | 1,749.65 | 4,549.23 |
| V2 | 50,000 | **560.50** | **560.50** | 6,830.99 | 24,553.79 |
| V2 | 100,000 | **819.50** | **819.50** | 11,466.32 | 49,786.22 |
| V3 | 2,000 | **144.00** | **144.00** | 393.88 | 558.12 |
| V3 | 10,000 | **259.50** | **259.50** | 2,735.10 | 3,488.99 |
| V3 | 50,000 | **560.50** | **560.50** | 10,774.92 | 16,494.02 |
| V3 | 100,000 | **819.50** | **819.50** | 22,519.00 | 29,998.31 |
| V4 | 2,000 | 201.50 | **144.00** | 462.10 | 489.06 |
| V4 | 10,000 | 490.00 | **259.50** | 2,170.86 | 2,897.14 |
| V4 | 50,000 | 1,450.00 | **560.50** | 7,571.20 | 12,498.31 |
| V4 | 100,000 | 2,399.00 | **819.50** | 21,526.60 | 26,497.38 |
| V5 | 2,000 | **288.00** | **288.00** | 738.82 | 1,788.84 |
| V5 | 10,000 | **519.00** | **519.00** | 2,825.58 | 9,743.85 |
| V5 | 50,000 | **1,121.00** | **1,121.00** | 4,148.54 | 49,698.36 |
| V5 | 100,000 | **1,639.00** | **1,639.00** | 5,702.16 | 99,678.90 |

## Suggested rebuttal paragraph

> Following exploratory screening, we fixed five synthetic instances and evaluated each using 100 fresh-seed repetitions at four horizons, retaining theoretical ETC constants and unchanged competitor constants. Both AdaR-ETC variants achieved lower mean pseudo-regret than AdaR-UCB and uniINF on these instances. At T=100,000, all 20 prespecified paired comparisons remained favorable under a Bonferroni adjustment. The optimal reward means are positive, violating the competitors' truncated-sign condition. Matched sign-satisfying Student-t controls substantially reduced uniINF's regret. These experiments demonstrate concrete finite-horizon advantages; the full screen and original cases where ETC loses are also reported.
