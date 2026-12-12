# Targeted instance search: protocol and progress

This is a follow-up to the original benchmark campaign, prompted by the request
to identify settings where AdaR-ETC outperforms the competing algorithms when
their extra assumptions fail. The original configurations, results and report
remain available. Targeted examples will be labeled as targeted examples, not
as a representative ranking over all heavy-tailed bandits.

## Protocol fixed before screening

All four algorithms retain their original theoretical calibration. No clipping,
initialization, confidence constant, exploration budget or tie rule is tuned to
favor one method. Only reward instances change, through JSON.

The complete grid is in `configs/instance_screen.json`, written before running
the screen. Every grid point, including losses for ETC, is retained. Screening
uses 6 repetitions, horizons 10,000 and 50,000, and base seed 20261028.

The mechanisms being investigated are:

1. Positive Pareto versus zero, varying reward scale. ETC is homogeneous in
   positive reward scaling. AdaR-UCB retains an infinite index on the zero arm.
   uniINF starts with S=4, so its initial skipping transient depends on scale.
   Scale changes the instance's unknown moment bound but is fixed across T.
2. Common translations of positive Pareto and constant rewards. Mean gaps and
   centered noise stay fixed; the competing methods' statistics depend on the
   absolute reward level. Positive optimal means violate the sign condition.
3. Student-t location sweeps, retaining df, scale and gap 0.5. Negative optimal
   location establishes the sign condition; positive optimal location violates
   it. Both finite- and infinite-variance families are included.
4. Fixed-amplitude spike distributions with moderately frequent favorable
   events and common offsets. These are bounded event stress tests. Larger
   event probabilities address the finite-block MoM weakness in original R1.
5. Positive Pareto/constant comparisons with additional zero arms, plus a few
   deterministic offset diagnostics. Deterministic cases are not presented as
   heavy-tailed evidence.

Selection examines paired final-regret differences at T=50,000. Negative
ETC-minus-competitor differences favor ETC. Strong candidates have negative
upper 95% screening intervals against both competitors for both ETC variants.
If many candidates pass, prioritize simple, moderate parameters, coverage of
different mechanisms/families, and avoid redundant extreme scales. All grid
points and the exact selection rationale will be reported, not only winners.

After selection, freeze a validation configuration and use a fresh base seed
20261115, 100 repetitions, and the original four horizons. Report all selected
validation outcomes even if an advantage disappears. Use paired intervals and
a simultaneous correction for the primary contrasts at T=100,000; smaller
horizons describe the finite-horizon range rather than being additional selection
criteria. Keep sign-assumption controls and arm-order/tie sensitivity separate.

The goal is to establish concrete finite-horizon examples, not a claim of
universal superiority or an empirical proof of asymptotic rates. No distribution
in this follow-up depends on the evaluation horizon.

## Screening extension declared before its execution

The initial 37-instance screen completed all 1,776 runs with no failures. At
T=50,000, 15 grid points passed all four exploratory paired normal intervals.
None of the six initial bounded-spike points passed, so no rare-spike advantage
will be claimed from that screen.

Before validation, a further 15 bounded two-point cases are declared in
`configs/instance_screen_spikes.json`, with the same horizons/repetitions,
fresh screening seed 20261029 and the same selection criterion. Nine vary
event probability over 0.6, 0.8, 0.9 (explicitly frequent-event diagnostics,
not rare events), keeping gap 0.4. Six retain p=0.01 but place rare positive
bonuses on an arm whose ordinary background already exceeds its comparator
by 0.5. This separates robustness to rare bonuses from the original R1 problem,
where discovering the rare event is necessary for identification. Backgrounds
2, 5, 10 and bonus amplitudes 50, 150 are fixed before executing this extension.
Every additional result will also be retained, including failures to outperform.

## Frozen validation selection

Both screens are complete: 2,496 total runs over 52 instances, with no failures
or warnings. Twenty-four instances passed all four exploratory intervals.
The following five are fixed before generating any validation data:

| ID | Optimal reward arm | Comparator | epsilon | Mechanism |
|---|---|---|---:|---|
| Z_a3_s100 | Pareto(shape=3, scale=100) | zero | 1 | Zero-arm guard and scale adaptation |
| P_a3_b5 | 5 + Pareto(shape=3, scale=1) | constant 6 | 1 | Common offset; same gap as original P1 |
| S_df3_mu5 | Student-t(df=3, location=5, scale=1) | same df/scale, location 4.5 | 1 | Finite variance, positive location |
| S_df1p5_mu2 | Student-t(df=1.5, location=2, scale=1) | same df/scale, location 1.5 | 0.4 | Infinite variance, positive location |
| B_p0p01_b5_a50 | 55 with p=0.01, otherwise 5 | constant 4.5 | 1 | Rare bonus; ordinary background is informative |

Selection favors simple, moderate parameters and different mechanisms, rather
than simply taking the five largest screening effects. The rare-bonus case uses
the lower tested amplitude and middle background level. Its rare event is not
essential to identifying the optimum; original R1 remains a negative example.
The deterministic diagnostics and redundant larger scales/offsets are not
promoted to primary validation.

`configs/assumption_validation.json` fixes these cases, 100 repetitions, the
four original horizons, exact theoretical constants and base seed 20261115.
There are 20 primary paired contrasts at T=100,000 (both ETC variants versus
both competitors). Their two-sided intervals use a Bonferroni t critical value
for alpha=0.05; this is an approximation across bounded finite-horizon regrets,
not an exact distribution-free confidence guarantee. All smaller-horizon
contrasts remain descriptive. No primary contrast will be dropped after seeing
validation data. Configuration hashes and selection reasons are saved in
`results/instance_search_validation/selection.json` before starting validation.

Two controls in `configs/assumption_controls.json` sign-reflect and swap the
Student-t location pairs: best/suboptimal means -4.5/-5 and -1.5/-2. They preserve
df, scale, gap, and the set of absolute reward distributions, while establishing
the tail-sign condition. These were not screened. They use 30 repetitions,
all four horizons, and fresh seed 20261116.

`configs/assumption_sensitivity.json` fixes original and reversed arm order for
the scaled-zero and offset-Pareto cases, using both deterministic and randomized
UCB tie-breaking. The four principal learners remain present. This separate
sensitivity uses 30 repetitions at T=100,000 and seed 20261117. It tests the
initial ordering and tie convention without changing confidence constants.

## Milestones

- [x] Inspect original results and identify mathematical mechanisms.
- [x] Write the complete screening grid and this protocol before running it.
- [x] Execute and retain the entire initial screen (1,776/1,776 runs).
- [x] Execute and retain the full spike extension (720/720 runs).
- [x] Freeze selected instances and the fresh-seed validation config.
- [x] Run validation and sensitivity checks; audit numerical outputs.
- [x] Report positive and negative findings, with figures and statistical limits.

## Completion

All 12,056 follow-up runs completed with zero warnings or failures: 2,496
screening runs, 8,000 primary validation runs, 960 matched controls and 600
ordering/tie sensitivity runs. All 20 primary paired contrasts favor ETC under
the frozen Bonferroni approximate t correction. All 80 individual horizon
contrasts have negative pointwise upper bounds; only the 20 largest-horizon
contrasts belong to the prespecified primary family. Every raw array, horizon,
count, regret decomposition and original source/reference hash was audited.
The extended suite passes 97 tests. Results and limitations are in
TARGETED_REPORT.md; original benchmark outcomes remain available in REPORT.md.
