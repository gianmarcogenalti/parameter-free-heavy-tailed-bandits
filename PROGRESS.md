# Execution progress

27 October 2026. The workspace initially contained only the reference PDFs and
an empty virtual environment. No existing implementation or results were replaced.

1. Audited the reference algorithms and proofs; wrote IMPLEMENTATION_NOTES.md
   before implementing algorithms. Rendered ambiguous equation/pseudocode pages.
2. Implemented all four mandatory algorithms, distributions, JSON validation,
   paired sampling, atomic per-run checkpoints, reports and PDF/PNG plots.
3. Passed 91 tests, including manually calculated UCB/uniINF updates, scalar
   FTRL KKT conditions, strict moment boundaries and all horizon accounting.
   Test output is saved in `results/validation/pytest.txt`.
4. Completed and inspected the smoke campaign: 144/144 runs, no failures or
   warnings. Rendered all six PDF figures and inspected their layouts.
5. Completed and inspected the pilot: 432/432 runs, no failures or warnings.
   Completed the separate practical ETC sensitivity analysis: another 432/432.
6. Completed the full 30-repetition rebuttal campaign: 4,320/4,320 runs and
   174,960,000 observations, zero failures or numerical warnings. Four
   standard-library process workers on the 10-logical-CPU host completed the
   simulation phase in approximately 462 seconds.
7. Audited every full-campaign action/regret array against counts, horizon and
   the exact gap decomposition, and checked all source/PDF hashes. Serial and
   two-worker smoke runs match in all 144 trajectories, seed records and
   diagnostics. Resumption reused all 144 smoke checkpoints without new runs.
8. Rendered and visually checked all six final figure pages. Added the combined
   PDF collection and the short interpretation in REPORT.md. The generated
   detailed report and CSVs contain every configured result and interval.

All campaigns save complete config, source/PDF hashes, versions, seed namespaces,
raw per-pull actions and pseudo-regret, per-run JSON, CSV summaries, paired
contrasts, numerical diagnostics and figures. See each campaign's progress.json
for authoritative completion status. Repeating its command resumes completed
records with the same source/config/library fingerprint.

The AdaR-UCB existence guard resolves an internal inconsistency in its published
pseudocode using Eq. (13) and Proposition 9; this is disclosed in the notes.
The seven requested benchmarks all violate its and uniINF's tail-sign assumption
at M=0. Added C1/C2 are explicitly labeled favorable controls. No observations,
instances or failures are selected or dropped based on the results.

## Targeted follow-up

At the user's request, a separate instance search investigates concrete regimes
where theoretical AdaR-ETC outperforms both competitors. The original report,
configurations and results are preserved.

- A complete 37-instance grid and 15-instance bounded-spike extension completed
  2,496 runs with no warnings or failures. All per-pull outputs were audited.
- All 52 screened points, including losses for ETC, are retained. Twenty-four
  pass all four exploratory paired intervals at T=50,000.
- Five candidates are frozen in configs/assumption_validation.json with fresh
  seeds, 100 repetitions and all four original horizons. All 8,000 validation
  runs completed; all 20 primary paired comparisons favor ETC after the planned
  Bonferroni correction. All 80 pointwise horizon comparisons favor ETC as well.
- Unscreened matched negative Student-t controls and predeclared arm-order/UCB
  tie sensitivity completed 960 and 600 runs with independent seeds.
- All original learner implementations and principal hyperparameters are
  unchanged; this was checked against the original campaign's source hashes.
  The extended tests pass 97/97, including pairing and simultaneous inference.
- All 12,056 follow-up runs completed without warnings or failures. Every saved
  per-pull action/regret array and source/reference hash was audited. New reports
  and a six-page figure collection retain negative controls and losing screens.

See INSTANCE_SEARCH.md and results/instance_search_validation/selection.json
for the protocol, selection reasons, frozen configuration hashes and progress.

## ETC equivalence sanity check (1 November 2026)

Audited 2,000 saved ETC pairs. All 1,600 epsilon=1 pairs coincide pull by pull;
all 400 epsilon=0.4 pairs have distinct budgets and actions. Independent integer
root/decimal calculations match every schedule, and 120 independent MoM replays
match stored estimates and commitments. Changing only the valid supplied order
changes known-order ETC while leaving order-free ETC unchanged. Original learner
sources and campaign data were preserved. The extended suite passes 105 tests.
See ETC_SANITY_CHECK.md and results/etc_sanity_check/.
