#!/usr/bin/env python3
"""Integrate the learnability prior-work denominator and duplication chronology."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Iterator, Sequence

try:
    from scripts.build_learnability_recall_registry import (
        ALLOWED_DISPOSITIONS,
        LEARNABILITY_RE,
        ROLE_CONTENT_RE,
        STATUS_LINE_RE,
        artifact_classes,
        canonical_json,
        derive_proposal_map,
        extract_status_values,
        merge_candidate_parts,
        sha256_bytes,
        sha256_file,
        verify_bundle,
    )
except ModuleNotFoundError:  # direct `python scripts/...` execution
    from build_learnability_recall_registry import (
        ALLOWED_DISPOSITIONS,
        LEARNABILITY_RE,
        ROLE_CONTENT_RE,
        STATUS_LINE_RE,
        artifact_classes,
        canonical_json,
        derive_proposal_map,
        extract_status_values,
        merge_candidate_parts,
        sha256_bytes,
        sha256_file,
        verify_bundle,
    )

CLOUD_ROLE_RE = re.compile(
    r"(?i)(?:^|[/_.-])(?:plans?|protocols?|preregs?|preregistrations?|"
    r"authorizations?|preflights?|contracts?|results?|status(?:es)?|metrics?|"
    r"scores?|subsets?|manifests?|receipts?|verdicts?|decisions?|adjudications?|"
    r"audits?|analys(?:is|es)|stats|statistics|gates?|attempts?|progress|"
    r"histor(?:y|ies)|summar(?:y|ies)|ledgers?)(?:[/_.-]|$)"
)
CLOUD_HIGH_SIGNAL = {
    "results", "result", "evaluations", "evaluation", "curation", "plans",
    "plan", "reports", "status", "metrics", "experiments", "experiment",
}
CLOUD_EXTENSIONS = {
    ".json", ".jsonl", ".md", ".txt", ".csv", ".tsv", ".yaml", ".yml",
    ".toml", ".npz", ".npy", ".parquet", ".pkl", ".pickle", ".py",
    ".ipynb", ".sh",
}
CLOUD_RAW_SUBSTRATE_RE = re.compile(
    r"(?i)(behavior_trace|rollout_trace|frames?|video|episode[_-]?trace)"
)
CLOUD_GENERIC_CHECKPOINT_FILES = {
    "config.json", "tokenizer.json", "tokenizer_config.json", "special_tokens_map.json",
    "generation_config.json", "preprocessor_config.json", "processor_config.json",
}
CURRENT_CONFIRMATION_QUESTION = (
    "Whether the prospectively sealed PCA-20 low-leverage selector retains low-vs-high "
    "polarity and low-vs-random performance across training seeds 9137/9138/9139, and "
    "whether the seed-9137 low-vs-random comparison persists when matched scenarios "
    "increase from 20 to 60 per task."
)


def now_utc() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.open() if line.strip()]


def iter_jsonl(path: Path) -> Iterator[dict[str, Any]]:
    with path.open() as handle:
        for line in handle:
            if line.strip():
                yield json.loads(line)


def modal_hash_rows(hashes_root: Path, volume: str) -> dict[str, dict[str, Any]]:
    """Merge base and shard hash receipts, preferring successful/newer rows."""
    rows: dict[str, dict[str, Any]] = {}
    for path in sorted(hashes_root.glob(f"{volume}*.jsonl")):
        for row in iter_jsonl(path):
            if str(row.get("volume")) != volume:
                continue
            remote = str(row["path"])
            current = rows.get(remote)
            new_rank = (
                1 if row.get("payload_status") == "hashed" and row.get("sha256") else 0,
                int(row.get("provider_mtime") or 0),
            )
            current_rank = (
                1 if current and current.get("payload_status") == "hashed" and current.get("sha256") else 0,
                int(current.get("provider_mtime") or 0) if current else -1,
            )
            if current is None or new_rank > current_rank:
                rows[remote] = row
    return rows


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
    os.replace(temporary, path)


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    count = 0
    with temporary.open("w") as handle:
        for row in rows:
            handle.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n")
            count += 1
    os.replace(temporary, path)
    return count


def copy_jsonl_parts(destination: Path, parts: Sequence[Path]) -> int:
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(destination.suffix + ".tmp")
    count = 0
    with temporary.open("wb") as output:
        for part in parts:
            with part.open("rb") as source:
                for line in source:
                    if line.strip():
                        output.write(line)
                        count += 1
    os.replace(temporary, destination)
    return count


def cloud_candidate(metadata: dict[str, Any]) -> bool:
    if int(metadata.get("type", 0)) != 1:
        return False
    remote = str(metadata.get("path", ""))
    path = Path(remote)
    suffix = path.suffix.lower()
    basename = path.name
    if suffix not in CLOUD_EXTENSIONS or CLOUD_RAW_SUBSTRATE_RE.search(basename):
        return False
    lower_parts = {part.lower() for part in path.parts}
    if ".venv" in lower_parts or "site-packages" in lower_parts:
        return False
    if suffix in {".py", ".sh", ".ipynb"} and lower_parts.intersection(
        {"robotwin", "rmbench", "curobo", "openpi"}
    ):
        return False
    if "/checkpoints/" in f"/{remote}" and basename.lower() in CLOUD_GENERIC_CHECKPOINT_FILES:
        return False
    direct_parent = path.parent.name.lower()
    near_parents = {parent.name.lower() for parent in list(path.parents)[:3]}
    return bool(
        CLOUD_ROLE_RE.search(basename)
        or direct_parent in CLOUD_HIGH_SIGNAL
        or (suffix in {".npz", ".npy"} and "curation" in near_parents)
    )


def local_enrichment(paths: Sequence[Path]) -> dict[str, dict[str, Any]]:
    enriched: dict[str, dict[str, Any]] = {}
    for root in paths:
        if not root.exists():
            continue
        candidates = [root] if root.is_file() else sorted(path for path in root.rglob("*") if path.is_file())
        for path in candidates:
            try:
                size = path.stat().st_size
                digest = sha256_file(path)
            except OSError:
                continue
            record = enriched.setdefault(
                digest,
                {"local_custody_paths": [], "status_values": [], "scientific_question": None},
            )
            record["local_custody_paths"].append(str(path))
            if path.suffix.lower() != ".json" or size > 4_000_000:
                continue
            try:
                body = path.read_text(errors="replace")
                parsed = json.loads(body)
            except (OSError, json.JSONDecodeError):
                continue
            record["status_values"].extend(extract_status_values(path, body))
            if isinstance(parsed, dict):
                for key in ("scientific_question", "question", "primary_question"):
                    value = parsed.get(key)
                    if isinstance(value, str) and value.strip():
                        record["scientific_question"] = value.strip()
                        break
    for record in enriched.values():
        record["local_custody_paths"] = sorted(set(record["local_custody_paths"]))
        record["status_values"] = list(dict.fromkeys(record["status_values"]))
    return enriched


def load_file_parts(
    config_path: Path,
    parts_root: Path,
) -> tuple[list[list[dict[str, Any]]], list[Path], list[dict[str, Any]], dict[str, Any]]:
    config = json.loads(config_path.read_text())
    expected_ids = [str(source["id"]) for source in config["sources"]] + ["curated-vault"]
    candidate_parts: list[list[dict[str, Any]]] = []
    universe_parts: list[Path] = []
    coverage_parts: list[dict[str, Any]] = []
    missing: list[str] = []
    for source_id in expected_ids:
        root = parts_root / source_id
        universe = root / "file-universe.jsonl"
        candidates = root / "candidates.files.jsonl"
        coverage = root / "coverage.files.json"
        if not (universe.is_file() and candidates.is_file() and coverage.is_file()):
            missing.append(source_id)
            continue
        candidate_parts.append(load_jsonl(candidates))
        universe_parts.append(universe)
        coverage_parts.append(json.loads(coverage.read_text()))
    return candidate_parts, universe_parts, coverage_parts, {
        "configured_source_ids": [str(source["id"]) for source in config["sources"]],
        "expected_part_ids": expected_ids,
        "completed_part_ids": [source_id for source_id in expected_ids if source_id not in missing],
        "missing_part_ids": missing,
    }


def pane_records(captures: Sequence[tuple[str, Path]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    universe: list[dict[str, Any]] = []
    candidates: list[dict[str, Any]] = []
    for name, path in captures:
        payload = path.read_bytes()
        digest = hashlib.sha256(payload).hexdigest()
        candidates.append(
            {
                "candidate_id": f"candidate:pane-capture:{name}:{digest[:20]}",
                "store": "pane",
                "source_id": f"tmux:{name}",
                "primary_locator": f"tmux://{name}/retained-scrollback",
                "local_custody_path": str(path),
                "bytes": len(payload),
                "sha256": digest,
                "primary_bytes_status": "captured",
                "artifact_classes": ["pane_history", "custody"],
                "candidate_reasons": ["authorized named-pane retained scrollback capture"],
                "relevant": True,
                "status_values": [],
                "aliases": [],
            }
        )
        for number, line in enumerate(payload.splitlines(keepends=True), start=1):
            text = line.decode("utf-8", "replace")
            role_signal = bool(ROLE_CONTENT_RE.search(text))
            learnability_signal = bool(LEARNABILITY_RE.search(text))
            candidate = role_signal and learnability_signal
            universe_id = f"pane-line:{name}:{number}"
            universe.append(
                {
                    "universe_id": universe_id,
                    "source_id": f"tmux:{name}",
                    "primary_locator": f"tmux://{name}/retained-scrollback#line={number}",
                    "bytes": len(line),
                    "candidate": candidate,
                    "selection": {
                        "artifact_role_fingerprint": role_signal,
                        "learnability_fingerprint": learnability_signal,
                    },
                }
            )
            if not candidate:
                continue
            candidates.append(
                {
                    "candidate_id": f"candidate:{universe_id}",
                    "universe_id": universe_id,
                    "store": "pane-line",
                    "source_id": f"tmux:{name}",
                    "primary_locator": f"tmux://{name}/retained-scrollback#line={number}",
                    "local_custody_path": str(path),
                    "bytes": len(line),
                    "sha256": hashlib.sha256(line).hexdigest(),
                    "primary_bytes_status": "captured",
                    "artifact_classes": artifact_classes(Path(f"pane-{name}-{number}.txt"), text),
                    "candidate_reasons": ["learnability and artifact-role fingerprints in authorized retained scrollback"],
                    "relevant": True,
                    "status_values": [match.group(1).strip() for match in STATUS_LINE_RE.finditer(text)],
                    "excerpt_redacted": text[:500],
                    "aliases": [],
                }
            )
    return universe, candidates


def advisor_records(path: Path) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]]]:
    spec = importlib.util.spec_from_file_location("learnability_advisor_registry_source", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import advisor ledger: {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    experiments = list(module.EXPERIMENTS)
    candidates: list[dict[str, Any]] = []
    proposal_overrides: dict[str, dict[str, Any]] = {}
    status_classification = {
        "supported": "already answered",
        "null": "already answered",
        "historical": "already answered",
        "mixed": "partially answered",
        "blocked": "invalidated",
        "provisional": "invalidated",
        "planned": "unanswered",
    }
    for row in experiments:
        payload = canonical_json(row).encode("utf-8")
        experiment_id = str(row["id"])
        candidate_id = f"candidate:advisor-ledger:{experiment_id}"
        status = str(row.get("status", "")).lower()
        classes = ["advisor_ledger", "plan_or_protocol"]
        if status in {"supported", "null", "historical", "mixed", "blocked", "provisional"}:
            classes.extend(["result", "verdict"])
        manual_disposition = {
            "blocked": "blocked",
            "provisional": "invalid",
        }.get(status, "included")
        candidates.append(
            {
                "candidate_id": candidate_id,
                "store": "advisor-ledger-entry",
                "source_id": "9d-learnability-integration",
                "primary_locator": f"{path}#EXPERIMENTS[{experiment_id}]",
                "bytes": len(payload),
                "sha256": hashlib.sha256(payload).hexdigest(),
                "primary_bytes_status": "canonical entry bytes",
                "artifact_classes": sorted(set(classes)),
                "candidate_reasons": ["first-party advisor experiment ledger entry"],
                "relevant": True,
                "status_values": [status.upper()],
                "manual_disposition": manual_disposition,
                "manual_disposition_reason": f"advisor ledger status {status!r}",
                "advisor_entry": row,
                "aliases": [],
            }
        )
        boundary = row.get("does_not_establish")
        if isinstance(boundary, list):
            boundary_text = "; ".join(str(value) for value in boundary)
        else:
            boundary_text = str(boundary or "").strip()
        if status == "planned":
            unknown = str(row.get("what_tested") or row.get("claim") or row.get("name"))
        elif boundary_text:
            unknown = f"Remaining boundary recorded by the prior ledger: {boundary_text}"
        else:
            unknown = (
                "None under the ledger's bounded estimand; a new run must declare a distinct "
                "learner, data unit, intervention, comparator, endpoint, or robustness axis."
            )
        proposal_overrides[candidate_id] = {
            "classification": status_classification.get(status, "partially answered"),
            "exact_incremental_unknown": unknown,
            "mapping_basis": "first-party advisor ledger status and does_not_establish boundary",
        }
    return candidates, proposal_overrides


def confirmation_records(
    authorization_path: Path,
    status_manifest_path: Path,
    result_path: Path | None = None,
    parent_result_path: Path | None = None,
) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]], dict[str, Any]]:
    authorization_bytes = authorization_path.read_bytes()
    authorization = json.loads(authorization_bytes)
    status_manifest = json.loads(status_manifest_path.read_text()) if status_manifest_path.is_file() else {"rows": []}
    result_bytes = result_path.read_bytes() if result_path and result_path.is_file() else None
    result = json.loads(result_bytes) if result_bytes is not None else None
    terminal_complete = result is not None
    terminal_status = str(result.get("terminal_status")) if result else None
    binding_verification: dict[str, Any] = {"passed": not terminal_complete, "new_receipt_count": 0}
    if result is not None:
        errors: list[str] = []
        authorization_sha = hashlib.sha256(authorization_bytes).hexdigest()
        if result.get("authorization", {}).get("sha256") != authorization_sha:
            errors.append("authorization payload hash mismatch")
        if result.get("confirmation_contract_sha256") != authorization.get("contract_sha256"):
            errors.append("confirmation contract hash mismatch")
        manifest_map = {
            str(row.get("remote_path")): str(row.get("sha256"))
            for row in status_manifest.get("rows", [])
            if row.get("payload_status") == "retrieved"
        }
        result_refs: list[tuple[str, str]] = []
        result_refs.extend(
            (str(value["path"]).removeprefix("/cache/"), str(value["sha256"]))
            for value in result.get("training", {}).values()
        )
        result_refs.extend(
            (str(value["path"]).removeprefix("/cache/"), str(value["sha256"]))
            for value in result.get("seed_replication", {}).get("cells", {}).values()
            if "confirmation_seed_replication_same20" in str(value.get("path", ""))
        )
        result_refs.extend(
            (str(value["path"]).removeprefix("/cache/"), str(value["sha256"]))
            for value in result.get("seed_9137_episode_extension", {}).get("extension_cells", {}).values()
        )
        if len(result_refs) != 38:
            errors.append(f"expected 38 new receipt references, found {len(result_refs)}")
        if set(path for path, _ in result_refs) != set(manifest_map):
            errors.append("terminal-result receipt paths do not equal status-manifest paths")
        elif any(manifest_map[path] != digest for path, digest in result_refs):
            errors.append("terminal-result receipt payload hash mismatch")
        parent_sha = None
        if parent_result_path and parent_result_path.is_file():
            parent_sha = sha256_file(parent_result_path)
            if parent_sha != result.get("parent_result", {}).get("sha256"):
                errors.append("parent E10 result hash mismatch")
        else:
            errors.append("parent E10 result payload not supplied")
        if errors:
            raise ValueError("confirmation binding verification failed: " + "; ".join(errors))
        binding_verification = {
            "passed": True,
            "authorization_sha256": authorization_sha,
            "contract_sha256": authorization.get("contract_sha256"),
            "new_receipt_count": len(result_refs),
            "parent_result_sha256": parent_sha,
        }
    resolved_unknown = (
        "None under the sealed confirmation contract: neither paired seed robustness contrast nor "
        "the separate seed-9137 60-episode low-vs-random extension cleared zero. Any new work must "
        "declare a distinct estimand, identity, and authorization."
    )
    status_by_key = {
        (str(row["stage"]), int(row["job_index"])): row
        for row in status_manifest.get("rows", [])
    }
    candidates: list[dict[str, Any]] = []
    overrides: dict[str, dict[str, Any]] = {}
    groups = [
        ("training", authorization["training_jobs"]),
        ("seed_evaluation", authorization["seed_evaluation_jobs"]),
        ("episode_extension", authorization["extension_jobs"]),
    ]
    for stage, jobs in groups:
        for index, job in enumerate(jobs):
            status = status_by_key.get((stage, index), {})
            envelope = {
                "authorization_sha256": hashlib.sha256(authorization_bytes).hexdigest(),
                "stage": stage,
                "job_index": index,
                "job": job,
                "status_cut": status,
            }
            payload = canonical_json(envelope).encode("utf-8")
            candidate_id = f"candidate:active-confirmation:{stage}:{index:02d}"
            if stage == "training":
                unknown = (
                    "Whether this authorized training seed produces the checkpoint required for "
                    "the paired seed-robustness evaluation; training completion alone has no scientific endpoint."
                )
            elif stage == "seed_evaluation":
                unknown = (
                    f"Whether the sealed arm outcome at seed {job['training_seed']} on task "
                    f"{job['task']} contributes to persistence of low-vs-high polarity and the low-vs-random gap."
                )
            else:
                unknown = (
                    f"Whether the seed-9137 {job['arm']} outcome on task {job['task']} over pool "
                    "indices 20-59 changes the matched low-vs-random conclusion when combined with indices 0-19."
                )
            candidates.append(
                {
                    "candidate_id": candidate_id,
                    "store": "active-contract-cell",
                    "source_id": "modal:nined-rmbench-pi05-memory",
                    "primary_locator": f"modal-contract://pca20-confirmation/{stage}[{index}]",
                    "bytes": len(payload),
                    "sha256": hashlib.sha256(payload).hexdigest(),
                    "primary_bytes_status": "authorization job plus read-only status-cut bytes",
                    "artifact_classes": (
                        ["plan_or_protocol", "result", "status"]
                        if terminal_complete
                        else ["active_run", "plan_or_protocol", "status"]
                    ),
                    "candidate_reasons": ["job explicitly enumerated by prospectively sealed confirmation authorization"],
                    "relevant": True,
                    "status_values": [terminal_status or "ACTIVE"],
                    "manual_disposition": "included" if terminal_complete else "active",
                    "manual_disposition_reason": (
                        "cell is bound into the terminal confirmation aggregate"
                        if terminal_complete
                        else "parent confirmation remains active until a terminal aggregate is sealed"
                    ),
                    "scientific_question": unknown,
                    "was_active_at_task_start": True,
                    "terminal_result_sha256": hashlib.sha256(result_bytes).hexdigest() if result_bytes else None,
                    "confirmation_stage": stage,
                    "job": job,
                    "status_cut": status,
                    "aliases": [],
                }
            )
            overrides[candidate_id] = {
                "classification": "already answered" if terminal_complete else "active",
                "exact_incremental_unknown": resolved_unknown if terminal_complete else unknown,
                "mapping_basis": (
                    "sealed authorization, 38 retrieved status receipts, and terminal confirmation aggregate"
                    if terminal_complete
                    else "sealed confirmation authorization and current read-only status cut"
                ),
            }
    aggregate_payload = result_bytes or canonical_json(
        {
            "authorization_sha256": hashlib.sha256(authorization_bytes).hexdigest(),
            "question": CURRENT_CONFIRMATION_QUESTION,
            "job_counts": {"training": 6, "seed_evaluation": 24, "episode_extension": 8},
        }
    ).encode("utf-8")
    aggregate_id = "candidate:active-confirmation:aggregate"
    candidates.append(
        {
            "candidate_id": aggregate_id,
            "store": "active-contract",
            "source_id": "modal:nined-rmbench-pi05-memory",
            "primary_locator": (
                "modal://nined-rmbench-pi05-memory/rmbench_pi05_memory/robotwin_group_truth_v1/curation/"
                "label_free_curator_v1_working_recipe_pca20_confirmation_v1/RESULT.json"
                if terminal_complete
                else "modal-contract://pca20-confirmation/aggregate"
            ),
            "bytes": len(aggregate_payload),
            "sha256": hashlib.sha256(aggregate_payload).hexdigest(),
            "primary_bytes_status": (
                "read-only retrieved terminal result payload"
                if terminal_complete
                else "canonical authorization-bound aggregate record"
            ),
            "artifact_classes": (
                ["plan_or_protocol", "result", "verdict", "status"]
                if terminal_complete
                else ["active_run", "plan_or_protocol", "status"]
            ),
            "candidate_reasons": [
                "terminal prospectively sealed confirmation aggregate"
                if terminal_complete
                else "active prospectively sealed confirmation aggregate"
            ],
            "relevant": True,
            "status_values": [terminal_status or "ACTIVE"],
            "manual_disposition": "included" if terminal_complete else "active",
            "manual_disposition_reason": (
                "terminal aggregate RESULT.json retrieved and hash-bound"
                if terminal_complete
                else "terminal aggregate RESULT.json not present at status cut"
            ),
            "scientific_question": CURRENT_CONFIRMATION_QUESTION,
            "was_active_at_task_start": True,
            "aliases": [],
        }
    )
    overrides[aggregate_id] = {
        "classification": "already answered" if terminal_complete else "active",
        "exact_incremental_unknown": resolved_unknown if terminal_complete else CURRENT_CONFIRMATION_QUESTION,
        "mapping_basis": (
            "prospectively sealed confirmation contract and terminal aggregate"
            if terminal_complete
            else "prospectively sealed confirmation contract"
        ),
    }
    return candidates, overrides, {
        "authorization_sha256": hashlib.sha256(authorization_bytes).hexdigest(),
        "job_count": sum(len(jobs) for _, jobs in groups),
        "status_row_count": len(status_manifest.get("rows", [])),
        "status_retrieved_count": sum(row.get("payload_status") == "retrieved" for row in status_manifest.get("rows", [])),
        "status_unavailable_count": sum(row.get("payload_status") != "retrieved" for row in status_manifest.get("rows", [])),
        "terminal_result_present": terminal_complete,
        "terminal_result_sha256": hashlib.sha256(result_bytes).hexdigest() if result_bytes else None,
        "terminal_status": terminal_status,
        "binding_verification": binding_verification,
    }


def provider_run_records(app_path: Path | None, container_path: Path | None) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    universe: list[dict[str, Any]] = []
    candidates: list[dict[str, Any]] = []
    apps = json.loads(app_path.read_text()) if app_path and app_path.is_file() else []
    containers = json.loads(container_path.read_text()) if container_path and container_path.is_file() else []
    for index, row in enumerate(apps):
        payload = canonical_json(row).encode("utf-8")
        app_id = str(row.get("App ID") or row.get("app_id") or f"index-{index}")
        description = str(row.get("Description") or row.get("description") or "")
        state = str(row.get("State") or row.get("state") or "")
        relevant = bool(re.search(r"(?i)(pi05|learnability|rmbench|robotwin|curator)", description))
        active = state.lower() not in {"stopped", "completed", "failed", "terminated"}
        if "safety-assay" in description.lower():
            question = (
                "Whether the active pi0.5 safety-assay checkpoint/materialization preflight "
                "satisfies its own frozen qualification contract; that contract was not located "
                "in the configured learnability repositories at this provider cut."
            )
        elif "pi05-closed-loop" in description.lower():
            question = CURRENT_CONFIRMATION_QUESTION
        else:
            question = (
                "What sealed learnability experiment contract this provider app implements, "
                "and whether it reaches that contract's endpoint without mutation."
            )
        universe.append(
            {
                "universe_id": f"modal-app:{app_id}",
                "source_id": "modal-provider-apps",
                "primary_locator": f"modal-app://{app_id}",
                "bytes": len(payload),
                "candidate": relevant,
                "state": state,
                "description": description,
            }
        )
        if not relevant:
            continue
        candidates.append(
            {
                "candidate_id": f"candidate:modal-app:{app_id}",
                "store": "cloud-app",
                "source_id": "modal-provider-apps",
                "primary_locator": f"modal-app://{app_id}",
                "bytes": len(payload),
                "sha256": hashlib.sha256(payload).hexdigest(),
                "primary_bytes_status": "provider app-list record",
                "artifact_classes": (["active_run", "status"] if active else ["status"]),
                "candidate_reasons": ["provider app description matches learnability program"],
                "relevant": True,
                "status_values": ["ACTIVE" if active else state.upper()],
                "manual_disposition": "active" if active else "included",
                "manual_disposition_reason": "current provider app state at captured cut",
                "scientific_question": question,
                "provider_record": row,
                "aliases": [],
            }
        )
    for index, row in enumerate(containers):
        payload = canonical_json(row).encode("utf-8")
        container_id = str(row.get("Container ID") or row.get("container_id") or f"index-{index}")
        universe.append(
            {
                "universe_id": f"modal-container:{container_id}",
                "source_id": "modal-provider-containers",
                "primary_locator": f"modal-container://{container_id}",
                "bytes": len(payload),
                "candidate": False,
                "scope_decision": "infrastructure status; app and contract rows are experiment units",
            }
        )
    return universe, candidates, {"provider_app_count": len(apps), "provider_container_count": len(containers)}


def modal_records(
    scope_path: Path,
    listings_root: Path,
    hashes_root: Path,
    enrichment: dict[str, dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    scope = json.loads(scope_path.read_text())
    universe: list[dict[str, Any]] = []
    candidates: list[dict[str, Any]] = []
    required = [row for row in scope if row["scope_decision"] == "recursive-enumeration-required"]
    complete_volumes: list[str] = []
    missing_volumes: list[str] = []
    payload_hashed = payload_blocked = 0
    for volume_row in scope:
        payload = canonical_json(volume_row).encode("utf-8")
        universe.append(
            {
                "universe_id": f"modal-volume:{volume_row['name']}",
                "source_id": "modal-volume-list",
                "primary_locator": f"modal-volume://{volume_row['name']}",
                "bytes": len(payload),
                "candidate": bool(volume_row["source_referenced"]),
                "scope_decision": volume_row["scope_decision"],
            }
        )
    for volume_row in required:
        volume = str(volume_row["name"])
        listing_path = listings_root / f"{volume}.jsonl"
        hash_path = hashes_root / f"{volume}.jsonl"
        if not listing_path.is_file():
            missing_volumes.append(volume)
            payload = canonical_json(volume_row).encode("utf-8")
            candidates.append(
                {
                    "candidate_id": f"candidate:modal-volume-blocked:{volume}",
                    "store": "cloud-scope",
                    "source_id": "modal-volume-list",
                    "primary_locator": f"modal-volume://{volume}",
                    "bytes": len(payload),
                    "sha256": hashlib.sha256(payload).hexdigest(),
                    "primary_bytes_status": "provider volume-list record only",
                    "artifact_classes": ["custody", "status"],
                    "candidate_reasons": ["source-referenced volume lacked recursive listing at cut"],
                    "relevant": True,
                    "status_values": ["BLOCKED"],
                    "manual_disposition": "blocked",
                    "manual_disposition_reason": "recursive provider listing unavailable at cut",
                    "aliases": [],
                }
            )
            continue
        complete_volumes.append(volume)
        hash_rows = modal_hash_rows(hashes_root, volume)
        for metadata in iter_jsonl(listing_path):
            remote = str(metadata.get("path", ""))
            is_candidate = cloud_candidate(metadata)
            universe_id = f"modal-entry:{volume}:{sha256_bytes(remote.encode('utf-8'))[:24]}"
            universe.append(
                {
                    "universe_id": universe_id,
                    "source_id": f"modal:{volume}",
                    "primary_locator": f"modal://{volume}/{remote}",
                    "bytes": int(metadata.get("size", 0)),
                    "provider_mtime": metadata.get("mtime"),
                    "provider_type": metadata.get("type"),
                    "candidate": is_candidate,
                    "scope_decision": "evidence-artifact-candidate" if is_candidate else "infrastructure-or-nonartifact",
                }
            )
            if not is_candidate:
                continue
            hash_row = hash_rows.get(remote)
            digest = hash_row.get("sha256") if hash_row else None
            payload_status = hash_row.get("payload_status") if hash_row else "unavailable"
            if digest:
                payload_hashed += 1
            else:
                payload_blocked += 1
            enrich = enrichment.get(str(digest), {}) if digest else {}
            classes = artifact_classes(Path(remote), None)
            if not classes:
                classes = ["evidence_record"]
            status_values = list(enrich.get("status_values", []))
            candidate = {
                "candidate_id": f"candidate:{universe_id}",
                "universe_id": universe_id,
                "store": "cloud",
                "source_id": f"modal:{volume}",
                "primary_locator": f"modal://{volume}/{remote}",
                "bytes": int(metadata.get("size", 0)),
                "sha256": digest,
                "provider_mtime": metadata.get("mtime"),
                "primary_bytes_status": "hashed" if digest else "unavailable",
                "primary_bytes_unavailable_reason": None if digest else (
                    str(hash_row.get("error")) if hash_row else "payload hash row not completed at integration cut"
                ),
                "artifact_classes": classes,
                "candidate_reasons": ["artifact path selected from recursively enumerated source-referenced volume"],
                "relevant": True,
                "status_values": status_values + ([] if digest else ["BLOCKED"]),
                "scientific_question": enrich.get("scientific_question"),
                "local_custody_paths": enrich.get("local_custody_paths", []),
                "manual_disposition": "blocked" if not digest else None,
                "manual_disposition_reason": "primary payload unavailable at cut" if not digest else None,
                "aliases": [],
            }
            candidates.append(candidate)
    return universe, candidates, {
        "provider_volume_count": len(scope),
        "referenced_volume_count": len(required),
        "recursively_enumerated_volume_count": len(complete_volumes),
        "missing_referenced_volumes": missing_volumes,
        "modal_universe_count": len(universe),
        "modal_candidate_count": len(candidates),
        "payload_hashed_count": payload_hashed,
        "payload_blocked_count": payload_blocked,
    }


def apply_manual_dispositions(rows: list[dict[str, Any]]) -> None:
    for row in rows:
        manual = row.get("manual_disposition")
        if manual:
            if manual not in ALLOWED_DISPOSITIONS:
                raise ValueError(f"invalid manual disposition {manual!r}")
            row["disposition"] = manual
            row["disposition_reason"] = str(row.get("manual_disposition_reason") or "manual evidence-bound disposition")
        if row.get("store") in {"session", "pane-line", "file"} and row.get("disposition") == "active":
            row["disposition"] = "included"
            row["disposition_reason"] = "historical artifact reports an active state but is not a current provider observation"
        locator = str(row.get("primary_locator", ""))
        if "RECALL_GATE_BLOCKED" in locator:
            row["disposition"] = "blocked"
            row["disposition_reason"] = "explicit prior-work recall gate block receipt"
        if locator.endswith("/AWAITING_SPEND_APPROVAL.json"):
            row["disposition"] = "blocked"
            row["disposition_reason"] = "explicit no-spend/awaiting-approval protocol state"
        if "confirmation_extension_indices20_59_v1" in locator and (
            "attempt-1" in locator or "attempt-2" in locator
        ):
            row["disposition"] = "blocked"
            row["disposition_reason"] = "immutable failed infrastructure attempt; current attempt is a distinct active record"


def strip_conversational_excerpts(rows: list[dict[str, Any]]) -> None:
    """Retain hashes and locators without publishing transcript or pane prose."""
    for row in rows:
        row.pop("excerpt", None)
        row.pop("redacted_excerpt", None)


def proposal_overrides(
    proposals: list[dict[str, Any]],
    overrides: dict[str, dict[str, Any]],
) -> None:
    for row in proposals:
        candidate_id = str(row["candidate_id"])
        locator = str(row.get("primary_locator", ""))
        if candidate_id in overrides:
            row.update(overrides[candidate_id])
        if locator.endswith("/pi05_rmbench/pi05_rmbench.md"):
            row.update(
                {
                    "classification": "already answered",
                    "exact_incremental_unknown": (
                        "None for the clean pi0.5 frozen-last-layer held-out-loss assay. A distinct "
                        "closed-loop, checkpoint/data-regime, or group-level estimand must be named and "
                        "must carry a written priority override before spend."
                    ),
                    "mapping_basis": "terminal 40x sweep, residual-rank diagnosis, and Section 9 stop/prioritization rule",
                }
            )
        if "robotwin_query_conditioned_selector_v1" in locator:
            row.update(
                {
                    "classification": "partially answered",
                    "exact_incremental_unknown": (
                        "Whether a prospectively sealed query-conditioned predictor can qualify and validate "
                        "with substantially more than six independent source groups; the 21-row retrospective "
                        "analysis already answered that this instance must abstain."
                    ),
                    "mapping_basis": "RETROSPECTIVE_RESULT: 21/21 abstentions and source-group permutation p=0.223611",
                }
            )
        if locator.endswith("/AWAITING_SPEND_APPROVAL.json"):
            row.update(
                {
                    "classification": "invalidated",
                    "exact_incremental_unknown": (
                        "Whether a newly sealed, independently powered source-group design could test "
                        "query-conditioned transfer; the awaiting-spend n=21 identity is not authorized."
                    ),
                    "mapping_basis": "explicit blocked spend state and inadequate independent-unit count",
                }
            )


def chronology_primary_candidates(chronology: list[dict[str, Any]]) -> list[dict[str, Any]]:
    candidates: list[dict[str, Any]] = []
    for row in chronology:
        prior = row.get("prior_available_artifact", {})
        audit_copy = prior.get("local_audit_copy") or prior.get("audit_copy")
        if (
            prior.get("local_audit_copy")
            and prior.get("audit_copy")
            and prior["local_audit_copy"] != prior["audit_copy"]
        ):
            raise ValueError(
                f"chronology audit-copy aliases disagree: {row['chronology_id']}"
            )
        if not audit_copy:
            continue
        path = Path(str(audit_copy))
        expected = str(prior.get("sha256", ""))
        if not path.is_file() or sha256_file(path) != expected:
            raise ValueError(f"chronology audit copy missing or mismatched: {path}")
        candidates.append(
            {
                "candidate_id": f"candidate:chronology-primary:{row['chronology_id']}",
                "store": "git-object",
                "source_id": "chronology-primary-bytes",
                "primary_locator": prior["locator"],
                "audit_copy": str(path),
                "bytes": path.stat().st_size,
                "sha256": expected,
                "primary_bytes_status": "historical Git object materialized read-only and hash-verified",
                "artifact_classes": ["calculation", "verdict", "stop_rule"],
                "candidate_reasons": ["decision-time chronology preventer"],
                "relevant": True,
                "status_values": [],
                "aliases": [],
            }
        )
    return candidates


def validate_chronology(
    chronology: list[dict[str, Any]], candidates: list[dict[str, Any]]
) -> dict[str, Any]:
    errors: list[str] = []
    candidate_digests = {row.get("sha256") for row in candidates if row.get("sha256")}

    def verify_commit(
        chronology_id: str,
        label: str,
        repo_value: Any,
        commit_value: Any,
        expected_time: Any,
    ) -> Path | None:
        repo = Path(str(repo_value)) if repo_value else None
        commit = str(commit_value or "")
        if repo is None or not repo.is_dir() or not re.fullmatch(r"[0-9a-f]{40}", commit):
            errors.append(f"{chronology_id} invalid {label} repository/commit")
            return None
        result = subprocess.run(
            ["git", "-C", str(repo), "show", "-s", "--format=%aI", commit],
            text=True,
            capture_output=True,
        )
        if result.returncode != 0:
            errors.append(f"{chronology_id} unresolved {label} commit {commit}")
            return None
        actual_time = result.stdout.strip()
        if expected_time and actual_time != str(expected_time):
            errors.append(
                f"{chronology_id} {label} time mismatch: recorded {expected_time}, Git {actual_time}"
            )
        return repo

    def verify_blob(
        chronology_id: str,
        label: str,
        repo: Path,
        commit: str,
        locator: str,
        expected_digest: str,
    ) -> None:
        try:
            relative = Path(locator).resolve().relative_to(repo.resolve()).as_posix()
        except ValueError:
            errors.append(f"{chronology_id} {label} locator is outside repository: {locator}")
            return
        result = subprocess.run(
            ["git", "-C", str(repo), "show", f"{commit}:{relative}"],
            capture_output=True,
        )
        if result.returncode != 0:
            errors.append(f"{chronology_id} missing {label} blob {commit}:{relative}")
        elif sha256_bytes(result.stdout) != expected_digest:
            errors.append(f"{chronology_id} {label} historical blob hash mismatch")

    for row in chronology:
        chronology_id = row.get("chronology_id", "<missing>")
        for field in ("chronology_id", "failure_class", "prior_available_artifact", "exact_incremental_unknown", "counterfactual_gate", "assessment"):
            if field not in row or row[field] in (None, "", [], {}):
                errors.append(f"{chronology_id} missing {field}")
        prior = row.get("prior_available_artifact", {})
        if not prior.get("available_at") and not prior.get("available_interval"):
            errors.append(f"{chronology_id} missing preventer availability time")
        preventer_receipts = list(prior.get("primary_receipts", []))
        preventers = []
        if prior.get("locator") or prior.get("sha256"):
            preventers.append({"locator": prior.get("locator"), "sha256": prior.get("sha256")})
        preventers.extend(preventer_receipts)
        if not any(item.get("locator") for item in preventers):
            errors.append(f"{chronology_id} missing preventer locator")
        for preventer in preventers:
            locator = preventer.get("locator")
            digest = preventer.get("sha256")
            if not digest:
                errors.append(f"{chronology_id} preventer missing SHA-256: {locator or '<missing locator>'}")
                continue
            if locator and str(locator).startswith("/"):
                path = Path(str(locator))
                if not path.is_file():
                    errors.append(f"{chronology_id} missing local preventer artifact {path}")
                elif sha256_file(path) != digest:
                    errors.append(f"{chronology_id} preventer artifact hash mismatch {path}")
            if digest not in candidate_digests:
                errors.append(
                    f"{chronology_id} preventer digest absent from candidate registry: {digest}"
                )

        later = row.get("later_work", {})
        if not isinstance(later, dict) or not later.get("identity"):
            errors.append(f"{chronology_id} missing later_work identity")
        if not isinstance(later, dict) or not later.get("proceeded_at"):
            errors.append(f"{chronology_id} missing proceeded_at")
        if not isinstance(later, dict) or not later.get("date_basis"):
            errors.append(f"{chronology_id} missing later-work date_basis")
        cost = later.get("cost_attribution", {}) if isinstance(later, dict) else {}
        if not isinstance(cost, dict) or not cost.get("status") or not cost.get("statement"):
            errors.append(f"{chronology_id} missing cost_attribution status/statement")

        availability_commit = prior.get("availability_commit")
        if availability_commit:
            repo = verify_commit(
                chronology_id,
                "availability",
                prior.get("availability_commit_repo"),
                availability_commit,
                prior.get("available_at"),
            )
            locator = str(prior.get("locator", ""))
            digest = str(prior.get("sha256", ""))
            if repo and locator.startswith("/") and digest:
                verify_blob(
                    chronology_id,
                    "availability",
                    repo,
                    str(availability_commit),
                    locator,
                    digest,
                )
            elif repo and locator.startswith("git://") and digest:
                match = re.fullmatch(r"git://(.+)@([0-9a-f]{40}):(.+)", locator)
                if not match:
                    errors.append(f"{chronology_id} malformed Git preventer locator")
                else:
                    locator_repo, locator_commit, relative = match.groups()
                    if Path(locator_repo).resolve() != repo.resolve() or locator_commit != str(availability_commit):
                        errors.append(f"{chronology_id} Git locator disagrees with structured availability commit")
                    result = subprocess.run(
                        ["git", "-C", str(repo), "show", f"{availability_commit}:{relative}"],
                        capture_output=True,
                    )
                    if result.returncode != 0:
                        errors.append(
                            f"{chronology_id} missing availability blob {availability_commit}:{relative}"
                        )
                    elif sha256_bytes(result.stdout) != digest:
                        errors.append(f"{chronology_id} availability historical blob hash mismatch")

        first_commit = prior.get("first_commit")
        if first_commit:
            repo = verify_commit(
                chronology_id,
                "first",
                prior.get("first_commit_repo"),
                first_commit,
                prior.get("first_commit_at"),
            )
            if repo:
                for receipt in preventer_receipts:
                    locator = str(receipt.get("locator", ""))
                    digest = str(receipt.get("sha256", ""))
                    if locator.startswith("/") and digest:
                        verify_blob(
                            chronology_id,
                            "first-commit",
                            repo,
                            str(first_commit),
                            locator,
                            digest,
                        )

        proceeded_commit = later.get("proceeded_commit") if isinstance(later, dict) else None
        if proceeded_commit:
            verify_commit(
                chronology_id,
                "proceeded",
                later.get("proceeded_commit_repo"),
                proceeded_commit,
                later.get("proceeded_at"),
            )
    return {"row_count": len(chronology), "errors": errors, "passed": not errors}


def parse_pane(value: str) -> tuple[str, Path]:
    name, separator, path = value.partition("=")
    if not separator:
        raise argparse.ArgumentTypeError("pane must be NAME=PATH")
    return name, Path(path)


def verify_source_heads(coverage_parts: list[dict[str, Any]]) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    for coverage in coverage_parts:
        for root in coverage.get("file", {}).get("roots", []):
            scanned = root.get("head")
            current = None
            if scanned:
                result = subprocess.run(
                    ["git", "-C", str(root["path"]), "rev-parse", "HEAD"],
                    check=False,
                    capture_output=True,
                    text=True,
                )
                current = result.stdout.strip() if result.returncode == 0 else None
            rows.append(
                {
                    "source_id": root.get("source_id"),
                    "path": root.get("path"),
                    "scanned_head": scanned,
                    "current_head": current,
                    "matches": scanned == current if scanned else True,
                }
            )
    return {"passed": all(row["matches"] for row in rows), "rows": rows}


def runtime_configuration_receipt() -> dict[str, Any]:
    requested = {
        "model.context_length": 1_000_000,
        "agent.max_turns": 500,
        "delegation.max_iterations": 500,
    }
    effective: dict[str, Any] = {}
    for key in requested:
        result = subprocess.run(
            ["hermes", "config", "get", key],
            check=False,
            capture_output=True,
            text=True,
        )
        value = result.stdout.strip()
        try:
            effective[key] = json.loads(value)
        except json.JSONDecodeError:
            effective[key] = value
    return {
        "requested": requested,
        "persistent_effective": effective,
        "passed": effective == requested,
        "current_parent_hot_adoption": "not independently observable; parent session predates config write",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--parts-root", type=Path, required=True)
    parser.add_argument("--session-root", type=Path, required=True)
    parser.add_argument("--modal-scope", type=Path, required=True)
    parser.add_argument("--modal-listings", type=Path, required=True)
    parser.add_argument("--modal-hashes", type=Path, required=True)
    parser.add_argument("--chronology", type=Path, required=True)
    parser.add_argument("--advisor-ledger", type=Path, required=True)
    parser.add_argument("--authorization", type=Path, required=True)
    parser.add_argument("--confirmation-status", type=Path, required=True)
    parser.add_argument("--confirmation-result", type=Path)
    parser.add_argument("--confirmation-parent-result", type=Path)
    parser.add_argument("--pane", action="append", type=parse_pane, default=[])
    parser.add_argument("--provider-apps", type=Path)
    parser.add_argument("--provider-containers", type=Path)
    parser.add_argument("--custody", action="append", type=Path, default=[])
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    file_parts, file_universe_parts, file_coverages, file_scope = load_file_parts(args.config, args.parts_root)
    session_candidates_path = args.session_root / "candidates.sessions.jsonl"
    session_universe_path = args.session_root / "session-message-universe.jsonl"
    session_coverage_path = args.session_root / "coverage.sessions.json"
    session_candidates = load_jsonl(session_candidates_path) if session_candidates_path.is_file() else []
    session_coverage = json.loads(session_coverage_path.read_text()) if session_coverage_path.is_file() else {}

    enrichment = local_enrichment(args.custody)
    pane_universe, pane_candidates = pane_records(args.pane)
    modal_universe, modal_candidates, modal_coverage = modal_records(
        args.modal_scope, args.modal_listings, args.modal_hashes, enrichment
    )
    provider_universe, provider_candidates, provider_coverage = provider_run_records(
        args.provider_apps, args.provider_containers
    )
    advisor_candidates, advisor_overrides = advisor_records(args.advisor_ledger)
    confirmation_candidates, confirmation_overrides, confirmation_coverage = confirmation_records(
        args.authorization,
        args.confirmation_status,
        args.confirmation_result,
        args.confirmation_parent_result,
    )
    chronology_document = json.loads(args.chronology.read_text())
    chronology = list(chronology_document["rows"])
    chronology_candidates = chronology_primary_candidates(chronology)

    parts = file_parts + [
        session_candidates,
        pane_candidates,
        modal_candidates,
        provider_candidates,
        advisor_candidates,
        confirmation_candidates,
        chronology_candidates,
    ]
    candidates = merge_candidate_parts(parts)
    apply_manual_dispositions(candidates)
    candidates.sort(key=lambda row: (str(row.get("store")), str(row.get("primary_locator")), str(row["candidate_id"])))

    proposals = derive_proposal_map(candidates)
    all_overrides = {**advisor_overrides, **confirmation_overrides}
    proposal_overrides(proposals, all_overrides)
    strip_conversational_excerpts(candidates)

    task_start_active_jobs = [
        row
        for row in candidates
        if row.get("was_active_at_task_start")
        and row.get("confirmation_stage") in {"training", "seed_evaluation", "episode_extension"}
    ]
    active_transition = {
        "meaning_of_gate_suffix": (
            "ACTIVE_WORK_REGISTERED means task-start-active work is retained through its terminal transition; "
            "it does not assert that work remains active at the final provider cut"
        ),
        "task_start_active_confirmation_job_count": len(task_start_active_jobs),
        "terminalized_task_start_confirmation_job_count": sum(
            row.get("disposition") != "active" for row in task_start_active_jobs
        ),
        "current_active_candidate_count": sum(
            row.get("disposition") == "active" for row in candidates
        ),
        "current_active_proposal_count": sum(
            row.get("classification") == "active" for row in proposals
        ),
    }

    chronology_check = validate_chronology(chronology, candidates)
    verification = verify_bundle(candidates, proposals, chronology, {})
    source_head_check = verify_source_heads(file_coverages)
    runtime_config = runtime_configuration_receipt()

    output = args.output
    output.mkdir(parents=True, exist_ok=True)
    file_universe_count = copy_jsonl_parts(output / "file-universe.jsonl", file_universe_parts)
    if session_universe_path.is_file():
        shutil.copyfile(session_universe_path, output / "session-universe.jsonl")
    pane_universe_count = write_jsonl(output / "pane-universe.jsonl", pane_universe)
    modal_universe_count = write_jsonl(output / "modal-universe.jsonl", modal_universe + provider_universe)
    candidate_count = write_jsonl(output / "candidate-registry.jsonl", candidates)
    proposal_count = write_jsonl(output / "proposed-active-map.jsonl", proposals)

    gate_checks = {
        "all_configured_file_parts_complete": not file_scope["missing_part_ids"],
        "file_candidate_classification_complete": all(
            coverage.get("verification", {}).get("unclassified_count") == 0
            for coverage in file_coverages
        ),
        "configured_source_heads_unchanged": source_head_check["passed"],
        "requested_runtime_configuration_persisted": runtime_config["passed"],
        "session_cut_is_exact": session_coverage.get("sessions", {}).get("cutoff_message_id") == 227448,
        "session_candidate_classification_complete": session_coverage.get("verification", {}).get("unclassified_count") == 0,
        "authorized_panes_captured": {name.split("-", 1)[0] for name, _ in args.pane} == {"cl", "learn"},
        "all_referenced_modal_volumes_enumerated": (
            modal_coverage["recursively_enumerated_volume_count"] == modal_coverage["referenced_volume_count"]
        ),
        "all_modal_candidate_payloads_hashed": modal_coverage["payload_blocked_count"] == 0,
        "confirmation_jobs_enumerated": confirmation_coverage["job_count"] == 38,
        "confirmation_status_rows_enumerated": confirmation_coverage["status_row_count"] == 38,
        "confirmation_bindings_verified": confirmation_coverage["binding_verification"]["passed"],
        "task_start_active_work_registered": (
            active_transition["task_start_active_confirmation_job_count"]
            == confirmation_coverage["job_count"]
        ),
        "candidate_dispositions_complete": verification["unclassified_count"] == 0,
        "proposal_map_complete": proposal_count == verification["proposal_count"],
        "duplication_chronology_verified": chronology_check["passed"] and chronology_check["row_count"] >= 6,
    }
    gate_passed = all(gate_checks.values())
    if not gate_passed:
        gate_status = "RECALL_GATE_BLOCKED"
    elif active_transition["task_start_active_confirmation_job_count"]:
        gate_status = "RECALL_GATE_PASS_ACTIVE_WORK_REGISTERED"
    else:
        gate_status = "RECALL_GATE_PASS"
    chronology_document["status"] = gate_status
    chronology_document["verification"] = chronology_check
    write_json(output / "duplication-chronology.json", chronology_document)

    file_untracked = 0
    file_ignored_or_unlisted = 0
    for part in file_universe_parts:
        for row in iter_jsonl(part):
            file_untracked += row.get("git_state") == "untracked"
            file_ignored_or_unlisted += row.get("git_state") == "ignored-or-unlisted"

    coverage = {
        "schema_version": "learnability_prior_work_registry_coverage_v1",
        "generated_at_utc": now_utc(),
        "gate_status": gate_status,
        "gate_checks": gate_checks,
        "scope": {
            "configured_repository_count": len(file_scope["configured_source_ids"]),
            "configured_source_ids": file_scope["configured_source_ids"],
            "curated_vault_included": True,
            "file_parts": file_scope,
            "source_head_check": source_head_check,
            "runtime_configuration": runtime_config,
            "session": session_coverage.get("sessions", {}),
            "authorized_panes": [name for name, _ in args.pane],
            "modal": modal_coverage,
            "provider_runs": provider_coverage,
            "confirmation": confirmation_coverage,
            "active_transition": active_transition,
        },
        "counts": {
            "file_universe": file_universe_count,
            "file_untracked": file_untracked,
            "file_ignored_or_unlisted": file_ignored_or_unlisted,
            "session_universe": session_coverage.get("sessions", {}).get("message_universe_count_at_cut", 0),
            "pane_universe": pane_universe_count,
            "modal_and_provider_universe": modal_universe_count,
            "candidate_registry": candidate_count,
            "proposed_active_map": proposal_count,
            "duplication_chronology": len(chronology),
        },
        "verification": verification,
        "chronology_verification": chronology_check,
        "limitations": [
            "Repository, session, pane, provider, and active-status cuts are recorded separately; task-start-active work is preserved through its terminal transition, but these stores are not a simultaneous atomic snapshot.",
            "Tmux coverage is bounded to retained scrollback for the two explicitly authorized named panes; scrollback erased before capture is unreachable.",
            "Current task-generated registry files are outputs after the frozen prior-work scan and are not recursively treated as prior work.",
            "Provider volume metadata includes all 421 names; recursive artifact enumeration is required only for the 42 volumes literally referenced by the five learnability repositories.",
            "A cloud candidate without readable payload bytes is retained as blocked and prevents recall-gate passage.",
            "Exact-byte aliases are dispositions, not independent studies; shared ancestry or substrate is never counted as replication by this registry.",
        ],
    }
    write_json(output / "coverage-receipt.json", coverage)
    write_json(
        output / "scope.json",
        {
            "schema_version": "learnability_prior_work_registry_scope_v1",
            "session_cutoff_message_id": 227448,
            "allowed_dispositions": sorted(ALLOWED_DISPOSITIONS),
            "proposal_classifications": ["already answered", "partially answered", "unanswered", "invalidated", "active"],
            "candidate_rule": {
                "repositories": "all regular files under all configured roots and curated vault; candidates selected by artifact path/content rules; untracked files included",
                "sessions": session_coverage.get("sessions", {}).get("selection_rule"),
                "panes": "all retained lines considered; candidate lines require learnability and artifact-role fingerprints; full captures retained",
                "modal": "all provider volume names considered; all entries recursively listed for every source-referenced volume; evidence path classes payload-hashed",
            },
            "status_precedence": ["active", "invalid", "blocked", "superseded", "duplicate", "included", "excluded"],
            "integration_inputs": {
                "config": str(args.config),
                "parts_root": str(args.parts_root),
                "session_root": str(args.session_root),
                "modal_scope": str(args.modal_scope),
                "modal_listings": str(args.modal_listings),
                "modal_hashes": str(args.modal_hashes),
                "chronology": str(args.chronology),
                "authorization": str(args.authorization),
                "confirmation_status": str(args.confirmation_status),
                "panes": {name: str(path) for name, path in args.pane},
            },
        },
    )
    print(json.dumps({
        "gate_status": gate_status,
        "candidate_count": candidate_count,
        "proposal_count": proposal_count,
        "chronology_count": len(chronology),
        "output": str(output),
        "failed_checks": sorted(name for name, passed in gate_checks.items() if not passed),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
