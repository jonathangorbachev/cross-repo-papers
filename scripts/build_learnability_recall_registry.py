#!/usr/bin/env python3
"""Build a denominator-bound prior-work registry for the 9D learnability program.

Source roots, Hermes sessions, tmux captures, and cloud listings are read-only.
Generated registry artifacts are written only inside the selected output root.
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
from typing import Any, Iterable, Iterator, Sequence

TEXT_EXTENSIONS = {
    ".md",
    ".tex",
    ".bib",
    ".rst",
    ".txt",
    ".html",
    ".json",
    ".jsonl",
    ".yaml",
    ".yml",
    ".csv",
    ".tsv",
    ".py",
    ".sh",
    ".bash",
    ".toml",
    ".ipynb",
}
STRUCTURED_EXTENSIONS = {".json", ".jsonl", ".yaml", ".yml", ".csv", ".tsv"}
IMPLEMENTATION_EXTENSIONS = {".py", ".sh", ".bash", ".ipynb"}

ALLOWED_DISPOSITIONS = {
    "included",
    "excluded",
    "duplicate",
    "superseded",
    "invalid",
    "blocked",
    "active",
}
ALLOWED_PROPOSAL_CLASSIFICATIONS = {
    "already answered",
    "partially answered",
    "unanswered",
    "invalidated",
    "active",
}

ROLE_PATH_RE = re.compile(
    r"(?:^|[/_. -])(?:"
    r"plans?|protocols?|prereg(?:istration)?|authori[sz]ations?|preflight|"
    r"results?|statuses?|calculations?|analysis|analyses|verdicts?|decisions?|"
    r"stop(?:[-_ ]?rules?)?|gates?|advisors?|ledgers?|reports?|receipts?|"
    r"audits?|adjudications?|experiments?|benchmarks?|evaluations?|curation|"
    r"runs?|history|manifests?|stats?|scores?|summar(?:y|ies)"
    r")(?:$|[/_. -])",
    re.IGNORECASE,
)
HIGH_SIGNAL_PARTS = {
    "benchmarks",
    "experiments",
    "plans",
    "protocols",
    "results",
    "evaluations",
    "curation",
    "research",
    "runs",
    "history",
}
LEARNABILITY_RE = re.compile(
    r"(?:learnability|data[-_ ]?value|datapoint[-_ ]?value|acquisition[-_ ]?value|"
    r"pi0?\.?(?:5)|pi05|robotwin|robomimic|rf_flev|feature[-_ ]?leverage|"
    r"curator|selection[-_ ]?(?:not|vs)[-_ ]?prediction|exact[-_ ]?(?:add|delete|deletion)|"
    r"leave[-_ ]?(?:one|group|task)[-_ ]?out|\bloo\b|\bloto\b|gradient[-_ ]?align|"
    r"group[-_ ]?truth|finite[-_ ]?(?:update|retrain)|collect_nothing)",
    re.IGNORECASE,
)
ROLE_CONTENT_RE = re.compile(
    r"(?:\bexperiment\b|\bproposal\b|\bplan\b|\bprotocol\b|\bresult\b|"
    r"\bstatus\b|\bverdict\b|\bdecision\b|\bstop rule\b|\bterminal\b|"
    r"\bmetric\b|\bp\s*[<=>]|\bsnr\b|\bseed(?:s)?\b|\bactive\b|\bblocked\b|"
    r"\binvalid(?:ated)?\b|\bsuperseded\b|\badjudication\b|\bauthorization\b)",
    re.IGNORECASE,
)

STATUS_LINE_RE = re.compile(
    r"(?im)^[ \t]*(?:[-*]?[ \t]*)?(?:\*\*)?"
    r"(?:status|terminal(?: status)?|verdict|decision|gate(?: status)?|outcome)"
    r"(?:\*\*)?[ \t]*[:=][ \t]*([^\n]{1,240})"
)
SECRET_RE = re.compile(
    r"(?i)(?:sk-[A-Za-z0-9_-]{12,}|(?:api|access|secret|auth)[-_ ]?key\s*[:=]\s*\S+|"
    r"bearer\s+[A-Za-z0-9._-]{12,})"
)

ACTIVE_TOKENS = ("ACTIVE", "RUNNING", "IN_PROGRESS", "DISPATCHED", "STARTED")
INVALID_TOKENS = (
    "INVALID",
    "INVALIDATED",
    "DISQUALIFIED",
    "UNAUTHORIZED",
    "CONTAMINATED",
    "AUDIT_FAIL",
)
BLOCKED_TOKENS = (
    "BLOCKED",
    "NO_GO",
    "UNREACHABLE",
    "FLOOR_GATE_FAIL",
    "CEILING_GATE_FAIL",
    "STOPPED_BY_GATE",
)
SUPERSEDED_TOKENS = ("SUPERSEDED", "OBSOLETE", "DEPRECATED")


def canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def iso_from_timestamp(value: float) -> str:
    return datetime.fromtimestamp(value, tz=timezone.utc).isoformat()


def _run_git(root: Path, *arguments: str, timeout: int = 60) -> tuple[int, bytes]:
    try:
        completed = subprocess.run(
            ["git", "-C", str(root), *arguments],
            check=False,
            capture_output=True,
            timeout=timeout,
        )
    except (OSError, subprocess.TimeoutExpired):
        return 1, b""
    return completed.returncode, completed.stdout


def git_file_sets(root: Path) -> tuple[bool, set[str], set[str], dict[str, Any]]:
    root_code, git_root = _run_git(root, "rev-parse", "--show-toplevel")
    if root_code != 0:
        return False, set(), set(), {
            "is_git": False,
            "branch": None,
            "head": None,
            "git_root": None,
        }
    tracked_code, tracked_raw = _run_git(root, "ls-files", "-z", "--cached")
    untracked_code, untracked_raw = _run_git(
        root, "ls-files", "-z", "--others", "--exclude-standard"
    )
    _, branch_raw = _run_git(root, "branch", "--show-current")
    _, head_raw = _run_git(root, "rev-parse", "HEAD")
    tracked = (
        {item.decode("utf-8", "surrogateescape") for item in tracked_raw.split(b"\0") if item}
        if tracked_code == 0
        else set()
    )
    untracked = (
        {item.decode("utf-8", "surrogateescape") for item in untracked_raw.split(b"\0") if item}
        if untracked_code == 0
        else set()
    )
    return True, tracked, untracked, {
        "is_git": True,
        "branch": branch_raw.decode("utf-8", "replace").strip() or "DETACHED",
        "head": head_raw.decode("ascii", "replace").strip() or None,
        "git_root": git_root.decode("utf-8", "replace").strip(),
    }


def extract_status_values(path: Path, body: str | None) -> list[str]:
    if not body:
        return []
    values: list[str] = []
    if path.suffix.lower() == ".json":
        try:
            parsed = json.loads(body)
        except json.JSONDecodeError:
            parsed = None
        if isinstance(parsed, dict):
            for key in (
                "terminal_status",
                "status",
                "verdict",
                "decision",
                "gate_status",
                "overall_status",
                "outcome",
            ):
                value = parsed.get(key)
                if isinstance(value, (str, int, float, bool)):
                    values.append(str(value)[:240])
    if path.suffix.lower() in {".md", ".txt", ".rst", ".tex", ".html"}:
        values.extend(match.group(1).strip() for match in STATUS_LINE_RE.finditer(body[:100000]))
    return list(dict.fromkeys(value for value in values if value))


def artifact_classes(path: Path, body: str | None) -> list[str]:
    normalized = path.as_posix().lower()
    name = path.name.lower()
    text = body or ""
    classes: set[str] = set()
    if re.search(r"(?:plan|protocol|prereg|authorization|preflight|contract)", normalized):
        classes.add("plan_or_protocol")
    if re.search(r"(?:result|evaluation|metric|score)", normalized):
        classes.add("result")
    if re.search(r"(?:status|run|progress)", normalized):
        classes.add("status")
    if re.search(r"(?:calc|analysis|stats|statistic|notebook)", normalized):
        classes.add("calculation")
    if path.suffix.lower() in IMPLEMENTATION_EXTENSIONS and any(
        part.lower() in HIGH_SIGNAL_PARTS for part in path.parts
    ):
        classes.add("calculation")
    if re.search(r"(?:verdict|decision|adjudication|audit)", normalized):
        classes.add("verdict")
    if re.search(r"(?:advisor|ledger)", normalized):
        classes.add("advisor_ledger")
    if re.search(r"(?:manifest|receipt|freeze|provenance)", normalized):
        classes.add("custody")
    if re.search(r"(?i)\bstop[-_ ]?rule\b|do not (?:rerun|repeat)|\bkill criterion\b", text):
        classes.add("stop_rule")
    if ROLE_PATH_RE.search(normalized) and not classes:
        classes.add("evidence_record")
    if name in {"readme.md", "readme.txt"} and any(
        part.lower() in HIGH_SIGNAL_PARTS for part in path.parts
    ):
        classes.add("plan_or_protocol")
    return sorted(classes)


def _candidate_decision(
    *,
    source_id: str,
    family: str,
    path: Path,
    relative_path: Path,
    body: str | None,
    is_vault: bool,
) -> tuple[bool, bool, list[str], list[str]]:
    suffix = path.suffix.lower()
    normalized = relative_path.as_posix().lower()
    classes = artifact_classes(relative_path, body)
    reasons: list[str] = []
    relevant_text = f"{normalized}\n{body or ''}"
    learnability_match = bool(LEARNABILITY_RE.search(relevant_text))
    relevant = family == "learnability" or learnability_match

    if is_vault and suffix == ".md":
        reasons.append("all curated-vault Markdown is in the broad candidate denominator")
        return True, learnability_match, reasons, classes or ["curated_note"]

    if suffix not in TEXT_EXTENSIONS:
        return False, relevant, reasons, classes

    high_signal = any(part.lower() in HIGH_SIGNAL_PARTS for part in relative_path.parts)
    if family == "learnability" and (classes or high_signal):
        reasons.append("learnability-family selected-extension artifact path")
        return True, True, reasons, classes or ["evidence_record"]

    if learnability_match and (classes or ROLE_CONTENT_RE.search(body or "")):
        reasons.append("cross-family learnability fingerprint plus artifact-role signal")
        return True, True, reasons, classes or ["evidence_record"]

    return False, relevant, reasons, classes


def _iter_files(root: Path, excludes: set[str]) -> Iterator[Path]:
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames[:] = sorted(
            name
            for name in dirnames
            if name not in excludes
            and not name.endswith(".egg-info")
            and name != "learnability-recall-registry"
        )
        base = Path(dirpath)
        for filename in sorted(filenames):
            yield base / filename


def scan_file_sources(
    config: dict[str, Any],
    vault_root: Path | None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    scan = config.get("scan", {})
    max_content_bytes = int(scan.get("max_content_bytes", 2_000_000))
    global_excludes = set(scan.get("exclude_directories", [])) | {".git"}
    sources = [dict(source) for source in config.get("sources", [])]
    if vault_root is not None:
        sources.append(
            {
                "id": "cross-repo-papers-curated",
                "name": "Cross-repository curated note layer",
                "family": "curated",
                "path": str(vault_root),
                "is_vault": True,
                "exclude_directories": [".git", ".cache"],
            }
        )

    universe: list[dict[str, Any]] = []
    candidates: list[dict[str, Any]] = []
    root_records: list[dict[str, Any]] = []
    warnings: list[str] = []

    for source_order, source in enumerate(sources):
        source_id = str(source["id"])
        family = str(source.get("family", "unclassified"))
        root = Path(str(source["path"])).expanduser().resolve()
        is_vault = bool(source.get("is_vault", False))
        excludes = global_excludes | set(source.get("exclude_directories", []))
        if not root.is_dir():
            warnings.append(f"missing root: {source_id}:{root}")
            root_records.append(
                {
                    "source_id": source_id,
                    "path": str(root),
                    "exists": False,
                    "family": family,
                }
            )
            continue
        is_git, tracked, untracked, git = git_file_sets(root)
        root_records.append(
            {
                "source_id": source_id,
                "path": str(root),
                "exists": True,
                "family": family,
                "source_order": source_order,
                "excludes": sorted(excludes),
                **git,
            }
        )
        for path in _iter_files(root, excludes):
            relative = path.relative_to(root)
            relative_text = relative.as_posix()
            try:
                info = path.lstat()
            except OSError as exc:
                warnings.append(f"stat failed: {source_id}:{relative_text}:{exc}")
                continue
            if path.is_symlink() or not stat.S_ISREG(info.st_mode):
                universe.append(
                    {
                        "universe_id": f"file:{source_id}:{sha256_bytes(relative_text.encode())[:20]}",
                        "source_id": source_id,
                        "primary_locator": str(path),
                        "relative_path": relative_text,
                        "bytes": info.st_size,
                        "mtime_ns": info.st_mtime_ns,
                        "candidate": False,
                        "candidate_reasons": [],
                        "scan_status": "non-regular-or-symlink",
                    }
                )
                continue

            body: str | None = None
            read_status = "not-read-noncandidate-extension"
            if path.suffix.lower() in TEXT_EXTENSIONS and info.st_size <= max_content_bytes:
                try:
                    data = path.read_bytes()
                    if len(data) != info.st_size:
                        read_status = "changed-during-read"
                    else:
                        body = data.decode("utf-8", "replace")
                        read_status = "read"
                except OSError as exc:
                    read_status = f"read-failed:{type(exc).__name__}"
            elif path.suffix.lower() in TEXT_EXTENSIONS:
                read_status = "content-size-limit"

            candidate, relevant, reasons, classes = _candidate_decision(
                source_id=source_id,
                family=family,
                path=path,
                relative_path=relative,
                body=body,
                is_vault=is_vault,
            )
            if is_git:
                if relative_text in tracked:
                    git_state = "tracked"
                elif relative_text in untracked:
                    git_state = "untracked"
                else:
                    git_state = "ignored-or-unlisted"
            else:
                git_state = "not-a-git-root"
            universe_id = f"file:{source_id}:{sha256_bytes(relative_text.encode())[:20]}"
            universe_row = {
                "universe_id": universe_id,
                "source_id": source_id,
                "family": family,
                "primary_locator": str(path),
                "relative_path": relative_text,
                "bytes": info.st_size,
                "mtime_ns": info.st_mtime_ns,
                "mtime_utc": iso_from_timestamp(info.st_mtime),
                "suffix": path.suffix.lower(),
                "git_state": git_state,
                "candidate": candidate,
                "candidate_reasons": reasons,
                "artifact_classes": classes,
                "relevant": relevant,
                "scan_status": read_status,
            }
            universe.append(universe_row)
            if not candidate:
                continue
            try:
                digest = sha256_file(path)
            except OSError as exc:
                warnings.append(f"hash failed: {source_id}:{relative_text}:{exc}")
                digest = None
            status_values = extract_status_values(path, body)
            candidates.append(
                {
                    "candidate_id": universe_id.replace("file:", "candidate:file:", 1),
                    "universe_id": universe_id,
                    "store": "file",
                    "source_id": source_id,
                    "family": family,
                    "primary_locator": str(path),
                    "relative_path": relative_text,
                    "bytes": info.st_size,
                    "sha256": digest,
                    "mtime_ns": info.st_mtime_ns,
                    "mtime_utc": iso_from_timestamp(info.st_mtime),
                    "git_state": git_state,
                    "git_head": git.get("head"),
                    "artifact_classes": classes,
                    "candidate_reasons": reasons,
                    "relevant": relevant,
                    "status_values": status_values,
                    "content_scan_status": read_status,
                    "aliases": [],
                }
            )

    universe.sort(key=lambda row: (row["source_id"], row["relative_path"]))
    candidates.sort(key=lambda row: (row["source_id"], row["relative_path"]))
    return universe, candidates, {
        "roots": root_records,
        "root_count_declared": len(sources),
        "root_count_reached": sum(1 for row in root_records if row.get("exists")),
        "file_universe_count": len(universe),
        "file_candidate_count": len(candidates),
        "warnings": warnings,
        "max_content_bytes": max_content_bytes,
        "global_excludes": sorted(global_excludes),
    }


def _redacted_excerpt(text: str, limit: int = 500) -> str:
    normalized = re.sub(r"\s+", " ", text).strip()
    return SECRET_RE.sub("[REDACTED]", normalized[:limit])


def _has_table(connection: sqlite3.Connection, name: str) -> bool:
    row = connection.execute(
        "SELECT 1 FROM sqlite_master WHERE type IN ('table','view') AND name=?", (name,)
    ).fetchone()
    return row is not None


def _session_in_scope(cwd: str | None, git_root: str | None, roots: Sequence[Path]) -> bool:
    for raw in (cwd, git_root):
        if not raw:
            continue
        try:
            candidate = Path(raw).expanduser().resolve()
        except OSError:
            continue
        for root in roots:
            try:
                candidate.relative_to(root.expanduser().resolve())
                return True
            except ValueError:
                pass
    return False


def scan_session_database(
    database_path: Path,
    *,
    scope_roots: Sequence[Path],
    cutoff_message_id: int | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    database_path = database_path.expanduser().resolve()
    connection = sqlite3.connect(f"{database_path.as_uri()}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    try:
        connection.execute("BEGIN")
        maximum = int(connection.execute("SELECT COALESCE(MAX(id),0) FROM messages").fetchone()[0])
        cutoff = maximum if cutoff_message_id is None else min(int(cutoff_message_id), maximum)
        session_rows = connection.execute(
            "SELECT id, source, started_at, cwd, git_repo_root, title FROM sessions"
        ).fetchall()
        scoped_sessions = {
            str(row["id"])
            for row in session_rows
            if _session_in_scope(row["cwd"], row["git_repo_root"], scope_roots)
        }
        universe: list[dict[str, Any]] = []
        candidates: list[dict[str, Any]] = []
        query = (
            "SELECT id, session_id, role, content, tool_calls, tool_name, timestamp, active "
            "FROM messages WHERE id <= ? ORDER BY id"
        )
        for row in connection.execute(query, (cutoff,)):
            message_id = int(row["id"])
            content = row["content"] or ""
            tool_calls = row["tool_calls"] or ""
            tool_name = row["tool_name"] or ""
            combined = f"{content}\n{tool_calls}\n{tool_name}"
            rooted = str(row["session_id"]) in scoped_sessions
            learnability = bool(LEARNABILITY_RE.search(combined))
            role_signal = bool(ROLE_CONTENT_RE.search(combined))
            candidate = (rooted and role_signal) or (learnability and role_signal)
            universe.append(
                {
                    "universe_id": f"session-message:{message_id}",
                    "message_id": message_id,
                    "session_id": str(row["session_id"]),
                    "role": str(row["role"]),
                    "timestamp": float(row["timestamp"]),
                    "timestamp_utc": iso_from_timestamp(float(row["timestamp"])),
                    "rooted_in_scope": rooted,
                    "learnability_fingerprint": learnability,
                    "role_fingerprint": role_signal,
                    "candidate": candidate,
                }
            )
            if not candidate:
                continue
            content_bytes = content.encode("utf-8", "surrogatepass")
            payload = {
                "content": content,
                "role": row["role"],
                "tool_calls": tool_calls,
                "tool_name": tool_name,
            }
            payload_bytes = canonical_json(payload).encode("utf-8")
            pseudo_path = Path(f"message-{message_id}.txt")
            candidates.append(
                {
                    "candidate_id": f"candidate:session:{row['session_id']}:{message_id}",
                    "universe_id": f"session-message:{message_id}",
                    "store": "session",
                    "source_id": "hermes-state-db",
                    "session_id": str(row["session_id"]),
                    "message_id": message_id,
                    "role": str(row["role"]),
                    "primary_locator": f"{database_path}#messages.id={message_id}",
                    "bytes": len(payload_bytes),
                    "sha256": sha256_bytes(payload_bytes),
                    "payload_sha256": sha256_bytes(payload_bytes),
                    "content_bytes": len(content_bytes),
                    "content_sha256": sha256_bytes(content_bytes),
                    "timestamp_utc": iso_from_timestamp(float(row["timestamp"])),
                    "git_state": "not-applicable",
                    "artifact_classes": artifact_classes(pseudo_path, combined),
                    "candidate_reasons": [
                        "session rooted in declared scope" if rooted else "cross-session learnability fingerprint",
                        "artifact-role content fingerprint",
                    ],
                    "relevant": True,
                    "status_values": [match.group(1).strip() for match in STATUS_LINE_RE.finditer(content[:100000])],
                    "excerpt_redacted": _redacted_excerpt(content),
                    "aliases": [],
                }
            )
        total_sessions = int(connection.execute("SELECT COUNT(*) FROM sessions").fetchone()[0])
        total_messages = int(connection.execute("SELECT COUNT(*) FROM messages").fetchone()[0])
        connection.rollback()
    finally:
        connection.close()
    return universe, candidates, {
        "database_path": str(database_path),
        "database_bytes": database_path.stat().st_size,
        "cutoff_message_id": cutoff,
        "maximum_message_id_observed": maximum,
        "total_session_count": total_sessions,
        "scoped_session_count": len(scoped_sessions),
        "total_message_count": total_messages,
        "message_universe_count_at_cut": len(universe),
        "session_candidate_count": len(candidates),
        "selection_rule": "all messages at or below cut; candidate when artifact-role fingerprint and either scoped cwd/git root or learnability fingerprint",
    }


def _status_disposition(status_values: Iterable[str]) -> tuple[str | None, str | None]:
    joined = " | ".join(status_values).upper()
    for disposition, tokens in (
        ("active", ACTIVE_TOKENS),
        ("invalid", INVALID_TOKENS),
        ("blocked", BLOCKED_TOKENS),
        ("superseded", SUPERSEDED_TOKENS),
    ):
        token = next((item for item in tokens if item in joined), None)
        if token:
            return disposition, f"explicit status token {token!r}"
    return None, None


def assign_dispositions(rows: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    output = [dict(row) for row in rows]
    digest_groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in output:
        digest = row.get("sha256")
        if digest:
            digest_groups[str(digest)].append(row)
    canonical_by_digest: dict[str, str] = {}
    for digest, group in digest_groups.items():
        if len(group) < 2:
            continue
        canonical = sorted(
            group,
            key=lambda row: (
                0 if row.get("git_state") == "tracked" else 1,
                0 if row.get("store") == "file" else 1,
                str(row.get("source_id", "")),
                str(row.get("primary_locator", "")),
            ),
        )[0]
        canonical_by_digest[digest] = str(canonical["candidate_id"])

    for row in output:
        row["duplicate_of"] = None
        if not row.get("relevant", True):
            row["disposition"] = "excluded"
            row["disposition_reason"] = "broad denominator candidate is not learnability-relevant"
            continue
        digest = row.get("sha256")
        canonical = canonical_by_digest.get(str(digest)) if digest else None
        if canonical and canonical != row["candidate_id"]:
            row["disposition"] = "duplicate"
            row["duplicate_of"] = canonical
            row["disposition_reason"] = "byte-identical alias of canonical candidate"
            continue
        disposition, reason = _status_disposition(row.get("status_values", []))
        if disposition:
            row["disposition"] = disposition
            row["disposition_reason"] = reason
        else:
            row["disposition"] = "included"
            row["disposition_reason"] = "within declared learnability prior-work candidate scope"
    return output


def merge_candidate_parts(parts: Sequence[Sequence[dict[str, Any]]]) -> list[dict[str, Any]]:
    """Merge non-overlapping scanner parts and recompute cross-part aliases."""
    merged: list[dict[str, Any]] = []
    seen: set[str] = set()
    for part in parts:
        for source_row in part:
            row = dict(source_row)
            candidate_id = str(row.get("candidate_id", ""))
            if not candidate_id:
                raise ValueError("candidate part row missing candidate_id")
            if candidate_id in seen:
                raise ValueError(f"candidate_id appears in more than one part: {candidate_id}")
            seen.add(candidate_id)
            for field in ("disposition", "disposition_reason", "duplicate_of"):
                row.pop(field, None)
            merged.append(row)
    classified = assign_dispositions(merged)
    evidence_groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in classified:
        digest = row.get("sha256")
        if row.get("store") == "session" and int(row.get("content_bytes", 0)) > 0:
            digest = row.get("content_sha256")
        if isinstance(digest, str) and re.fullmatch(r"[0-9a-f]{64}", digest):
            evidence_groups[digest].append(row)
    for group in evidence_groups.values():
        if len(group) < 2:
            continue
        canonical = min(
            group,
            key=lambda row: (
                0 if row.get("git_state") == "tracked" else 1,
                0 if row.get("store") == "file" else 1,
                str(row.get("source_id", "")),
                str(row.get("primary_locator", "")),
            ),
        )
        for row in group:
            if row["candidate_id"] == canonical["candidate_id"]:
                continue
            if row.get("store") == "session" or canonical.get("store") == "session":
                row["disposition"] = "duplicate"
                row["duplicate_of"] = canonical["candidate_id"]
                row["duplicate_basis"] = "nonempty content SHA-256"
                row["disposition_reason"] = "message content is an exact-byte alias of canonical evidence"
    return classified


def derive_proposal_map(candidates: Sequence[dict[str, Any]]) -> list[dict[str, Any]]:
    """Map every in-scope plan, protocol, or active-run candidate exactly once.

    The default mapping is intentionally conservative.  High-signal integration
    may replace the generated classification or unknown, but may not omit a row.
    """
    rows: list[dict[str, Any]] = []
    for candidate in candidates:
        classes = {str(value) for value in candidate.get("artifact_classes", [])}
        disposition = str(candidate.get("disposition", ""))
        if disposition in {"excluded", "duplicate"}:
            continue
        if not classes.intersection({"plan", "protocol", "plan_or_protocol", "active_run"}):
            continue

        statuses = " | ".join(str(value) for value in candidate.get("status_values", [])).upper()
        if disposition == "active" or "active_run" in classes:
            classification = "active"
            default_unknown = (
                "Whether the active run reaches its sealed endpoint without changing its "
                "candidate unit, intervention, comparator, or evaluator."
            )
        elif disposition in {"invalid", "blocked", "superseded"}:
            classification = "invalidated"
            default_unknown = (
                "Whether a newly sealed, corrected identity can answer the original question; "
                "this blocked, invalid, or superseded identity cannot."
            )
        elif any(token in statuses for token in ("COMPLETE", "CONFIRMED", "SUPPORTED", "PASS")):
            classification = "already answered"
            default_unknown = (
                "None under the recorded estimand; any rerun must name a different learner, "
                "candidate unit, intervention, comparator, endpoint, or robustness axis."
            )
        elif classes.intersection({"result", "status", "verdict"}):
            classification = "partially answered"
            default_unknown = (
                "Which claim remains unresolved after the bounded result recorded by this "
                "plan or protocol."
            )
        else:
            classification = "unanswered"
            default_unknown = (
                "Whether the intervention specified by this plan changes its named endpoint "
                "under the stated learner, comparator, budget, and evaluator."
            )

        question = str(
            candidate.get("exact_incremental_unknown")
            or candidate.get("incremental_unknown")
            or candidate.get("scientific_question")
            or default_unknown
        ).strip()
        candidate_id = str(candidate["candidate_id"])
        rows.append(
            {
                "proposal_id": f"proposal:{sha256_bytes(candidate_id.encode('utf-8'))[:24]}",
                "candidate_id": candidate_id,
                "primary_locator": candidate.get("primary_locator"),
                "classification": classification,
                "exact_incremental_unknown": question,
                "mapping_basis": "fail-closed derivation from candidate disposition, artifact classes, and explicit status",
            }
        )
    return sorted(rows, key=lambda row: (str(row["primary_locator"]), str(row["proposal_id"])))


def verify_bundle(
    candidates: Sequence[dict[str, Any]],
    proposals: Sequence[dict[str, Any]],
    chronology: Sequence[dict[str, Any]],
    coverage: dict[str, Any],
) -> dict[str, Any]:
    candidate_ids: set[str] = set()
    for index, row in enumerate(candidates):
        candidate_id = str(row.get("candidate_id", ""))
        if not candidate_id:
            raise ValueError(f"candidate {index} missing candidate_id")
        if candidate_id in candidate_ids:
            raise ValueError(f"duplicate candidate_id: {candidate_id}")
        candidate_ids.add(candidate_id)
        disposition = row.get("disposition")
        if disposition not in ALLOWED_DISPOSITIONS:
            raise ValueError(f"candidate {candidate_id} has invalid disposition {disposition!r}")
        if not str(row.get("disposition_reason", "")).strip():
            raise ValueError(f"candidate {candidate_id} missing disposition reason")
        if not str(row.get("primary_locator", "")).strip():
            raise ValueError(f"candidate {candidate_id} missing primary locator")
        if not isinstance(row.get("bytes"), int) or row["bytes"] < 0:
            raise ValueError(f"candidate {candidate_id} missing primary bytes length")
        digest = row.get("sha256")
        digest_valid = isinstance(digest, str) and bool(re.fullmatch(r"[0-9a-f]{64}", digest))
        unavailable_payload = (
            row.get("disposition") == "blocked"
            and row.get("primary_bytes_status") == "unavailable"
            and bool(str(row.get("primary_bytes_unavailable_reason", "")).strip())
        )
        if not digest_valid and not unavailable_payload:
            raise ValueError(f"candidate {candidate_id} missing valid sha256")

    proposal_ids: set[str] = set()
    proposal_candidate_counts: Counter[str] = Counter()
    for index, row in enumerate(proposals):
        proposal_id = str(row.get("proposal_id", ""))
        if not proposal_id:
            raise ValueError(f"proposal {index} missing proposal_id")
        if proposal_id in proposal_ids:
            raise ValueError(f"duplicate proposal_id: {proposal_id}")
        proposal_ids.add(proposal_id)
        classification = row.get("classification")
        if classification not in ALLOWED_PROPOSAL_CLASSIFICATIONS:
            raise ValueError(f"proposal {proposal_id} has invalid classification {classification!r}")
        if not str(row.get("exact_incremental_unknown", "")).strip():
            raise ValueError(f"proposal {proposal_id} missing incremental unknown")
        candidate_id = row.get("candidate_id")
        if candidate_id is not None:
            candidate_id = str(candidate_id)
            if candidate_id not in candidate_ids:
                raise ValueError(f"proposal {proposal_id} references unknown candidate {candidate_id}")
            proposal_candidate_counts[candidate_id] += 1

    required_proposal_candidates = {
        str(row["candidate_id"])
        for row in candidates
        if row.get("disposition") not in {"excluded", "duplicate"}
        and set(str(value) for value in row.get("artifact_classes", [])).intersection(
            {"plan", "protocol", "plan_or_protocol", "active_run"}
        )
    }
    missing_proposals = sorted(required_proposal_candidates - proposal_candidate_counts.keys())
    multiply_mapped = sorted(
        candidate_id
        for candidate_id, count in proposal_candidate_counts.items()
        if candidate_id in required_proposal_candidates and count != 1
    )
    if missing_proposals:
        raise ValueError(f"proposal map omits {len(missing_proposals)} required candidates")
    if multiply_mapped:
        raise ValueError(f"proposal map multiply maps {len(multiply_mapped)} candidates")

    chronology_ids: set[str] = set()
    for index, row in enumerate(chronology):
        chronology_id = str(row.get("chronology_id", ""))
        if not chronology_id:
            raise ValueError(f"chronology {index} missing chronology_id")
        if chronology_id in chronology_ids:
            raise ValueError(f"duplicate chronology_id: {chronology_id}")
        chronology_ids.add(chronology_id)

    disposition_counts = Counter(str(row["disposition"]) for row in candidates)
    report = {
        "candidate_count": len(candidates),
        "classified_count": len(candidates),
        "unclassified_count": 0,
        "proposal_count": len(proposals),
        "chronology_count": len(chronology),
        "disposition_counts": dict(sorted(disposition_counts.items())),
        "allowed_dispositions": sorted(ALLOWED_DISPOSITIONS),
        "allowed_proposal_classifications": sorted(ALLOWED_PROPOSAL_CLASSIFICATIONS),
    }
    expected = coverage.get("candidate_count")
    if expected is not None and int(expected) != len(candidates):
        raise ValueError(
            f"coverage candidate_count {expected} does not match registry {len(candidates)}"
        )
    return report


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n")


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--vault", type=Path, required=True)
    parser.add_argument("--session-db", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--session-cutoff", type=int)
    parser.add_argument(
        "--phase",
        choices=("all", "files", "sessions"),
        default="all",
        help="Run the full scan or one independently resumable phase.",
    )
    parser.add_argument(
        "--source-id",
        action="append",
        default=[],
        help="For the files phase, restrict scanning to this configured source ID.",
    )
    parser.add_argument(
        "--only-vault",
        action="store_true",
        help="For the files phase, scan only the curated vault.",
    )
    parser.add_argument(
        "--omit-vault",
        action="store_true",
        help="For the files phase, omit the curated vault.",
    )
    arguments = parser.parse_args()
    config = json.loads(arguments.config.read_text(encoding="utf-8"))
    output = arguments.output.resolve()
    output.mkdir(parents=True, exist_ok=True)

    file_candidates: list[dict[str, Any]] = []
    file_coverage: dict[str, Any] | None = None
    session_candidates: list[dict[str, Any]] = []
    session_coverage: dict[str, Any] | None = None

    if arguments.phase in {"all", "files"}:
        if arguments.only_vault and arguments.source_id:
            parser.error("--only-vault and --source-id are mutually exclusive")
        if arguments.only_vault and arguments.omit_vault:
            parser.error("--only-vault and --omit-vault are mutually exclusive")
        selected_config = config
        selected_vault: Path | None = arguments.vault
        if arguments.only_vault:
            selected_config = {**config, "sources": []}
        elif arguments.source_id:
            requested = set(arguments.source_id)
            known = {str(source["id"]) for source in config["sources"]}
            unknown = sorted(requested - known)
            if unknown:
                parser.error(f"unknown --source-id values: {', '.join(unknown)}")
            selected_config = {
                **config,
                "sources": [
                    source
                    for source in config["sources"]
                    if str(source["id"]) in requested
                ],
            }
            selected_vault = None
        if arguments.omit_vault:
            selected_vault = None
        universe, file_candidates, file_coverage = scan_file_sources(
            selected_config, selected_vault
        )
        file_candidates = assign_dispositions(file_candidates)
        file_proposals = derive_proposal_map(file_candidates)
        write_jsonl(output / "file-universe.jsonl", universe)
        write_jsonl(output / "candidates.files.jsonl", file_candidates)
        file_bundle = {
            "schema_version": "learnability-recall-files-v1",
            "file": file_coverage,
            "candidate_count": len(file_candidates),
            "verification": verify_bundle(
                file_candidates,
                file_proposals,
                [],
                {"candidate_count": len(file_candidates)},
            ),
        }
        (output / "coverage.files.json").write_text(
            json.dumps(file_bundle, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )

    if arguments.phase in {"all", "sessions"}:
        roots = [Path(str(source["path"])) for source in config["sources"]] + [
            arguments.vault
        ]
        session_universe, session_candidates, session_coverage = scan_session_database(
            arguments.session_db,
            scope_roots=roots,
            cutoff_message_id=arguments.session_cutoff,
        )
        session_candidates = assign_dispositions(session_candidates)
        session_proposals = derive_proposal_map(session_candidates)
        write_jsonl(output / "session-message-universe.jsonl", session_universe)
        write_jsonl(output / "candidates.sessions.jsonl", session_candidates)
        session_bundle = {
            "schema_version": "learnability-recall-sessions-v1",
            "sessions": session_coverage,
            "candidate_count": len(session_candidates),
            "verification": verify_bundle(
                session_candidates,
                session_proposals,
                [],
                {"candidate_count": len(session_candidates)},
            ),
        }
        (output / "coverage.sessions.json").write_text(
            json.dumps(session_bundle, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )

    candidates = assign_dispositions([*file_candidates, *session_candidates])
    proposals = derive_proposal_map(candidates)
    verification = verify_bundle(
        candidates, proposals, [], {"candidate_count": len(candidates)}
    )
    print(
        json.dumps(
            {
                "output": str(output),
                "phase": arguments.phase,
                "file_coverage": file_coverage,
                "session_coverage": session_coverage,
                **verification,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
