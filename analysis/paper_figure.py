"""Rebuild the paper's three essential comparisons from saved summaries.

Run ``python -m analysis.paper_figure`` in the experiment repository. No learner
is run. When local run-level CSVs are available, also check the plotted means,
standard deviations, and intervals against those records.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".matplotlib"))
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ALGORITHMS = ["etc_known_theoretical", "etc_free_theoretical", "adar_ucb", "uniinf"]
CASES = [
    ("assumption_validation", "Z_a3_s100", "Scaled Pareto vs zero", 100),
    ("assumption_validation", "S_df1p5_mu2", "Student-t (df=1.5)", 100),
    ("assumption_validation", "B_p0p01_b5_a50", "Rare bonus", 100),
]
HORIZON = 100000


def read_csv(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def close(actual, expected):
    assert math.isclose(actual, expected, rel_tol=1e-10, abs_tol=1e-7), (actual, expected)


def main():
    output = ROOT / "results" / "paper"
    output.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "pdf.fonttype": 42, "ps.fonttype": 42})
    figure, axes = plt.subplots(1, 3, figsize=(6.9, 1.8))
    audit = {"horizon": HORIZON, "cases": [], "input_sha256": {}}
    for ax, (campaign, instance, title, repetitions) in zip(axes, CASES):
        folder = ROOT / "results" / campaign
        summary_path = folder / "summary.csv"
        summaries = read_csv(summary_path)
        records_path = folder / "runs.csv"
        records = read_csv(records_path) if records_path.exists() else None
        for path in [summary_path, ROOT / "configs" / f"{campaign}.json"]:
            audit["input_sha256"][str(path.relative_to(ROOT))] = hashlib.sha256(path.read_bytes()).hexdigest()
        rows = []
        for index, algorithm in enumerate(ALGORITHMS):
            selected = [r for r in summaries if r["instance"] == instance
                        and r["algorithm"] == algorithm and int(r["horizon"]) == HORIZON]
            assert len(selected) == 1
            row = selected[0]
            assert int(row["successful_runs"]) == repetitions and int(row["failed_runs"]) == 0
            mean = float(row["final_regret_mean"])
            half = 1.96 * float(row["final_regret_std"]) / math.sqrt(repetitions)
            close(mean - half, float(row["final_regret_ci95_low"]))
            close(mean + half, float(row["final_regret_ci95_high"]))
            if records is not None:
                raw = [r for r in records if r["instance"] == instance
                       and r["algorithm"] == algorithm and int(r["horizon"]) == HORIZON]
                assert len(raw) == repetitions and all(r["status"] == "ok" for r in raw)
                values = np.array([float(r["final_regret"]) for r in raw])
                close(float(values.mean()), mean)
                close(float(values.std(ddof=1)), float(row["final_regret_std"]))
            ax.errorbar(index, mean, yerr=half, fmt=["o", "x", "s", "^"][index],
                        color=["#0072B2", "#D55E00", "#009E73", "#333333"][index],
                        capsize=3, markersize=4, linewidth=1)
            rows.append({"algorithm": algorithm, "mean": mean, "ci95_half_width": half})
        ax.set_title(f"{title}\n(n={repetitions})", fontsize=8)
        ax.set_xticks(range(4), ["ETC-k", "ETC-f", "UCB", "uniINF"], fontsize=7)
        ax.set_xlim(-.45, 3.45)
        ax.set_yscale("log")
        ax.set_ylim(min(r["mean"] - r["ci95_half_width"] for r in rows) * .65,
                    max(r["mean"] + r["ci95_half_width"] for r in rows) * 1.5)
        ax.grid(axis="y", color=".9", linewidth=.5)
        ax.set_axisbelow(True)
        audit["cases"].append({"campaign": campaign, "instance": instance,
                               "repetitions": repetitions,
                               "run_level_csv_checked": records is not None, "results": rows})
    axes[0].set_ylabel("Pseudo-regret")
    figure.tight_layout(pad=.5, w_pad=1.5)
    figure.savefig(output / "essential_comparison.pdf")
    figure.savefig(output / "essential_comparison.png", dpi=200)
    plt.close(figure)
    audit["generator_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (output / "evidence.json").write_text(json.dumps(audit, indent=2) + "\n")
    print(f"Rebuilt three paper comparisons at T={HORIZON}; no simulations run.")


if __name__ == "__main__":
    main()
