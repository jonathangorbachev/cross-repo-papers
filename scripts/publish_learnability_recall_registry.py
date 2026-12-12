#!/usr/bin/env python3
"""Publish a compact, verified learnability recall-registry bundle."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

LARGE_JSONL = (
    "file-universe.jsonl",
    "session-universe.jsonl",
    "pane-universe.jsonl",
    "modal-universe.jsonl",
    "candidate-registry.jsonl",
)
SMALL_FILES = (
    "coverage-receipt.json",
    "scope.json",
    "duplication-chronology.json",
    "proposed-active-map.jsonl",
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def line_count(path: Path) -> int:
    count = 0
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            count += block.count(b"\n")
    return count


def compress_verified(source: Path, destination: Path) -> dict[str, Any]:
    destination.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["zstd", "-19", "--threads=0", "--no-progress", "--force", str(source), "-o", str(destination)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    raw_digest = sha256_file(source)
    probe = subprocess.Popen(
        ["zstd", "--decompress", "--stdout", str(destination)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    recovered = hashlib.sha256()
    recovered_bytes = 0
    assert probe.stdout is not None
    for chunk in iter(lambda: probe.stdout.read(1024 * 1024), b""):
        recovered.update(chunk)
        recovered_bytes += len(chunk)
    stderr = probe.stderr.read().decode("utf-8", errors="replace") if probe.stderr else ""
    return_code = probe.wait()
    if return_code != 0:
        raise RuntimeError(f"zstd verification failed for {destination}: {stderr}")
    if recovered.hexdigest() != raw_digest or recovered_bytes != source.stat().st_size:
        raise RuntimeError(f"decompressed bytes do not match {source}")
    return {
        "raw_name": source.name,
        "raw_bytes": source.stat().st_size,
        "raw_lines": line_count(source),
        "raw_sha256": raw_digest,
        "published_name": destination.name,
        "published_bytes": destination.stat().st_size,
        "published_sha256": sha256_file(destination),
        "roundtrip_verified": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()

    missing = [name for name in (*LARGE_JSONL, *SMALL_FILES) if not (args.source / name).is_file()]
    if missing:
        raise SystemExit(f"missing registry files: {missing}")

    args.destination.mkdir(parents=True, exist_ok=True)
    entries: list[dict[str, Any]] = []
    for name in LARGE_JSONL:
        source = args.source / name
        destination = args.destination / f"{name}.zst"
        entries.append(compress_verified(source, destination))

    for name in SMALL_FILES:
        source = args.source / name
        destination = args.destination / name
        shutil.copyfile(source, destination)
        if sha256_file(source) != sha256_file(destination):
            raise RuntimeError(f"copy verification failed for {name}")
        entries.append(
            {
                "raw_name": name,
                "raw_bytes": source.stat().st_size,
                "raw_lines": line_count(source),
                "raw_sha256": sha256_file(source),
                "published_name": name,
                "published_bytes": destination.stat().st_size,
                "published_sha256": sha256_file(destination),
                "roundtrip_verified": True,
            }
        )

    coverage = json.loads((args.source / "coverage-receipt.json").read_text())
    manifest = {
        "schema_version": "learnability_prior_work_registry_publication_v1",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_directory": str(args.source),
        "destination_directory": str(args.destination),
        "gate_status": coverage["gate_status"],
        "entries": entries,
    }
    manifest_path = args.destination / "publication-manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "destination": str(args.destination),
                "entry_count": len(entries),
                "gate_status": coverage["gate_status"],
                "manifest_sha256": sha256_file(manifest_path),
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
