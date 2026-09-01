#!/usr/bin/env python3
"""Build and query a provenance-preserving cross-repository research corpus.

The scanner never modifies source repositories. It manifests all selected text,
indexes only human-readable knowledge and claim-bearing evidence candidates, and
collapses byte-identical documents to one retrieval representative without
losing aliases.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sqlite3
import stat
import subprocess
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

KNOWLEDGE_EXTENSIONS = {".md", ".tex", ".bib", ".rst", ".txt", ".html"}
STRUCTURED_EXTENSIONS = {".json", ".jsonl", ".yaml", ".yml", ".csv", ".tsv"}
IMPLEMENTATION_EXTENSIONS = {".py", ".sh", ".bash", ".toml"}
SELECTED_EXTENSIONS = KNOWLEDGE_EXTENSIONS | STRUCTURED_EXTENSIONS | IMPLEMENTATION_EXTENSIONS
VENDOR_PARTS = {
    "vendor",
    "third_party",
    "third-party",
    "upstream",
    "authority",
    "node_modules",
    "site-packages",
}
ARTIFACT_PARTS = {"artifacts", "artifact", "outputs", "output", "results", "result", "runs", "run"}
ARCHIVAL_PARTS = {"previous", "archive", "archived", "artifacts", "outputs", "tmp"}
LITERATURE_RE = re.compile(r"(?:^|[/_. -])(lit|literature|bibliography|citations?|references?)(?:$|[/_. -])", re.I)
THEORY_RE = re.compile(r"(?:^|[/_. -])(theory|theorem|proof|derivation|axiom|formalization)(?:$|[/_. -])", re.I)
PROTOCOL_RE = re.compile(r"(?:^|[/_. -])(plan|protocol|prereg(?:istration)?|spec(?:ification)?|contract)(?:$|[/_. -])", re.I)
EVIDENCE_RE = re.compile(
    r"(?:^|[/_. -])(result|results|status|metric|metrics|receipt|report|audit|verification|verdict|evidence|finding|findings|summary)(?:$|[/_. -])",
    re.I,
)
SYNTHETIC_RE = re.compile(r"(?:^|[/_. -])(synthetic|fake|mock|dummy|fixture|example)(?:$|[/_. -])", re.I)
SMOKE_RE = re.compile(r"(?:^|[/_. -])(smoke|selftest)(?:$|[/_. -])", re.I)
SOURCE_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
CORPUS_SCHEMA_VERSION = 2


def _json_dumps(value: Any) -> str:
    return json.dumps(value, sort_keys=True, ensure_ascii=False)


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_config(config: dict[str, Any]) -> None:
    """Reject ambiguous or filesystem-unsafe source identities."""
    if config.get("version") != 1:
        raise ValueError("config version must be 1")
    sources = config.get("sources")
    if not isinstance(sources, list) or not sources:
        raise ValueError("config sources must be a non-empty list")
    seen: set[str] = set()
    for index, source in enumerate(sources):
        if not isinstance(source, dict) or "id" not in source or "path" not in source:
            raise ValueError(f"source {index} must define id and path")
        source_id = str(source["id"])
        if not SOURCE_ID_RE.fullmatch(source_id) or source_id in {".", ".."}:
            raise ValueError(f"unsafe source id: {source_id!r}")
        if source_id in seen:
            raise ValueError(f"duplicate source id: {source_id}")
        seen.add(source_id)


def connect_sqlite_readonly(database_path: Path) -> sqlite3.Connection:
    """Open an existing SQLite database without creating or mutating it."""
    database_path = database_path.expanduser().resolve()
    if not database_path.is_file():
        raise FileNotFoundError(f"missing SQLite database: {database_path}")
    return sqlite3.connect(f"{database_path.as_uri()}?mode=ro", uri=True)


def git_metadata(root: Path) -> dict[str, Any]:
    """Return bounded, read-only Git provenance for a source root."""

    root = root.expanduser().resolve()

    def run(*arguments: str) -> tuple[int, str]:
        try:
            completed = subprocess.run(
                ["git", "-C", str(root), *arguments],
                check=False,
                capture_output=True,
                text=True,
                timeout=15,
            )
            return completed.returncode, completed.stdout.strip()
        except (OSError, subprocess.TimeoutExpired):
            return 1, ""

    root_code, git_root = run("rev-parse", "--show-toplevel")
    if root_code != 0:
        return {
            "is_git": False,
            "git_root": None,
            "branch": None,
            "head": None,
            "tracked_dirty": None,
        }

    _, head = run("rev-parse", "HEAD")
    _, branch = run("branch", "--show-current")
    status_code, status = run("status", "--porcelain", "--untracked-files=no")
    return {
        "is_git": True,
        "git_root": git_root or str(root),
        "branch": branch or "DETACHED",
        "head": head or None,
        "tracked_dirty": bool(status) if status_code == 0 else None,
    }


def classify_path(relative_path: Path) -> dict[str, Any]:
    """Classify a source path without upgrading a candidate into a scientific fact."""
    suffix = relative_path.suffix.lower()
    lower_parts = {part.lower() for part in relative_path.parts}
    normalized = relative_path.as_posix().lower()
    vendor = bool(lower_parts & VENDOR_PARTS)
    artifact = bool(lower_parts & ARTIFACT_PARTS)
    signals: list[str] = []

    if LITERATURE_RE.search(normalized) or suffix == ".bib":
        signals.append("literature-candidate")
    if "paper" in lower_parts or "papers" in lower_parts:
        signals.append("paper-candidate")
    if THEORY_RE.search(normalized) or suffix == ".tex":
        signals.append("theory-candidate")
    if PROTOCOL_RE.search(normalized):
        signals.append("protocol-or-plan")
    if EVIDENCE_RE.search(normalized):
        signals.append("empirical-evidence-candidate")
    if SYNTHETIC_RE.search(normalized):
        signals.append("synthetic-or-fixture")
    if SMOKE_RE.search(normalized):
        signals.append("smoke-only")

    if suffix in KNOWLEDGE_EXTENSIONS:
        tier = "knowledge"
    elif suffix in STRUCTURED_EXTENSIONS and "empirical-evidence-candidate" in signals:
        tier = "evidence"
    elif suffix in STRUCTURED_EXTENSIONS:
        tier = "structured-data"
    elif suffix in IMPLEMENTATION_EXTENSIONS:
        tier = "implementation"
    else:
        tier = "other"

    content_indexable = tier == "knowledge" or tier == "evidence"
    if vendor:
        content_indexable = False

    return {
        "tier": tier,
        "signals": sorted(set(signals)),
        "vendor": vendor,
        "artifact": artifact,
        "content_indexable": content_indexable,
    }


def _extract_title(path: Path, body: str | None) -> str:
    if body:
        for line in body.splitlines()[:80]:
            stripped = line.strip()
            if stripped.startswith("#"):
                title = stripped.lstrip("#").strip()
                if title:
                    return title[:300]
        match = re.search(r"\\title\s*\{([^{}]{1,300})\}", body)
        if match:
            return re.sub(r"\s+", " ", match.group(1)).strip()
    return path.stem.replace("_", " ").replace("-", " ")[:300]


def _safe_text(path: Path, max_bytes: int) -> tuple[str | None, str | None, str | None]:
    """Return body, SHA-256, and an optional warning for a regular local file."""
    try:
        info = path.lstat()
        if path.is_symlink() or not stat.S_ISREG(info.st_mode):
            return None, None, "not a regular non-symlink file"
        if info.st_size > 0 and getattr(info, "st_blocks", 1) == 0:
            return None, None, "offline or sparse placeholder (zero allocated blocks)"
        if info.st_size > max_bytes:
            return None, None, f"content exceeds {max_bytes} bytes"
        data = path.read_bytes()
        if len(data) != info.st_size:
            return None, None, "file changed while being read"
        return data.decode("utf-8", errors="replace"), hashlib.sha256(data).hexdigest(), None
    except (OSError, TimeoutError) as exc:
        return None, None, f"read failed: {exc}"


def _content_status(read_warning: str | None) -> str:
    if read_warning is None:
        return "indexed"
    if read_warning.startswith("content exceeds"):
        return "excluded-size-limit"
    if read_warning.startswith("offline or sparse"):
        return "offline-or-sparse"
    if read_warning.startswith("not a regular"):
        return "non-regular"
    if read_warning.startswith("file changed"):
        return "changed-during-read"
    return "read-failed"


def scan_sources(config: dict[str, Any]) -> tuple[list[dict[str, Any]], list[str]]:
    """Scan configured roots read-only and return manifest records plus warnings."""
    validate_config(config)
    scan = config.get("scan", {})
    max_content_bytes = int(scan.get("max_content_bytes", 2_000_000))
    global_excludes = set(scan.get("exclude_directories", []))
    records: list[dict[str, Any]] = []
    warnings: list[str] = []

    for source_order, source in enumerate(config.get("sources", [])):
        root_id = str(source["id"])
        root = Path(str(source["path"])).expanduser().resolve()
        family = str(source.get("family", "unclassified"))
        excludes = global_excludes | set(source.get("exclude_directories", []))
        if not root.is_dir():
            warnings.append(f"{root_id}: missing source root {root}")
            continue

        for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
            dirnames[:] = sorted(
                name
                for name in dirnames
                if name not in excludes and not name.endswith(".egg-info")
            )
            base = Path(dirpath)
            for filename in sorted(filenames):
                path = base / filename
                relative = path.relative_to(root)
                suffix = path.suffix.lower()
                if suffix not in SELECTED_EXTENSIONS:
                    continue
                try:
                    info = path.lstat()
                except OSError as exc:
                    warnings.append(f"{root_id}:{relative}: stat failed: {exc}")
                    continue
                classification = classify_path(relative)
                body: str | None = None
                sha256: str | None = None
                body_sha256: str | None = None
                read_warning: str | None = None
                if classification["content_indexable"]:
                    body, sha256, read_warning = _safe_text(path, max_content_bytes)
                    if body is not None:
                        body_sha256 = hashlib.sha256(body.encode("utf-8")).hexdigest()
                    if read_warning:
                        warnings.append(f"{root_id}:{relative}: {read_warning}")
                    content_status = _content_status(read_warning)
                    content_skip_reason = read_warning
                else:
                    content_status = "not-content-indexable"
                    content_skip_reason = "tier or vendor policy excludes body indexing"
                title = _extract_title(path, body)
                records.append(
                    {
                        "record_id": f"{root_id}:{relative.as_posix()}",
                        "root_id": root_id,
                        "source_order": source_order,
                        "family": family,
                        "source_root": str(root),
                        "absolute_path": str(path),
                        "relative_path": relative.as_posix(),
                        "suffix": suffix,
                        "title": title,
                        "size_bytes": int(info.st_size),
                        "mtime_ns": int(info.st_mtime_ns),
                        "body": body,
                        "sha256": sha256,
                        "body_sha256": body_sha256,
                        "content_status": content_status,
                        "content_skip_reason": content_skip_reason,
                        "is_representative": False,
                        "duplicate_count": 1,
                        **classification,
                    }
                )
    return records, warnings


def assign_duplicate_representatives(records: list[dict[str, Any]]) -> None:
    """Mark exactly one retrieval representative per byte-identical content hash."""
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        record["is_representative"] = False
        record["duplicate_count"] = 1
        if record.get("sha256"):
            groups[str(record["sha256"])].append(record)

    for items in groups.values():
        items.sort(
            key=lambda item: (
                sum(part.lower() in ARCHIVAL_PARTS for part in Path(str(item["relative_path"])).parts),
                int(item["source_order"]),
                len(str(item["relative_path"]).split("/")),
                str(item["relative_path"]),
            )
        )
        for item in items:
            item["duplicate_count"] = len(items)
        items[0]["is_representative"] = True


def build_sqlite_index(records: list[dict[str, Any]], database_path: Path) -> None:
    """Build a disposable FTS5 index from retrieval representatives."""
    database_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = database_path.with_suffix(database_path.suffix + ".tmp")
    if temporary.exists():
        temporary.unlink()
    connection = sqlite3.connect(temporary)
    try:
        connection.executescript(
            """
            PRAGMA journal_mode=DELETE;
            PRAGMA synchronous=FULL;
            CREATE TABLE documents (
                id INTEGER PRIMARY KEY,
                record_id TEXT NOT NULL UNIQUE,
                root_id TEXT NOT NULL,
                family TEXT NOT NULL,
                source_root TEXT NOT NULL,
                absolute_path TEXT NOT NULL UNIQUE,
                relative_path TEXT NOT NULL,
                suffix TEXT NOT NULL,
                title TEXT NOT NULL,
                tier TEXT NOT NULL,
                signals_json TEXT NOT NULL,
                vendor INTEGER NOT NULL CHECK(vendor IN (0,1)),
                artifact INTEGER NOT NULL CHECK(artifact IN (0,1)),
                content_indexable INTEGER NOT NULL CHECK(content_indexable IN (0,1)),
                size_bytes INTEGER NOT NULL CHECK(size_bytes >= 0),
                mtime_ns INTEGER NOT NULL,
                sha256 TEXT,
                body_sha256 TEXT,
                content_status TEXT NOT NULL,
                content_skip_reason TEXT,
                is_representative INTEGER NOT NULL CHECK(is_representative IN (0,1)),
                duplicate_count INTEGER NOT NULL CHECK(duplicate_count >= 1)
            );
            CREATE VIRTUAL TABLE documents_fts USING fts5(
                title,
                body,
                absolute_path UNINDEXED,
                root_id UNINDEXED,
                family UNINDEXED,
                tier UNINDEXED,
                sha256 UNINDEXED,
                body_sha256 UNINDEXED,
                duplicate_count UNINDEXED,
                tokenize='unicode61 remove_diacritics 2',
                prefix='2 3 4'
            );
            CREATE INDEX documents_root_idx ON documents(root_id);
            CREATE INDEX documents_sha_idx ON documents(sha256);
            """
        )
        for record in records:
            cursor = connection.execute(
                """INSERT INTO documents (
                    record_id, root_id, family, source_root, absolute_path,
                    relative_path, suffix, title, tier, signals_json, vendor,
                    artifact, content_indexable, size_bytes, mtime_ns, sha256,
                    body_sha256, content_status, content_skip_reason,
                    is_representative, duplicate_count
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (
                    record["record_id"],
                    record["root_id"],
                    record["family"],
                    record["source_root"],
                    record["absolute_path"],
                    record["relative_path"],
                    record["suffix"],
                    record["title"],
                    record["tier"],
                    _json_dumps(record["signals"]),
                    int(record["vendor"]),
                    int(record["artifact"]),
                    int(record["content_indexable"]),
                    record["size_bytes"],
                    record["mtime_ns"],
                    record["sha256"],
                    record["body_sha256"],
                    record["content_status"],
                    record["content_skip_reason"],
                    int(record["is_representative"]),
                    record["duplicate_count"],
                ),
            )
            if record["is_representative"] and record.get("body") is not None:
                connection.execute(
                    """INSERT INTO documents_fts (
                        rowid, title, body, absolute_path, root_id, family, tier,
                        sha256, body_sha256, duplicate_count
                    ) VALUES (?,?,?,?,?,?,?,?,?,?)""",
                    (
                        cursor.lastrowid,
                        record["title"],
                        record["body"],
                        record["absolute_path"],
                        record["root_id"],
                        record["family"],
                        record["tier"],
                        record["sha256"],
                        record["body_sha256"],
                        str(record["duplicate_count"]),
                    ),
                )
        connection.commit()
        check = connection.execute("PRAGMA integrity_check").fetchone()
        if not check or check[0] != "ok":
            raise RuntimeError(f"SQLite integrity check failed: {check}")
    finally:
        connection.close()
    temporary.replace(database_path)


def search_index(
    database_path: Path,
    query: str,
    limit: int = 20,
    root_id: str | None = None,
    tier: str | None = None,
) -> list[dict[str, Any]]:
    """Search the FTS index and return auditable source paths and snippets."""
    if limit < 1 or limit > 500:
        raise ValueError("limit must be between 1 and 500")
    connection = connect_sqlite_readonly(database_path)
    connection.row_factory = sqlite3.Row
    try:
        clauses = ["documents_fts MATCH ?"]
        parameters: list[Any] = [query]
        if root_id:
            clauses.append("documents_fts.root_id = ?")
            parameters.append(root_id)
        if tier:
            clauses.append("documents_fts.tier = ?")
            parameters.append(tier)
        parameters.append(limit)
        rows = connection.execute(
            f"""SELECT
                documents_fts.rowid AS rowid,
                documents_fts.title AS title,
                documents_fts.absolute_path AS absolute_path,
                documents_fts.root_id AS root_id,
                documents_fts.family AS family,
                documents_fts.tier AS tier,
                documents_fts.sha256 AS sha256,
                CAST(documents_fts.duplicate_count AS INTEGER) AS duplicate_count,
                documents.relative_path AS relative_path,
                documents.signals_json AS signals_json,
                documents.vendor AS vendor,
                documents.artifact AS artifact,
                snippet(documents_fts, 1, '[', ']', ' … ', 24) AS snippet,
                bm25(documents_fts, 8.0, 1.0) AS score
            FROM documents_fts
            JOIN documents ON documents.id = documents_fts.rowid
            WHERE {' AND '.join(clauses)}
            ORDER BY score
            LIMIT ?""",
            parameters,
        ).fetchall()
        results = []
        for row in rows:
            result = dict(row)
            result["signals"] = json.loads(result.pop("signals_json"))
            result["vendor"] = bool(result["vendor"])
            result["artifact"] = bool(result["artifact"])
            results.append(result)
        return results
    finally:
        connection.close()


def _signal_priority(record: dict[str, Any]) -> tuple[int, int, str]:
    signals = set(record["signals"])
    if "literature-candidate" in signals:
        rank = 0
    elif "empirical-evidence-candidate" in signals:
        rank = 1
    elif "protocol-or-plan" in signals:
        rank = 2
    elif "theory-candidate" in signals:
        rank = 3
    elif Path(record["relative_path"]).name.lower().startswith("readme"):
        rank = 4
    else:
        rank = 5
    quality_penalty = 1 if "smoke-only" in signals else 0
    return quality_penalty, rank, record["relative_path"]


def write_repository_notes(
    records: list[dict[str, Any]],
    config: dict[str, Any],
    output_directory: Path,
    source_revisions: dict[str, dict[str, Any]] | None = None,
    corpus_snapshot_id: str | None = None,
) -> list[Path]:
    """Write one generated Obsidian source card per configured repository."""
    validate_config(config)
    output_directory.mkdir(parents=True, exist_ok=True)
    resolved_output = output_directory.resolve()
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        grouped[record["root_id"]].append(record)
    written: list[Path] = []

    for source in config.get("sources", []):
        root_id = str(source["id"])
        root = Path(str(source["path"])).expanduser().resolve()
        revision = (source_revisions or {}).get(root_id) or git_metadata(root)
        if revision.get("tracked_dirty") is None:
            tracked_state = "status unknown"
        elif revision.get("tracked_dirty"):
            tracked_state = "dirty"
        else:
            tracked_state = "clean"
        items = grouped.get(root_id, [])
        tiers = Counter(item["tier"] for item in items)
        signals = Counter(signal for item in items for signal in item["signals"])
        indexed = sum(
            bool(item["is_representative"] and item["content_indexable"] and item.get("sha256"))
            for item in items
        )
        candidates = sorted(
            (
                item
                for item in items
                if item["tier"] in {"knowledge", "evidence"}
                and not item["vendor"]
                and "synthetic-or-fixture" not in item["signals"]
            ),
            key=_signal_priority,
        )[:40]
        lines = [
            "---",
            "type: source-repository",
            f"source_id: {root_id}",
            f"family: {source.get('family', 'unclassified')}",
            f"git_branch: {_json_dumps(revision.get('branch'))}",
            f"git_head: {_json_dumps(revision.get('head'))}",
            f"tracked_dirty: {_json_dumps(revision.get('tracked_dirty'))}",
            f"corpus_snapshot_id: {corpus_snapshot_id or 'unsealed'}",
            "generated: true",
            "---",
            "",
            f"# {source.get('name', root_id)}",
            "",
            f"Source root: [{root}]({root.as_uri()})",
            "",
            (
                f"Git revision: `{revision.get('branch')}@{str(revision.get('head'))[:12]}`; "
                f"tracked working tree {tracked_state}."
                if revision.get("is_git")
                else "Git revision: source root is not inside a Git worktree."
            ),
            "",
            "> This is a generated inventory card. It identifies candidates; it does not certify scientific claims.",
            f"> Corpus snapshot: [[Corpus Snapshot Receipt|`{corpus_snapshot_id or 'unsealed'}`]].",
            "",
            "## Coverage",
            "",
            f"- Manifested selected files: {len(items)}",
            f"- Retrieval representatives indexed: {indexed}",
        ]
        for key, value in sorted(tiers.items()):
            lines.append(f"- {key}: {value}")
        lines.extend(["", "## Candidate signals", ""])
        if signals:
            for key, value in sorted(signals.items()):
                lines.append(f"- {key}: {value}")
        else:
            lines.append("- None detected")
        lines.extend(
            [
                "",
                "## High-signal source-file preview (up to 40)",
                "",
                "> This is a capped, path-label preview, not exhaustive and not a scientific ranking. Ordering is literature, evidence, protocol, theory, README, then path. For complete coverage inspect `.cache/source-manifest.jsonl` or run:",
                "",
                "```bash",
                f"python3 scripts/corpus.py search '<FTS query>' --root-id {root_id} --format json",
                "```",
                "",
            ]
        )
        if candidates:
            for item in candidates:
                path = Path(item["absolute_path"])
                labels = ", ".join(item["signals"]) or item["tier"]
                lines.append(f"- [{item['relative_path']}]({path.as_uri()}) — {labels}")
        else:
            lines.append("- No candidates indexed")
        lines.extend(["", "## Vault links", "", "- [[Source Repositories]]", "- [[Corpus Semantics]]", "- [[Corpus Snapshot Receipt]]", ""])
        destination = (resolved_output / f"{root_id}.md").resolve()
        if not destination.is_relative_to(resolved_output):
            raise ValueError(f"source-card destination escapes output directory: {destination}")
        destination.write_text("\n".join(lines), encoding="utf-8")
        written.append(destination)
    return written


def _manifest_record(record: dict[str, Any]) -> dict[str, Any]:
    return {key: value for key, value in record.items() if key != "body"}


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    temporary.replace(path)


def _write_jsonl(path: Path, values: Iterable[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        for value in values:
            handle.write(_json_dumps(value) + "\n")
    temporary.replace(path)


def _corpus_snapshot_id(
    artifact_hashes: dict[str, str],
    source_revisions: dict[str, dict[str, Any]],
    scan_policy: dict[str, Any],
) -> str:
    payload = {
        "schema_version": CORPUS_SCHEMA_VERSION,
        "artifact_hashes": artifact_hashes,
        "source_revisions": source_revisions,
        "scan_policy": scan_policy,
    }
    digest = hashlib.sha256(_json_dumps(payload).encode("utf-8")).hexdigest()
    return f"corpus-{digest[:24]}"


def write_snapshot_receipt(path: Path, summary: dict[str, Any]) -> None:
    """Write the human-readable receipt for one sealed corpus build."""
    snapshot_id = str(summary["corpus_snapshot_id"])
    lines = [
        "---",
        "type: corpus-snapshot-receipt",
        f"corpus_snapshot_id: {snapshot_id}",
        f"built_at_utc: {summary['built_at_utc']}",
        "generated: true",
        "---",
        "",
        "# Corpus Snapshot Receipt",
        "",
        f"Snapshot: `{snapshot_id}`",
        "",
        "> This receipt binds measured corpus counts to exact generated bytes, scan policy, and index-time source revisions. It does not certify the scientific meaning of path-classified records.",
        "",
        "## Bound artifacts",
        "",
        "| Artifact | Absolute path | SHA-256 |",
        "|---|---|---|",
    ]
    for name, artifact_path in summary["artifact_paths"].items():
        lines.append(f"| {name} | `{artifact_path}` | `{summary['artifact_sha256'][name]}` |")
    lines.extend(
        [
            "",
            "## Measured coverage",
            "",
            f"- Source roots: {summary['source_count']}",
            f"- Manifest records: {summary['manifest_record_count']:,}",
            f"- Indexed representatives: {summary['indexed_representative_count']:,}",
            f"- Exact duplicate groups: {summary['duplicate_group_count']:,}",
            f"- Recorded exclusions/warnings: {summary['warning_count']:,}",
            "",
            "### Content status",
            "",
        ]
    )
    for status_name, count in summary["content_status_counts"].items():
        lines.append(f"- {status_name}: {count:,}")
    lines.extend(
        [
            "",
            "## Scan policy",
            "",
            "```json",
            json.dumps(summary["scan_policy"], indent=2, sort_keys=True),
            "```",
            "",
            "## Source revisions at index time",
            "",
            "| Source | Branch | HEAD | Tracked state |",
            "|---|---|---|---|",
        ]
    )
    for source_id, revision in summary["source_revisions"].items():
        state = revision.get("tracked_dirty")
        tracked_state = "unknown" if state is None else ("dirty" if state else "clean")
        lines.append(
            f"| {source_id} | `{revision.get('branch')}` | `{revision.get('head')}` | {tracked_state} |"
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text("\n".join(lines) + "\n", encoding="utf-8")
    temporary.replace(path)


def build_corpus(config_path: Path, vault_path: Path) -> dict[str, Any]:
    config_path = config_path.expanduser().resolve()
    vault_path = vault_path.expanduser().resolve()
    config = json.loads(config_path.read_text(encoding="utf-8"))
    validate_config(config)
    records, warnings = scan_sources(config)
    if not records:
        raise RuntimeError("scan produced no manifest records")
    assign_duplicate_representatives(records)

    cache = vault_path / ".cache"
    generated = vault_path / "generated"
    database = cache / "corpus.sqlite"
    manifest_path = cache / "source-manifest.jsonl"
    duplicate_path = generated / "duplicate-summary.json"
    warning_path = cache / "source-warnings.json"

    build_sqlite_index(records, database)
    _write_jsonl(manifest_path, (_manifest_record(record) for record in records))

    duplicate_groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        if record.get("sha256") and record["duplicate_count"] > 1:
            duplicate_groups[str(record["sha256"])].append(_manifest_record(record))
    duplicate_summary = [
        {
            "sha256": sha256,
            "copies": len(items),
            "representative": next(item["absolute_path"] for item in items if item["is_representative"]),
            "aliases": [item["absolute_path"] for item in items],
        }
        for sha256, items in duplicate_groups.items()
    ]
    duplicate_summary.sort(key=lambda item: (-item["copies"], item["representative"]))
    _write_json(duplicate_path, duplicate_summary)
    _write_json(warning_path, warnings)

    source_counts = Counter(record["root_id"] for record in records)
    tier_counts = Counter(record["tier"] for record in records)
    content_status_counts = Counter(record["content_status"] for record in records)
    content_skip_reason_counts = Counter(
        str(record["content_skip_reason"])
        for record in records
        if record.get("content_skip_reason") is not None
    )
    indexed_count = sum(bool(record["is_representative"] and record.get("body") is not None) for record in records)
    source_revisions = {
        str(source["id"]): git_metadata(Path(str(source["path"])))
        for source in config.get("sources", [])
    }
    warning_counts = Counter(warning.split(":", 1)[0] for warning in warnings)
    warning_examples: dict[str, list[str]] = defaultdict(list)
    for warning in warnings:
        source_id = warning.split(":", 1)[0]
        if len(warning_examples[source_id]) < 3:
            warning_examples[source_id].append(warning)

    scan_policy = dict(config.get("scan", {}))
    artifact_paths = {
        "manifest": str(manifest_path.resolve()),
        "duplicate_summary": str(duplicate_path.resolve()),
        "warnings": str(warning_path.resolve()),
        "database": str(database.resolve()),
        "config": str(config_path),
        "generator": str(Path(__file__).resolve()),
    }
    artifact_hashes = {name: _sha256_file(Path(path)) for name, path in artifact_paths.items()}
    snapshot_id = _corpus_snapshot_id(artifact_hashes, source_revisions, scan_policy)
    summary = {
        "schema_version": CORPUS_SCHEMA_VERSION,
        "corpus_snapshot_id": snapshot_id,
        "built_at_utc": datetime.now(timezone.utc).isoformat(),
        "artifact_paths": artifact_paths,
        "artifact_sha256": artifact_hashes,
        "scan_policy": scan_policy,
        "source_count": len(config.get("sources", [])),
        "manifest_record_count": len(records),
        "indexed_representative_count": indexed_count,
        "duplicate_group_count": len(duplicate_summary),
        "source_counts": dict(sorted(source_counts.items())),
        "tier_counts": dict(sorted(tier_counts.items())),
        "content_status_counts": dict(sorted(content_status_counts.items())),
        "content_skip_reason_counts": dict(sorted(content_skip_reason_counts.items())),
        "source_revisions": source_revisions,
        "warning_count": len(warnings),
        "warning_counts_by_source": dict(sorted(warning_counts.items())),
        "warning_examples_by_source": dict(sorted(warning_examples.items())),
    }
    _write_json(generated / "source-summary.json", summary)
    write_snapshot_receipt(vault_path / "maps" / "Corpus Snapshot Receipt.md", summary)
    write_repository_notes(
        records,
        config,
        vault_path / "sources" / "repositories",
        source_revisions=source_revisions,
        corpus_snapshot_id=snapshot_id,
    )
    return summary


def verify_corpus(vault_path: Path) -> dict[str, Any]:
    vault_path = vault_path.expanduser().resolve()
    summary_path = vault_path / "generated" / "source-summary.json"
    database = vault_path / ".cache" / "corpus.sqlite"
    manifest = vault_path / ".cache" / "source-manifest.jsonl"
    duplicate_path = vault_path / "generated" / "duplicate-summary.json"
    warning_path = vault_path / ".cache" / "source-warnings.json"
    failures: list[str] = []

    for path in (summary_path, database, manifest, duplicate_path, warning_path):
        if not path.is_file():
            failures.append(f"missing {path}")

    summary: dict[str, Any] = {}
    if summary_path.is_file():
        try:
            loaded = json.loads(summary_path.read_text(encoding="utf-8"))
            if not isinstance(loaded, dict):
                raise ValueError("root must be an object")
            summary = loaded
        except (json.JSONDecodeError, OSError, ValueError) as exc:
            failures.append(f"invalid source summary: {exc}")
    required_summary = {
        "schema_version",
        "corpus_snapshot_id",
        "artifact_paths",
        "artifact_sha256",
        "scan_policy",
        "source_revisions",
        "source_count",
        "manifest_record_count",
        "indexed_representative_count",
        "duplicate_group_count",
        "source_counts",
        "tier_counts",
        "content_status_counts",
        "content_skip_reason_counts",
        "warning_count",
    }
    if summary:
        missing_summary = required_summary - summary.keys()
        if missing_summary:
            failures.append(f"source summary missing {sorted(missing_summary)}")
        if summary.get("schema_version") != CORPUS_SCHEMA_VERSION:
            failures.append(
                f"source summary schema {summary.get('schema_version')} != {CORPUS_SCHEMA_VERSION}"
            )

    db_documents = 0
    db_fts = 0
    db_records: dict[str, tuple[Any, ...]] = {}
    expected_fts: dict[int, str] = {}
    actual_fts: dict[int, str] = {}
    integrity: str | None = None
    if database.is_file():
        try:
            connection = connect_sqlite_readonly(database)
            try:
                integrity = connection.execute("PRAGMA integrity_check").fetchone()[0]
                db_documents = connection.execute("SELECT count(*) FROM documents").fetchone()[0]
                db_fts = connection.execute("SELECT count(*) FROM documents_fts").fetchone()[0]
                for row in connection.execute(
                    """SELECT id, record_id, absolute_path, root_id, tier, sha256,
                              body_sha256, content_status, content_skip_reason,
                              is_representative, duplicate_count
                       FROM documents"""
                ):
                    rowid = int(row[0])
                    db_records[str(row[1])] = (
                        str(row[2]),
                        str(row[3]),
                        str(row[4]),
                        row[5],
                        row[6],
                        str(row[7]),
                        row[8],
                        int(row[9]),
                        int(row[10]),
                    )
                    if int(row[9]) and str(row[7]) == "indexed":
                        expected_fts[rowid] = str(row[6])
                for rowid, body, declared_hash in connection.execute(
                    "SELECT rowid, body, body_sha256 FROM documents_fts"
                ):
                    normalized_hash = hashlib.sha256(str(body).encode("utf-8")).hexdigest()
                    actual_fts[int(rowid)] = normalized_hash
                    if str(declared_hash) != normalized_hash:
                        failures.append(f"FTS body hash metadata mismatch at rowid {rowid}")
            finally:
                connection.close()
        except (sqlite3.Error, OSError, ValueError) as exc:
            failures.append(f"SQLite verification failed: {exc}")
        if integrity != "ok":
            failures.append(f"SQLite integrity check: {integrity}")

    manifest_lines = 0
    manifest_records: dict[str, tuple[Any, ...]] = {}
    manifest_status_counts: Counter[str] = Counter()
    manifest_source_counts: Counter[str] = Counter()
    manifest_tier_counts: Counter[str] = Counter()
    manifest_skip_reason_counts: Counter[str] = Counter()
    manifest_duplicate_groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    if manifest.is_file():
        with manifest.open(encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, start=1):
                try:
                    value = json.loads(line)
                    required = {
                        "record_id",
                        "absolute_path",
                        "root_id",
                        "tier",
                        "signals",
                        "sha256",
                        "body_sha256",
                        "content_status",
                        "content_skip_reason",
                        "is_representative",
                        "duplicate_count",
                    }
                    missing = required - value.keys()
                    if missing:
                        failures.append(f"manifest line {line_number} missing {sorted(missing)}")
                        break
                    record_id = str(value["record_id"])
                    if record_id in manifest_records:
                        failures.append(f"manifest duplicate record_id {record_id}")
                        break
                    content_status = str(value["content_status"])
                    manifest_status_counts[content_status] += 1
                    manifest_source_counts[str(value["root_id"])] += 1
                    manifest_tier_counts[str(value["tier"])] += 1
                    if value["content_skip_reason"] is not None:
                        manifest_skip_reason_counts[str(value["content_skip_reason"])] += 1
                    manifest_records[record_id] = (
                        str(value["absolute_path"]),
                        str(value["root_id"]),
                        str(value["tier"]),
                        value["sha256"],
                        value["body_sha256"],
                        content_status,
                        value["content_skip_reason"],
                        int(bool(value["is_representative"])),
                        int(value["duplicate_count"]),
                    )
                    if value["sha256"] and int(value["duplicate_count"]) > 1:
                        manifest_duplicate_groups[str(value["sha256"])].append(
                            {
                                "absolute_path": str(value["absolute_path"]),
                                "is_representative": bool(value["is_representative"]),
                                "duplicate_count": int(value["duplicate_count"]),
                            }
                        )
                except (json.JSONDecodeError, TypeError, ValueError) as exc:
                    failures.append(f"manifest line {line_number}: {exc}")
                    break
                manifest_lines += 1

    if manifest_lines == 0:
        failures.append("manifest contains no records")

    if db_documents != manifest_lines:
        failures.append(f"database documents {db_documents} != manifest records {manifest_lines}")
    if manifest_records != db_records:
        all_ids = sorted(set(manifest_records) | set(db_records))
        mismatch = next(
            (record_id for record_id in all_ids if manifest_records.get(record_id) != db_records.get(record_id)),
            "unknown",
        )
        failures.append(f"manifest/database mismatch at record_id {mismatch}")
    if set(expected_fts) != set(actual_fts):
        failures.append(
            f"FTS rowid set mismatch: expected {len(expected_fts)}, observed {len(actual_fts)}"
        )
    for rowid in sorted(set(expected_fts) & set(actual_fts)):
        if expected_fts[rowid] != actual_fts[rowid]:
            failures.append(f"FTS body hash mismatch at rowid {rowid}")
            break

    expected_duplicate_summary: list[dict[str, Any]] = []
    for sha256, items in manifest_duplicate_groups.items():
        representatives = [item["absolute_path"] for item in items if item["is_representative"]]
        if len(representatives) != 1:
            failures.append(
                f"manifest duplicate group {sha256} has {len(representatives)} representatives"
            )
            continue
        if any(item["duplicate_count"] != len(items) for item in items):
            failures.append(f"manifest duplicate group {sha256} has inconsistent duplicate_count")
        expected_duplicate_summary.append(
            {
                "sha256": sha256,
                "copies": len(items),
                "representative": representatives[0],
                "aliases": [item["absolute_path"] for item in items],
            }
        )
    expected_duplicate_summary.sort(key=lambda item: (-item["copies"], item["representative"]))

    duplicate_count: int | None = None
    duplicates: list[dict[str, Any]] | None = None
    if duplicate_path.is_file():
        try:
            loaded_duplicates = json.loads(duplicate_path.read_text(encoding="utf-8"))
            if not isinstance(loaded_duplicates, list):
                raise ValueError("root must be a list")
            duplicates = loaded_duplicates
            duplicate_count = len(duplicates)
        except (json.JSONDecodeError, OSError, ValueError) as exc:
            failures.append(f"invalid duplicate summary: {exc}")
    if duplicates is not None and duplicates != expected_duplicate_summary:
        failures.append("duplicate summary does not match manifest hash groups and aliases")
    warning_count: int | None = None
    if warning_path.is_file():
        try:
            warnings = json.loads(warning_path.read_text(encoding="utf-8"))
            if not isinstance(warnings, list):
                raise ValueError("root must be a list")
            warning_count = len(warnings)
        except (json.JSONDecodeError, OSError, ValueError) as exc:
            failures.append(f"invalid source warnings: {exc}")

    if summary and not (required_summary - summary.keys()):
        measured = {
            "source_count": len(summary["source_revisions"])
            if isinstance(summary.get("source_revisions"), dict)
            else None,
            "manifest_record_count": manifest_lines,
            "indexed_representative_count": len(expected_fts),
            "duplicate_group_count": duplicate_count,
            "warning_count": warning_count,
            "source_counts": dict(sorted(manifest_source_counts.items())),
            "tier_counts": dict(sorted(manifest_tier_counts.items())),
            "content_status_counts": dict(sorted(manifest_status_counts.items())),
            "content_skip_reason_counts": dict(sorted(manifest_skip_reason_counts.items())),
        }
        for key, value in measured.items():
            if summary.get(key) != value:
                failures.append(f"source summary {key}={summary.get(key)!r} != measured {value!r}")

        artifact_paths = summary.get("artifact_paths")
        declared_hashes = summary.get("artifact_sha256")
        if not isinstance(artifact_paths, dict) or not isinstance(declared_hashes, dict):
            failures.append("source summary artifact paths/hashes must be objects")
        else:
            required_artifacts = {"manifest", "duplicate_summary", "warnings", "database", "config", "generator"}
            if set(artifact_paths) != required_artifacts:
                failures.append(
                    f"source summary artifact keys {sorted(artifact_paths)} != {sorted(required_artifacts)}"
                )
            expected_local_paths = {
                "manifest": manifest,
                "duplicate_summary": duplicate_path,
                "warnings": warning_path,
                "database": database,
                "generator": Path(__file__).resolve(),
            }
            actual_hashes: dict[str, str] = {}
            for name, declared_path in artifact_paths.items():
                path = Path(str(declared_path)).expanduser().resolve()
                if name in expected_local_paths and path != expected_local_paths[name]:
                    failures.append(f"source summary {name} path is not the expected local artifact")
                if not path.is_file():
                    failures.append(f"source summary artifact missing: {path}")
                    continue
                actual_hashes[str(name)] = _sha256_file(path)
                if declared_hashes.get(name) != actual_hashes[str(name)]:
                    failures.append(f"source summary artifact hash mismatch: {name}")
            if set(artifact_paths) != set(declared_hashes):
                failures.append("source summary artifact path/hash key mismatch")
            source_revisions = summary.get("source_revisions")
            scan_policy = summary.get("scan_policy")
            try:
                config_path = Path(str(artifact_paths["config"])).expanduser().resolve()
                verified_config = json.loads(config_path.read_text(encoding="utf-8"))
                validate_config(verified_config)
                config_source_ids = {
                    str(source["id"]) for source in verified_config["sources"]
                }
                revision_source_ids = (
                    set(source_revisions) if isinstance(source_revisions, dict) else set()
                )
                if revision_source_ids != config_source_ids:
                    failures.append(
                        "source summary config source IDs do not match source revision IDs"
                    )
                if summary.get("source_count") != len(config_source_ids):
                    failures.append(
                        f"source summary source_count={summary.get('source_count')!r} "
                        f"!= configured {len(config_source_ids)}"
                    )
                if not set(manifest_source_counts).issubset(config_source_ids):
                    failures.append("manifest contains root IDs absent from config source IDs")
            except (KeyError, json.JSONDecodeError, OSError, TypeError, ValueError) as exc:
                failures.append(f"invalid configured source identity set: {exc}")
            if isinstance(source_revisions, dict) and isinstance(scan_policy, dict):
                snapshot_id = _corpus_snapshot_id(actual_hashes, source_revisions, scan_policy)
                if summary.get("corpus_snapshot_id") != snapshot_id:
                    failures.append("source summary corpus_snapshot_id mismatch")
            else:
                failures.append("source summary revisions/scan policy must be objects")

    return {
        "ok": not failures,
        "failures": failures,
        "corpus_snapshot_id": summary.get("corpus_snapshot_id") if summary else None,
        "sqlite_integrity": integrity,
        "manifest_records": manifest_lines,
        "database_documents": db_documents,
        "indexed_documents": db_fts,
    }


def _parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    build = subparsers.add_parser("build", help="Rebuild manifest, FTS index, and repository cards")
    build.add_argument("--config", type=Path, default=Path("config/sources.json"))
    build.add_argument("--vault", type=Path, default=Path("."))

    search = subparsers.add_parser("search", help="Search the deterministic FTS corpus")
    search.add_argument("query")
    search.add_argument("--database", type=Path, default=Path(".cache/corpus.sqlite"))
    search.add_argument("--limit", type=int, default=20)
    search.add_argument("--root-id")
    search.add_argument("--tier")
    search.add_argument("--format", choices=("json", "text"), default="text")

    verify = subparsers.add_parser("verify", help="Validate generated corpus artifacts")
    verify.add_argument("--vault", type=Path, default=Path("."))
    return parser.parse_args()


def main() -> int:
    args = _parse_arguments()
    if args.command == "build":
        print(json.dumps(build_corpus(args.config, args.vault.resolve()), indent=2, sort_keys=True))
        return 0
    if args.command == "search":
        hits = search_index(args.database, args.query, args.limit, args.root_id, args.tier)
        if args.format == "json":
            print(json.dumps(hits, indent=2, ensure_ascii=False))
        else:
            for number, hit in enumerate(hits, start=1):
                print(f"[{number}] {hit['title']} ({hit['root_id']}, duplicates={hit['duplicate_count']})")
                print(f"    {hit['absolute_path']}")
                print(f"    {hit['snippet']}")
        return 0
    if args.command == "verify":
        result = verify_corpus(args.vault.resolve())
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0 if result["ok"] else 1
    raise AssertionError(args.command)


if __name__ == "__main__":
    raise SystemExit(main())
