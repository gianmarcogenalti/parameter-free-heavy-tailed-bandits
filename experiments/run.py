"""Run, checkpoint and resume all comparisons from one JSON configuration."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
import sys
import time
import traceback
import warnings
import numpy as np
from .algorithms import make_algorithm
from .distributions import from_spec, sign_assumption, validate_epsilon


ROOT = Path(__file__).resolve().parent.parent


def stable_words(name):
    return list(np.frombuffer(hashlib.sha256(name.encode()).digest()[:16], dtype="<u4").astype(int).tolist())


def seed_entropy(base_seed, instance_id, horizon, repetition, namespace, index=0):
    return [base_seed, *stable_words(instance_id), horizon, repetition, namespace, index]


def algorithm_entropy(base_seed, instance_id, horizon, repetition, algorithm_id):
    return seed_entropy(base_seed, instance_id, horizon, repetition, 2) + stable_words(algorithm_id)


class RewardTape:
    """Simulator-owned independent per-arm streams, paired across algorithms."""
    def __init__(self, distributions, horizon, base_seed, instance_id, repetition):
        self.entropies = [seed_entropy(base_seed, instance_id, horizon, repetition, 1, i)
                          for i in range(len(distributions))]
        self.values = [np.asarray(d.sample(np.random.default_rng(np.random.SeedSequence(s)), horizon), dtype=float)
                       for d, s in zip(distributions, self.entropies)]
        self.counts = np.zeros(len(distributions), dtype=int)

    def pull(self, arm, number):
        start = self.counts[arm]
        end = start+number
        if end > len(self.values[arm]):
            raise RuntimeError("Reward tape exhausted")
        rewards = self.values[arm][start:end]
        if not np.all(np.isfinite(rewards)):
            raise FloatingPointError("Nonfinite reward generated; no clipping has been applied")
        self.counts[arm] = end
        return rewards


def simulate(instance, algorithm_spec, horizon, repetition, base_seed, calibrations, save_rewards=False):
    """Never passes means, u, distribution objects or tapes to a learner."""
    started = time.perf_counter()
    distributions = [from_spec(s) for s in instance["arms"]]
    means = np.array([d.mean for d in distributions])
    gaps = means.max()-means
    entropy = algorithm_entropy(base_seed, instance["id"], horizon, repetition, algorithm_spec["id"])
    actions = np.empty(horizon, dtype=np.int32)
    rewards_array = np.empty(horizon) if save_rewards else None
    record = {"instance": instance["id"], "algorithm": algorithm_spec["id"],
              "horizon": horizon, "repetition": repetition, "base_seed": base_seed,
              "algorithm_seed_entropy": entropy, "algorithm_spec": algorithm_spec,
              "status": "ok", "warnings": [], "error": None}
    completed, learner = 0, None
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        try:
            with np.errstate(over="raise", invalid="raise", divide="raise"):
                tape = RewardTape(distributions, horizon, base_seed, instance["id"], repetition)
                record["reward_seed_entropies"] = tape.entropies
                learner = make_algorithm(algorithm_spec, len(means), horizon,
                                         np.random.default_rng(np.random.SeedSequence(entropy)),
                                         instance["epsilon"], calibrations)
                while completed < horizon:
                    arm = learner.select()
                    if not isinstance(arm, (int, np.integer)) or not 0 <= arm < len(means):
                        raise RuntimeError(f"Invalid selected arm {arm}")
                    number = min(learner.pull_size, horizon-completed)
                    rewards = tape.pull(arm, number)
                    actions[completed:completed+number] = arm
                    if save_rewards:
                        rewards_array[completed:completed+number] = rewards
                    completed += number  # Observations count even if their following update fails.
                    learner.observe(arm, rewards)
        except Exception as error:
            record.update(status="failed", error=f"{type(error).__name__}: {error}", traceback=traceback.format_exc())
        record["warnings"] = [f"{w.category.__name__}: {w.message}" for w in caught]
    actions = actions[:completed]
    regret = np.cumsum(gaps[actions])
    counts = np.bincount(actions, minlength=len(means))
    final = float(regret[-1]) if completed else 0.0
    decomposition = float(counts @ gaps)
    if not np.isclose(final, decomposition, rtol=1e-10, atol=1e-10):
        record.update(status="failed", error="Pseudo-regret does not match the gap decomposition")
    diagnostics = learner.diagnostics() if learner is not None else {}
    record.update(completed_pulls=completed, means=means.tolist(), gaps=gaps.tolist(),
                  pull_counts=counts.tolist(), final_regret=final, gap_decomposition=decomposition,
                  optimal_pull_fraction=float(counts[gaps == 0].sum()/completed) if completed else None,
                  diagnostics=diagnostics, runtime_seconds=time.perf_counter()-started)
    if "entered_commitment" in diagnostics:
        arm = diagnostics["committed_arm"]
        record["commitment_success"] = bool(gaps[arm] == 0) if arm is not None else None
    arrays = {"actions": actions, "cumulative_pseudo_regret": regret}
    if save_rewards:
        arrays["rewards"] = rewards_array[:completed]
    return record, arrays


def atomic_json(path, value):
    temporary = path.with_suffix(path.suffix+".tmp")
    temporary.write_text(json.dumps(value, indent=2, allow_nan=False)+"\n")
    temporary.replace(path)


def run_job(config, instance, algorithm, horizon, repetition, output):
    record, arrays = simulate(instance, algorithm, horizon, repetition, config["base_seed"],
                              config["etc_calibrations"], config.get("save_rewards", False))
    name = f'{instance["id"]}__{algorithm["id"]}__T{horizon}__r{repetition:04d}'
    folder = Path(output)/"raw"
    array_path = folder/(name+".npz")
    temporary = folder/(name+".tmp.npz")
    np.savez_compressed(temporary, **arrays)
    temporary.replace(array_path)
    record["trajectory_file"] = str(Path("raw")/array_path.name)
    atomic_json(folder/(name+".json"), record)  # JSON completion marker comes last.
    return record


def validate_config(config):
    def integer(value, minimum):
        return isinstance(value, int) and not isinstance(value, bool) and value >= minimum
    if not config.get("instances") or not config.get("algorithms"):
        raise ValueError("Configure at least one instance and algorithm")
    if not config.get("horizons") or any(not integer(t, 1) for t in config["horizons"]):
        raise ValueError("Horizons must be positive integers")
    if len(config["horizons"]) != len(set(config["horizons"])):
        raise ValueError("Duplicate horizons")
    if not integer(config.get("repetitions"), 1) or not integer(config.get("base_seed"), 0):
        raise ValueError("Use positive repetitions and a nonnegative integer base seed")
    workers = config.get("execution", {}).get("workers", 1)
    if not integer(workers, 1):
        raise ValueError("workers must be a positive integer")
    for field in ("instances", "algorithms"):
        ids = [s["id"] for s in config[field]]
        if len(ids) != len(set(ids)) or any(not s or any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-" for c in s) for s in ids):
            raise ValueError(f"{field} IDs must be unique and use letters, digits, underscores or hyphens")
    for instance in config["instances"]:
        validate_epsilon(instance["epsilon"])
        distributions = [from_spec(s) for s in instance["arms"]]
        if len(distributions) < 2:
            raise ValueError("Benchmarks require at least two arms")
        for distribution in distributions:
            distribution.validate_moment(instance["epsilon"])
        for algorithm in config["algorithms"]:
            for horizon in config["horizons"]:
                make_algorithm(algorithm, len(distributions), horizon, np.random.default_rng(0),
                               instance["epsilon"], config["etc_calibrations"])


def provenance(config):
    files = sorted((ROOT/"experiments").glob("*.py")) + sorted((ROOT/"references").glob("*.pdf"))
    hashes = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    return {"configuration": config, "source_sha256": hashes,
            "python": sys.version, "platform": platform.platform(),
            "packages": {p: importlib.metadata.version(p) for p in ("numpy", "scipy", "matplotlib")},
            "rng": "numpy.default_rng / PCG64 / SeedSequence; seed namespaces documented in IMPLEMENTATION_NOTES.md",
            "instances": {i["id"]: {"distributions": [from_spec(s).metadata() for s in i["arms"]],
                                     "tail_sign_assumption": sign_assumption([from_spec(s) for s in i["arms"]]),
                                     "unique_optimal_arm": sum(d.mean == max(from_spec(s).mean for s in i["arms"]) for d in [from_spec(s) for s in i["arms"]]) == 1}
                          for i in config["instances"]}}


def run_campaign(config, output, max_experiments=None):
    validate_config(config)
    output = Path(output).resolve()
    (output/"raw").mkdir(parents=True, exist_ok=True)
    manifest = provenance(config)
    fingerprint = hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()
    manifest["fingerprint"] = fingerprint
    path = output/"manifest.json"
    if path.exists() and json.loads(path.read_text())["fingerprint"] != fingerprint:
        raise ValueError(f"Existing run at {output} has different config, code or packages. Use a new output directory.")
    atomic_json(path, manifest)
    atomic_json(output/"config.json", config)
    jobs, records = [], []
    for instance in config["instances"]:
        for horizon in config["horizons"]:
            for repetition in range(config["repetitions"]):
                for algorithm in config["algorithms"]:
                    name = f'{instance["id"]}__{algorithm["id"]}__T{horizon}__r{repetition:04d}'
                    saved = output/"raw"/(name+".json")
                    if saved.exists():
                        record = json.loads(saved.read_text())
                        if not (output/record["trajectory_file"]).exists():
                            raise ValueError(f"Missing trajectory for completed run {saved}")
                        records.append(record)
                    else:
                        jobs.append((config, instance, algorithm, horizon, repetition, str(output)))
    total = len(records)+len(jobs)
    if max_experiments is not None:
        jobs = jobs[:max_experiments]
    print(f"Output: {output}\nCompleted checkpoints: {len(records)}/{total}; scheduled: {len(jobs)}", flush=True)
    workers = config.get("execution", {}).get("workers", 1)
    started = time.perf_counter()

    def collect(record):
        records.append(record)
        atomic_json(output/"progress.json", {"completed": len(records), "expected": total,
                    "failed": sum(r["status"] != "ok" for r in records),
                    "complete": len(records) == total})
        if len(records) % 20 == 0 or record["status"] != "ok" or len(records) == total:
            print(f'{len(records)}/{total}: {record["instance"]} {record["algorithm"]} '
                  f'T={record["horizon"]} r={record["repetition"]} {record["status"]} '
                  f'({time.perf_counter()-started:.1f}s this invocation)', flush=True)
    if workers == 1:
        for args in jobs:
            collect(run_job(*args))
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            futures = [pool.submit(run_job, *args) for args in jobs]
            for future in as_completed(futures):
                collect(future.result())
    records.sort(key=lambda r: (r["instance"], r["horizon"], r["algorithm"], r["repetition"]))
    atomic_json(output/"progress.json", {"completed": len(records), "expected": total,
                "failed": sum(r["status"] != "ok" for r in records), "complete": len(records) == total})
    from .plots import generate_outputs
    generate_outputs(config, records, output, manifest)
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", help="Override the configured output directory")
    parser.add_argument("--max-experiments", type=int, help="Run at most this many new jobs, saving a resumable partial campaign")
    args = parser.parse_args()
    config = json.loads(Path(args.config).read_text())
    output = args.output or config["output_directory"]
    if args.max_experiments is not None and args.max_experiments < 1:
        parser.error("--max-experiments must be positive")
    records = run_campaign(config, output, args.max_experiments)
    if any(r["status"] != "ok" for r in records):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
