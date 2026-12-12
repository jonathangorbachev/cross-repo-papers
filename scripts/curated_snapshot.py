#!/usr/bin/env python3
"""Create a content-addressed receipt for the human-curated Markdown layer."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
from typing import Any

SKIP_TOP_LEVEL = {".cache", ".git", ".obsidian", "generated"}


def _is_skipped_path(relative: Path) -> bool:
    if relative.parts and relative.parts[0] in SKIP_TOP_LEVEL:
        return True
    return any(part.startswith(".") for part in relative.parts[:-1])


def _is_generated_markdown_text(relative: Path, text: str) -> bool:
    if relative.parts[:2] == ("sources", "repositories"):
        return True
    if not text.startswith("---\n"):
        return False
    frontmatter = text.split("---", 2)[1]
    return any(line.strip().lower() == "generated: true" for line in frontmatter.splitlines())


def _is_generated_markdown(path: Path, vault: Path) -> bool:
    return _is_generated_markdown_text(
        path.relative_to(vault), path.read_text(encoding="utf-8")
    )


def _curated_paths_at_head(vault: Path) -> set[str] | None:
    try:
        completed = subprocess.run(
            ["git", "-C", str(vault), "ls-tree", "-r", "-z", "HEAD"],
            check=False,
            capture_output=True,
            timeout=10,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if completed.returncode != 0:
        return None
    curated: set[str] = set()
    for entry in completed.stdout.split(b"\0"):
        if not entry:
            continue
        metadata, raw_path = entry.split(b"\t", 1)
        relative_text = raw_path.decode("utf-8")
        relative = Path(relative_text)
        if relative.suffix.lower() != ".md":
            continue
        if _is_skipped_path(relative):
            continue
        object_id = metadata.split()[2].decode("ascii")
        try:
            blob = subprocess.run(
                ["git", "-C", str(vault), "cat-file", "-p", object_id],
                check=False,
                capture_output=True,
                timeout=10,
            )
        except (OSError, subprocess.TimeoutExpired):
            return None
        if blob.returncode != 0:
            return None
        try:
            text = blob.stdout.decode("utf-8")
        except UnicodeDecodeError:
            return None
        if not _is_generated_markdown_text(relative, text):
            curated.add(relative.as_posix())
    return curated


def _git_commit_for_paths(vault: Path, relative_paths: list[str]) -> str | None:
    if not relative_paths:
        return None
    committed_paths = _curated_paths_at_head(vault)
    if committed_paths is None or committed_paths != set(relative_paths):
        return None
    try:
        clean = subprocess.run(
            ["git", "-C", str(vault), "diff", "--quiet", "HEAD", "--", *relative_paths],
            check=False,
            timeout=10,
        )
        if clean.returncode != 0:
            return None
        completed = subprocess.run(
            ["git", "-C", str(vault), "log", "-1", "--format=%H", "--", *relative_paths],
            check=False,
            capture_output=True,
            text=True,
            timeout=10,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    return completed.stdout.strip() if completed.returncode == 0 else None


def build_curated_snapshot(vault: Path) -> dict[str, Any]:
    vault = vault.expanduser().resolve()
    source_summary_path = vault / "generated" / "source-summary.json"
    source_summary = json.loads(source_summary_path.read_text(encoding="utf-8"))
    files: list[dict[str, Any]] = []
    for path in sorted(vault.rglob("*.md")):
        relative = path.relative_to(vault)
        if _is_skipped_path(relative):
            continue
        if path.is_symlink() or not path.is_file():
            continue
        if _is_generated_markdown(path, vault):
            continue
        data = path.read_bytes()
        files.append(
            {
                "path": relative.as_posix(),
                "byte_count": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
            }
        )
    git_commit = _git_commit_for_paths(vault, [item["path"] for item in files])
    payload = {
        "schema_version": 1,
        "corpus_snapshot_id": source_summary["corpus_snapshot_id"],
        "source_revisions": source_summary["source_revisions"],
        "git_commit": git_commit,
        "files": files,
    }
    digest = hashlib.sha256(
        json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    return {
        **payload,
        "curated_snapshot_id": f"curated-{digest[:24]}",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "file_count": len(files),
        "status": "git-bound" if git_commit else "content-addressed-uncommitted",
    }


def _write_receipt(path: Path, snapshot: dict[str, Any]) -> None:
    lines = [
        "---",
        "type: curated-snapshot-receipt",
        f"curated_snapshot_id: {snapshot['curated_snapshot_id']}",
        f"corpus_snapshot_id: {snapshot['corpus_snapshot_id']}",
        f"status: {snapshot['status']}",
        "generated: true",
        "---",
        "",
        "# Curated Snapshot Receipt",
        "",
        f"Curated snapshot: `{snapshot['curated_snapshot_id']}`",
        "",
        f"Corpus snapshot: [[Corpus Snapshot Receipt|`{snapshot['corpus_snapshot_id']}`]]",
        "",
        f"Git content commit: `{snapshot['git_commit'] or 'none'}`",
        "",
        f"Curated Markdown files hashed: {snapshot['file_count']}",
        "",
        "> This is a content-addressed manifest. It becomes an immutable reviewed corpus cut only after the files and this generated manifest are committed to Git.",
        "",
        "Full file hashes: `generated/curated-snapshot.json`.",
        "",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def write_curated_snapshot(vault: Path) -> Path:
    vault = vault.expanduser().resolve()
    snapshot = build_curated_snapshot(vault)
    output = vault / "generated" / "curated-snapshot.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix(output.suffix + ".tmp")
    temporary.write_text(json.dumps(snapshot, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    temporary.replace(output)
    _write_receipt(vault / "maps" / "Curated Snapshot Receipt.md", snapshot)
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=Path.cwd())
    args = parser.parse_args()
    output = write_curated_snapshot(args.vault)
    snapshot = json.loads(output.read_text(encoding="utf-8"))
    print(
        json.dumps(
            {
                "curated_snapshot_id": snapshot["curated_snapshot_id"],
                "corpus_snapshot_id": snapshot["corpus_snapshot_id"],
                "file_count": snapshot["file_count"],
                "status": snapshot["status"],
                "output": str(output),
            },
            indent=2,
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
