#!/usr/bin/env python3
"""Compute task-level anchor action-error preflight from a frozen curator NPZ."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    with np.load(args.input, allow_pickle=False) as archive:
        tasks = archive["tasks"].astype(str)
        pred_normalized = archive["a_pred_normalized"].astype(np.float64)
        target_normalized = archive["a_gt_normalized"].astype(np.float64)
        pred_absolute = archive["a_pred_absolute"].astype(np.float64)
        target_absolute = archive["a_gt_absolute"].astype(np.float64)

    per_demo_normalized = np.mean((pred_normalized - target_normalized) ** 2, axis=(1, 2))
    per_demo_absolute = np.mean((pred_absolute - target_absolute) ** 2, axis=(1, 2))
    summaries: dict[str, dict[str, float | int]] = {}
    for task in sorted(set(tasks.tolist())):
        mask = tasks == task
        summaries[task] = {
            "demo_count": int(mask.sum()),
            "normalized_action_mse_mean": float(per_demo_normalized[mask].mean()),
            "normalized_action_mse_median": float(np.median(per_demo_normalized[mask])),
            "normalized_action_mse_std": float(per_demo_normalized[mask].std(ddof=0)),
            "absolute_action_mse_mean": float(per_demo_absolute[mask].mean()),
        }

    target_task = "place_dual_shoes"
    target_mean = float(summaries[target_task]["normalized_action_mse_mean"])
    other_means = [
        float(values["normalized_action_mse_mean"])
        for task, values in summaries.items()
        if task != target_task
    ]
    result = {
        "schema_version": "anchor_action_error_preflight_v1",
        "input_path": str(args.input.resolve()),
        "input_bytes": args.input.stat().st_size,
        "input_sha256": sha256_file(args.input),
        "calculation": "mean((a_pred_normalized - a_gt_normalized)^2) over action-step and action dimensions, summarized over demos by task",
        "no_training_or_rollout_executed": True,
        "demo_count": int(len(tasks)),
        "task_count": len(summaries),
        "tasks": summaries,
        "place_dual_shoes_ratio_to_other_task_mean": target_mean / float(np.mean(other_means)),
        "place_dual_shoes_ratio_to_next_highest_task": target_mean / max(other_means),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"output": str(args.output), "input_sha256": result["input_sha256"], "task_count": result["task_count"]}, sort_keys=True))


if __name__ == "__main__":
    main()
