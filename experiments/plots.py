"""Normal-approximation summaries and consistent Matplotlib PDF/PNG figures."""
import csv
import itertools
import json
import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .distributions import from_spec


COLORS = {"adar_etc_known": "#0072B2", "adar_etc_free": "#E69F00", "adar_ucb": "#009E73", "uniinf": "#CC79A7"}


def interval(values):
    x = np.asarray(values, dtype=float)
    if not len(x):
        return dict(n=0, mean=None, std=None, ci95_low=None, ci95_high=None)
    mean = float(x.mean())
    if len(x) == 1:
        return dict(n=1, mean=mean, std=None, ci95_low=None, ci95_high=None)
    std = float(x.std(ddof=1))
    half = 1.96*std/math.sqrt(len(x))
    return dict(n=len(x), mean=mean, std=std, ci95_low=mean-half, ci95_high=mean+half)


def write_csv(path, rows):
    rows = list(rows)
    if not rows:
        path.write_text("")
        return
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def summarize(config, records):
    groups = {}
    for r in records:
        groups.setdefault((r["instance"], r["algorithm"], r["horizon"]), []).append(r)
    summaries = []
    for instance, algorithm, horizon in itertools.product(
        config["instances"], config["algorithms"], sorted(config["horizons"])
    ):
        group = groups.get((instance["id"], algorithm["id"], horizon), [])
        successful = [r for r in group if r["status"] == "ok" and r["completed_pulls"] == horizon]
        row = {"instance": instance["id"], "algorithm": algorithm["id"], "label": algorithm["label"],
               "calibration": algorithm.get("calibration", "published"), "horizon": horizon,
               "expected_repetitions": config["repetitions"], "completed_runs": len(group),
               "successful_runs": len(successful), "failed_runs": len(group)-len(successful)}
        metrics = {"final_regret": [r["final_regret"] for r in successful],
                   "optimal_pull_fraction": [r["optimal_pull_fraction"] for r in successful],
                   "runtime_seconds": [r["runtime_seconds"] for r in successful]}
        if algorithm["type"].startswith("adar_etc"):
            committed = [r for r in successful if r["diagnostics"]["entered_commitment"]]
            metrics.update(exploration_length=[r["diagnostics"]["exploration_length"] for r in successful],
                           entered_commitment=[float(r["diagnostics"]["entered_commitment"]) for r in successful],
                           commitment_success=[float(r["commitment_success"]) for r in committed])
        for metric, values in metrics.items():
            row.update({metric+"_"+k: v for k, v in interval(values).items()})
        for arm in range(len(instance["arms"])):
            row.update({f"arm_{arm}_pulls_{k}": v for k,v in interval([r["pull_counts"][arm] for r in successful]).items()})
        summaries.append(row)
    return summaries


def paired_summaries(config, records):
    lookup = {(r["instance"], r["horizon"], r["repetition"], r["algorithm"]): r
              for r in records if r["status"] == "ok"}
    result = []
    for instance, horizon, pair in itertools.product(config["instances"], sorted(config["horizons"]), itertools.combinations(config["algorithms"], 2)):
        left, right = (a["id"] for a in pair)
        differences = []
        for rep in range(config["repetitions"]):
            a = lookup.get((instance["id"], horizon, rep, left))
            b = lookup.get((instance["id"], horizon, rep, right))
            if a is not None and b is not None:
                differences.append(a["final_regret"]-b["final_regret"])
        result.append({"instance": instance["id"], "horizon": horizon, "algorithm_a": left,
                       "algorithm_b": right, "metric": "final_regret_a_minus_b", **interval(differences)})
    return result


def style(spec):
    return dict(color=COLORS[spec["type"]], linestyle="--" if spec.get("calibration") == "practical" else "-",
                marker="s" if spec.get("calibration") == "practical" else "o", markersize=4, linewidth=1.6)


def save_figure(fig, output, name, options):
    for extension in ("png", "pdf"):
        fig.savefig(output/(name+"."+extension), dpi=options.get("dpi", 220), bbox_inches="tight")
    plt.close(fig)


def horizon_figure(config, summaries, instances, metric, ylabel, title, output, name, loglog=False):
    if not instances:
        return
    options = config.get("plotting", {})
    columns = min(len(instances), 3)
    rows = math.ceil(len(instances)/columns)
    fig, axes = plt.subplots(rows, columns, figsize=(4.15*columns, 3.1*rows), squeeze=False)
    for ax, instance in zip(axes.flat, instances):
        for spec in config["algorithms"]:
            selected = sorted([r for r in summaries if r["instance"] == instance["id"] and r["algorithm"] == spec["id"]], key=lambda r:r["horizon"])
            selected = [r for r in selected if r.get(metric+"_mean") is not None]
            if not selected:
                continue
            x = np.array([r["horizon"] for r in selected])
            y = np.array([r[metric+"_mean"] for r in selected])
            lower = np.array([r.get(metric+"_ci95_low") if r.get(metric+"_ci95_low") is not None else np.nan for r in selected])
            upper = np.array([r.get(metric+"_ci95_high") if r.get(metric+"_ci95_high") is not None else np.nan for r in selected])
            ax.plot(x, y, label=spec["label"], **style(spec))
            ax.fill_between(x, lower, upper, color=COLORS[spec["type"]], alpha=0.14, linewidth=0)
        ax.set_title(instance["id"]+": "+instance.get("short_label", instance["label"]), fontsize=10)
        ax.set_xlabel("Design horizon T (independent runs)")
        ax.set_ylabel(ylabel)
        if loglog:
            ax.set_xscale("log")
            ax.set_yscale("log")
        else:
            ax.ticklabel_format(axis="x", style="sci", scilimits=(0, 0), useMathText=True)
        if metric == "optimal_pull_fraction":
            ax.set_ylim(-0.03, 1.03)
        ax.grid(alpha=0.22, linewidth=0.6)
        ax.spines[["top", "right"]].set_visible(False)
    for ax in list(axes.flat)[len(instances):]:
        ax.set_visible(False)
    handles, labels = axes.flat[0].get_legend_handles_labels()
    fig.suptitle(title+"\nMean and 95% normal-approximation CI", fontsize=12)
    fig.legend(handles, labels, loc="lower center", ncol=min(4, len(handles)), fontsize=8, frameon=False)
    fig.tight_layout(rect=(0, 0.08 if rows == 1 else 0.05, 1, 0.88 if rows == 1 else 0.94))
    save_figure(fig, output, name, options)


def trajectory_outputs(config, records, output):
    horizon = max(config["horizons"])
    points = np.unique(np.rint(np.linspace(1, horizon, min(horizon, config.get("plotting", {}).get("trajectory_points", 200)))).astype(int))
    rows = []
    for instance, spec in itertools.product(config["instances"], config["algorithms"]):
        selected = [r for r in records if r["instance"] == instance["id"] and r["algorithm"] == spec["id"] and r["horizon"] == horizon and r["status"] == "ok"]
        if not selected:
            continue
        trajectories = []
        for r in selected:
            with np.load(output/r["trajectory_file"]) as arrays:
                trajectories.append(arrays["cumulative_pseudo_regret"][points-1])
        values = np.asarray(trajectories)
        for j, t in enumerate(points):
            rows.append({"instance": instance["id"], "algorithm": spec["id"], "design_horizon": horizon,
                         "pull": int(t), **interval(values[:,j])})
    write_csv(output/"trajectory_summary.csv", rows)
    columns = min(3, len(config["instances"]))
    nrows = math.ceil(len(config["instances"])/columns)
    fig, axes = plt.subplots(nrows, columns, figsize=(4.15*columns, 3*nrows), squeeze=False)
    for ax, instance in zip(axes.flat, config["instances"]):
        for spec in config["algorithms"]:
            selected = [r for r in rows if r["instance"] == instance["id"] and r["algorithm"] == spec["id"]]
            if not selected:
                continue
            x, y = [r["pull"] for r in selected], [r["mean"] for r in selected]
            kwargs = style(spec)
            kwargs.pop("marker")
            kwargs.pop("markersize")
            ax.plot(x, y, label=spec["label"], **kwargs)
            if selected[0]["n"] > 1:
                ax.fill_between(x, [r["ci95_low"] for r in selected], [r["ci95_high"] for r in selected], color=COLORS[spec["type"]], alpha=.14)
        ax.set_title(instance["id"]+": "+instance.get("short_label", instance["label"]), fontsize=10)
        ax.set_xlabel("Reward observations t")
        ax.set_ylabel("Cumulative pseudo-regret")
        ax.grid(alpha=.22)
        ax.spines[["top", "right"]].set_visible(False)
    for ax in list(axes.flat)[len(config["instances"]):]:
        ax.set_visible(False)
    handles, labels = axes.flat[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=min(4, len(handles)), fontsize=8, frameon=False)
    fig.suptitle(f"Trajectories at fixed design horizon T={horizon:,}\nMean and 95% normal-approximation CI", fontsize=12)
    fig.tight_layout(rect=(0,.035,1,.94))
    save_figure(fig, output/"figures", f"trajectories_T{horizon}", config.get("plotting", {}))


def generate_outputs(config, records, output, manifest):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "pdf.fonttype": 42, "ps.fonttype": 42})
    summaries = summarize(config, records)
    write_csv(output/"summary.csv", summaries)
    write_csv(output/"paired_differences.csv", paired_summaries(config, records))
    raw_rows = []
    for r in records:
        raw_rows.append({k: json.dumps(v, sort_keys=True) if isinstance(v, (dict, list)) else v for k,v in r.items()})
    write_csv(output/"runs.csv", raw_rows)
    failed = [r for r in records if r["status"] != "ok"]
    (output/"failures.json").write_text(json.dumps(failed, indent=2)+"\n")
    figures = output/"figures"
    figures.mkdir(exist_ok=True)
    if config.get("plotting", {}).get("enabled", True):
        for group, number, title in [("pareto", 1, "Pareto benchmarks"), ("student_t", 2, "Student-t benchmarks"),
                                     ("rare_spike", 3, "Bounded rare-event stress tests"), ("control", 5, "Controls satisfying the tail-sign assumption")]:
            instances = [i for i in config["instances"] if i.get("group") == group]
            horizon_figure(config, summaries, instances, "final_regret", "Final cumulative pseudo-regret", title, figures, f"figure_{number}_{group}")
            if config.get("plotting", {}).get("loglog", False):
                horizon_figure(config, summaries, instances, "final_regret", "Final cumulative pseudo-regret", title, figures, f"figure_{number}_{group}_loglog", True)
        diagnostics = [i for i in config["instances"] if i["id"] in config.get("plotting", {}).get("diagnostic_instances", ["P3", "R1", "R2"])]
        horizon_figure(config, summaries, diagnostics, "optimal_pull_fraction", "Fraction of pulls on optimal arms", "Allocation diagnostics", figures, "figure_4_diagnostics")
        if config.get("plotting", {}).get("trajectories", True):
            trajectory_outputs(config, records, output)
    expected = len(config["instances"])*len(config["horizons"])*len(config["algorithms"])*config["repetitions"]
    lines = ["# Campaign results", "", f"Completed {len(records)}/{expected} configured runs; failures: {len(failed)}.",
             "", "Intervals are mean +/- 1.96 sample SD / sqrt(n), using independent repetitions. "
             "For n=1 no interval is reported. Missing/failed runs are counted in summary.csv. "
             "These are finite-horizon results; empirical growth does not establish asymptotic exponents.",
             "", "All rewards use fixed distributions across horizons. Horizon runs are independent. "
             "Within each horizon/repetition, per-arm observations are paired across algorithms.", "", "## Assumption audit", ""]
    for i in config["instances"]:
        info = manifest["instances"][i["id"]]
        lines.append(f'- **{i["id"]}**: {info["tail_sign_assumption"]["status"]}; {info["tail_sign_assumption"]["reason"]} '
                     f'Unique optimum: {info["unique_optimal_arm"]}. The supplied epsilon={i["epsilon"]} has a finite raw moment on every arm.')
    maximum = max(config["horizons"])
    lines += ["", f"## Results at T={maximum:,}", "", "| Instance | Algorithm | Successful / expected | Regret mean [95% CI] | Optimal-pull fraction |", "|---|---|---:|---:|---:|"]
    for row in summaries:
        if row["horizon"] != maximum:
            continue
        m = row["final_regret_mean"]
        low, high = row["final_regret_ci95_low"], row["final_regret_ci95_high"]
        regret = "unavailable" if m is None else (f"{m:.2f}" if low is None else f"{m:.2f} [{low:.2f}, {high:.2f}]")
        fraction = row["optimal_pull_fraction_mean"]
        lines.append(f'| {row["instance"]} | {row["label"]} | {row["successful_runs"]} / {row["expected_repetitions"]} | {regret} | {fraction:.3f} |' if fraction is not None else f'| {row["instance"]} | {row["label"]} | 0 / {row["expected_repetitions"]} | unavailable | unavailable |')
    lines += ["", "## Diagnostics and limitations", "", "For every ETC run, runs.csv and the raw JSON record exploration length, "
              "entry into commitment, the chosen arm, and correctness when commitment occurs. "
              "UCB records forced selections, threshold nonexistence and any odd last pull. "
              "uniINF records skipped and clipped observations and final S. "
              "All numerical warnings and failures are retained. No failures are replaced by arbitrary actions.",
              "", "The supplied seven positive-mean benchmarks all violate the common tail-sign assumption at M=0. "
              "The nonpositive controls, when configured, provide complementary favorable cases. "
              "The AdaR-UCB guard discrepancy is resolved explicitly in IMPLEMENTATION_NOTES.md.",
              "", "Use paired_differences.csv for paired contrasts within an instance and horizon; "
              "no raw regret is pooled across instances. Practical ETC curves, if selected, are named practical and dashed. "
              "Theoretical constants remain the principal configuration.", ""]
    (output/"REPORT.md").write_text("\n".join(lines))
