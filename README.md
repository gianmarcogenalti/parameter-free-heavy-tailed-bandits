# Parameter-free heavy-tailed bandit experiments

This repository contains the experimental code and results for
**Parameter-Free Heavy-Tailed Bandits**, published at **AAAI 2027**.

Repository: https://github.com/gianmarcogenalti/parameter-free-heavy-tailed-bandits

## Essential paper comparison

The paper's short experiment appendix reports three representative rebuttal
cases at T=100,000: scaled Pareto versus zero, infinite-variance Student-t,
and rare bonuses. Each uses 100 fresh validation repetitions from the original
screened-and-frozen campaign and retains the theoretical constants. The complete
historical campaigns and controls remain available below.

Rebuild the figure from saved summaries without running simulations:

```bash
python -m analysis.paper_figure
```

This writes `results/paper/essential_comparison.pdf` and an evidence manifest.
When local run-level CSVs are present, the script also checks plotted means,
standard deviations, and intervals against those records. Large raw trajectories,
local environments, and reference PDFs are excluded from the code repository;
historical summaries, configurations, source fingerprints, and reports are retained.

Rerun just the three appendix cases with their original seeds and constants:

```bash
python -m experiments.run --config configs/paper_rebuttal.json
```

The focused configuration writes to a fresh output directory. Earlier focused
configurations remain available for the positive Student-t case, its matched
negative control, and the original essential rare-spike example.

A small NumPy/SciPy/Matplotlib campaign implementing both AdaR-ETC calibrations,
AdaR-UCB, and uniINF from the PDFs in `references/`. The mathematical choices,
including an internal AdaR-UCB pseudocode inconsistency, are documented in
[IMPLEMENTATION_NOTES.md](IMPLEMENTATION_NOTES.md).

The completed 30-repetition campaign, interpretation and validation evidence
are summarized in [REPORT.md](REPORT.md). All 4,320 principal runs completed
without numerical warnings or failures; the 91 unit tests passed.

The [targeted follow-up](TARGETED_REPORT.md) independently validates five
instances favoring ETC, using 100 fresh repetitions. All 52 screened cases and
the original negative results are retained. The extended suite passes 97 tests.

## Install and run

Python 3.10 or newer:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python -m experiments.run --config configs/smoke.json
python -m experiments.run --config configs/pilot.json
python -m experiments.run --config configs/rebuttal.json
```

`requirements-lock.txt` records the exact four package versions used for the
delivered results (Python 3.11.4); install it instead of `requirements.txt` to
match those versions. Manifests also record platform, Python and source hashes.

Each campaign command produces raw runs, numerical summaries, a report, and PDF
and PNG figures. The principal rebuttal config uses the original constants,
T=[2000,10000,50000,100000], and 30 repetitions. Change repetitions to 100-200
for final experiments. The small pilot uses 6 repetitions and two horizons.

Run the optional, clearly separated ETC sensitivity analysis with:

```bash
python -m experiments.run --config configs/sensitivity.json
```

## Configuration

`configs/rebuttal.json` is the complete central configuration, with no hidden
instance or algorithm defaults in the runner. Its main fields are:

| Field | Meaning |
|---|---|
| `algorithms` | Selected algorithms, display labels, IDs and parameters |
| `etc_calibrations` | Explicit `theoretical` and `practical` block/budget constants |
| `instances` | Arm distributions, true moment order supplied only to known-order ETC, labels |
| `horizons`, `repetitions`, `base_seed` | Independent experimental design |
| `output_directory` | All artifacts for this campaign |
| `execution.workers` | Standard-library process workers; 1 disables multiprocessing |
| `save_rewards` | Optionally save observed rewards alongside actions and pseudo-regret |
| `plotting` | Enabled flag, DPI, optional log-log plots, trajectory checkpoints, diagnostic panels |

Algorithm types are `adar_etc_known`, `adar_etc_free`, `adar_ucb`, and `uniinf`.
For known-order ETC, `parameters.alpha` and `parameters.q` override the balanced
frontier after validation. The order-free version has fixed exponents and
rejects any true epsilon or exponent overrides. Neither version receives u.
No learner receives distributions, means, gaps, or future rewards.

The theoretical ETC profile enforces coefficient 8 and budget multiplier 1.
The practical profile uses coefficient 1 and multiplier 0.5 on the polynomial
budget term, retaining the minimum block allocation. Its labels and dashed
lines distinguish it in the secondary sensitivity analysis. UCB and uniINF
constants and optional numerical tolerances are explicit JSON parameters.

Distributions use flat arm objects:

```json
{"family":"pareto", "shape":1.5, "scale":1, "shift":0}
{"family":"student_t", "df":1.5, "location":0.25, "scale":1}
{"family":"rare_spike", "p":0.01, "spike_value":150, "background_value":0}
{"family":"deterministic", "value":1}
```

Pareto and Student-t require finite means and the strict moment boundary
`1+epsilon < shape` or `df`. Fixed-amplitude rare spikes are bounded stress
tests. Negative rewards and extremely small spike probabilities are supported.
The optional oracle baseline and unbounded random spike amplitudes are omitted.

The seven requested instances are preserved. C1 (negative-location Student-t)
and C2 (nonpositive rewards) are additional controls. All seven original
instances violate the AdaR-UCB/uniINF tail-sign assumption at M=0, since their
optimal mean is positive; C1/C2 satisfy it analytically. The manifest and report
record this audit for every instance. These facts affect guarantee applicability,
not whether an algorithm is executed.

## Outputs and reproducibility

Each output directory contains:

- `config.json`, `manifest.json`: exact config, effective algorithm parameters,
  seed construction, analytic means, assumptions, source/PDF SHA-256 hashes,
  Python/platform and library versions.
- `raw/*.json`: one record per instance/algorithm/design-horizon/repetition,
  with counts, runtime, warnings/failures and algorithm diagnostics.
- `raw/*.npz`: every action and every cumulative pseudo-regret value; observed
  rewards too if enabled. Use `numpy.load(path)` to inspect these arrays.
- `runs.csv`, `summary.csv`, `paired_differences.csv`: raw metrics, marginal
  means/95% CIs and paired within-instance contrasts. Failed and missing runs
  are explicitly counted; a failure makes the command exit nonzero.
- `trajectory_summary.csv`: means and CIs at checkpoints at the largest design
  horizon, separately identified from the independent horizon comparisons.
- `figures/`: linear-scale horizon figures, allocation diagnostics, trajectories,
  and controls, in both PDF and PNG. Log-log figures are optional.
- `failures.json`, `progress.json`, `REPORT.md`: diagnostics, completion state,
  assumptions and results for every configured comparison.

Pseudo-regret is the sum of analytic mean gaps over **individual observations**.
AdaR-UCB therefore uses half as many complete action selections as observations.
At an odd horizon it makes the next normal index selection but takes only its
first reward. ETC reports whether it actually entered commitment; no arm is
invented for exploration-only runs. Normal CIs are approximations across
independent repetitions; they are not confidence sequences. Single-repetition
intervals are unavailable. No regrets are aggregated across different instances.

SeedSequence/PCG64 streams are independent by arm; the nth pull of an arm gives
the same reward to every algorithm in the same experiment. Algorithmic
randomness has separate namespaces. Stable hashes replace Python's randomized
hash. Horizon is part of the seed: each horizon is run from scratch, never
obtained by truncating another horizon's trajectory. Worker count does not
change random streams.

## Checkpointing and continuation

The runner saves each run atomically before scheduling outputs. Repeating the
same command automatically reuses its completed records, including failures so
that they remain visible. Configuration, source and library fingerprints must
match before a directory can be resumed. For a changed implementation or config,
use a new directory, for example:

```bash
python -m experiments.run --config configs/pilot.json --output results/pilot_v2
```

To do only a bounded number of new experiments before a later continuation:

```bash
python -m experiments.run --config configs/rebuttal.json --max-experiments 40
python -m experiments.run --config configs/rebuttal.json
```

Partial campaigns remain explicitly marked incomplete in `progress.json` and
the report. Ctrl-C preserves already completed run files; repeat the command to
resume. No files are deleted automatically.

The sorted-prefix threshold solver implements Eq. (13) directly with logarithmic
queries; prefix moments are updated in contiguous arrays when an arm gains an observation.
The two-arm FTRL solver uses a stable scalar quadratic; general K uses SciPy's
bracketed scalar solver. This keeps the framework small. Large campaigns may
still take time; inspect the pilot and runtime summaries first. No approximation
of the published algorithms is introduced to shorten a run.

## Targeted assumption-violation follow-up

The protocol and frozen selection are in [INSTANCE_SEARCH.md](INSTANCE_SEARCH.md).
Theoretical constants and learner implementations remain unchanged. Run the
fresh-seed validation, matched controls and ordering checks with:

```bash
python -m experiments.run --config configs/assumption_validation.json
python -m experiments.run --config configs/assumption_controls.json
python -m experiments.run --config configs/assumption_sensitivity.json
python -m analysis.instance_search --validation results/assumption_validation --controls results/assumption_controls --audit results/assumption_validation results/assumption_controls results/assumption_sensitivity
```

The last command writes all 20 primary paired contrasts with simultaneous
Bonferroni approximate t intervals, descriptive contrasts for other horizons,
control comparison figures and independent raw-array/source audits. Primary
inference was fixed at T=100,000 before validation.

To reproduce the entire exploratory grid, including cases where ETC loses:

```bash
python -m experiments.run --config configs/instance_screen.json
python -m experiments.run --config configs/instance_screen_spikes.json
python -m analysis.instance_search --screen results/instance_screen results/instance_screen_spikes --scale-plot
```

The rare-bonus validation arm returns 5 ordinarily and 55 with probability 0.01,
versus constant 4.5. Its background already identifies the optimum. It addresses
a different question from original R1, whose essential rare event remains hard
for theoretical ETC. These targeted examples establish finite-horizon advantages
on specified instances; the original benchmark campaign remains available.
