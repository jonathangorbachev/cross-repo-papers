#!/usr/bin/env python3
"""Extract DOI/arXiv identity candidates from the local FTS corpus.

This is deliberately not a paper parser and never marks an identifier as a
verified study. It provides a deterministic first deduplication key for later
curation against original papers.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sqlite3
from typing import Any, Iterable

ARXIV_RE = re.compile(
    r"(?:arxiv\.org/(?:abs|pdf)/|arxiv\s*:\s*)"
    r"(?P<identifier>\d{4}\.\d{4,5}(?:v\d+)?|[a-z][a-z0-9.-]*/\d{7}(?:v\d+)?)",
    re.IGNORECASE,
)
DOI_RE = re.compile(
    r"(?<![a-z0-9])(?P<identifier>10\.\d{4,9}/[-._;()/:a-z0-9]+)",
    re.IGNORECASE,
)


def _trim_identifier(value: str) -> str:
    value = value.strip()
    value = value.rstrip(".,;:!?\"'")
    pairs = (("(", ")"), ("[", "]"), ("{", "}"))
    changed = True
    while value and changed:
        changed = False
        for opening, closing in pairs:
            if value.endswith(closing) and value.count(closing) > value.count(opening):
                value = value[:-1]
                changed = True
    return value


def _normalize_arxiv(value: str) -> str:
    value = _trim_identifier(value).lower()
    return re.sub(r"v\d+$", "", value)


def _normalize_doi(value: str) -> str:
    return _trim_identifier(value).lower()


def extract_identifiers(text: str) -> dict[str, int]:
    """Return normalized identifier keys and mention counts from one document."""
    found: Counter[str] = Counter()
    for match in ARXIV_RE.finditer(text):
        identifier = _normalize_arxiv(match.group("identifier"))
        if identifier:
            found[f"arxiv:{identifier}"] += 1
    for match in DOI_RE.finditer(text):
        identifier = _normalize_doi(match.group("identifier"))
        if identifier:
            found[f"doi:{identifier}"] += 1
    return dict(found)


def build_candidates(documents: Iterable[dict[str, str]]) -> list[dict[str, Any]]:
    """Merge identifier mentions while retaining every distinct source path."""
    grouped: dict[str, dict[str, Any]] = {}
    for document in documents:
        root_id = str(document["root_id"])
        path = str(document["path"])
        body = str(document.get("body", ""))
        for paper_key, count in extract_identifiers(body).items():
            item = grouped.setdefault(
                paper_key,
                {
                    "paper_key": paper_key,
                    "identifier_type": paper_key.split(":", 1)[0],
                    "identifier": paper_key.split(":", 1)[1],
                    "status": "identifier-candidate-unverified",
                    "mention_count": 0,
                    "content_document_count": 0,
                    "source_paths": set(),
                    "root_ids": set(),
                },
            )
            item["mention_count"] += count
            item["content_document_count"] += 1
            item["source_paths"].update(str(value) for value in document.get("source_paths", [path]))
            item["root_ids"].update(str(value) for value in document.get("root_ids", [root_id]))

    candidates: list[dict[str, Any]] = []
    for item in grouped.values():
        source_paths = sorted(item["source_paths"])
        root_ids = sorted(item["root_ids"])
        candidates.append(
            {
                "paper_key": item["paper_key"],
                "identifier_type": item["identifier_type"],
                "identifier": item["identifier"],
                "status": item["status"],
                "mention_count": int(item["mention_count"]),
                "content_document_count": int(item["content_document_count"]),
                "source_count": len(source_paths),
                "source_paths": source_paths,
                "root_ids": root_ids,
            }
        )
    return sorted(candidates, key=lambda item: item["paper_key"])


def load_fts_documents(database: Path) -> list[dict[str, Any]]:
    database = database.expanduser().resolve()
    if not database.is_file():
        raise FileNotFoundError(f"missing SQLite database: {database}")
    grouped: dict[int, dict[str, Any]] = {}
    with sqlite3.connect(f"{database.as_uri()}?mode=ro", uri=True) as connection:
        rows = connection.execute(
            """SELECT f.rowid, f.root_id, f.absolute_path, f.body,
                      alias.root_id, alias.absolute_path
               FROM documents_fts AS f
               JOIN documents AS representative ON representative.id = f.rowid
               JOIN documents AS alias ON alias.sha256 = representative.sha256
               ORDER BY f.rowid, alias.root_id, alias.absolute_path"""
        ).fetchall()
    for rowid, root_id, path, body, alias_root_id, alias_path in rows:
        item = grouped.setdefault(
            int(rowid),
            {
                "root_id": str(root_id),
                "path": str(path),
                "body": str(body),
                "source_paths": [],
                "root_ids": [],
            },
        )
        item["source_paths"].append(str(alias_path))
        if str(alias_root_id) not in item["root_ids"]:
            item["root_ids"].append(str(alias_root_id))
    return list(grouped.values())


def write_jsonl(path: Path, candidates: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        for item in candidates:
            handle.write(json.dumps(item, sort_keys=True, ensure_ascii=False) + "\n")
    temporary.replace(path)


def make_summary(
    candidates: list[dict[str, Any]],
    corpus_snapshot_id: str | None = None,
) -> dict[str, Any]:
    type_counts = Counter(item["identifier_type"] for item in candidates)
    root_counts: Counter[str] = Counter()
    for item in candidates:
        root_counts.update(item["root_ids"])
    top = sorted(
        candidates,
        key=lambda item: (
            -item["content_document_count"],
            -item["mention_count"],
            -item["source_count"],
            item["paper_key"],
        ),
    )[:100]
    return {
        "status": "identifier-candidates-unverified",
        "corpus_snapshot_id": corpus_snapshot_id,
        "unique_identifier_candidates": len(candidates),
        "identifier_type_counts": dict(sorted(type_counts.items())),
        "candidate_presence_by_root": dict(sorted(root_counts.items())),
        "top_candidates": [
            {
                "paper_key": item["paper_key"],
                "mention_count": item["mention_count"],
                "content_document_count": item["content_document_count"],
                "alias_path_count": item["source_count"],
                "root_ids": item["root_ids"],
                "example_source": item["source_paths"][0],
            }
            for item in top
        ],
    }


def write_markdown(path: Path, summary: dict[str, Any]) -> None:
    lines = [
        "---",
        "type: generated-registry",
        "tags: [generated, literature, identifiers]",
        f"corpus_snapshot_id: {summary.get('corpus_snapshot_id')}",
        f"candidate_snapshot_id: {summary.get('candidate_snapshot_id')}",
        "---",
        "",
        "# External Identifier Registry",
        "",
        "## Decision",
        "",
        "These are DOI/arXiv strings found in byte-deduplicated source documents. They are paper identity candidates, not verified papers, empirical claims, or independent studies.",
        "",
        "## Measured candidates",
        "",
        f"- Corpus snapshot: [[Corpus Snapshot Receipt|`{summary.get('corpus_snapshot_id')}`]]",
        f"- Candidate snapshot: `{summary.get('candidate_snapshot_id')}`",
        f"- Unique identifier candidates: {summary['unique_identifier_candidates']:,}",
    ]
    for identifier_type, count in summary["identifier_type_counts"].items():
        lines.append(f"- {identifier_type}: {count:,}")
    lines.extend(
        [
            "",
            "## Most widely repeated identifiers",
            "",
            "| Candidate | Unique content docs | Alias paths | Mentions | Source roots |",
            "|---|---:|---:|---:|---|",
        ]
    )
    for item in summary["top_candidates"][:50]:
        roots = ", ".join(item["root_ids"])
        lines.append(
            f"| `{item['paper_key']}` | {item['content_document_count']} | {item['alias_path_count']} | {item['mention_count']} | {roots} |"
        )
    lines.extend(
        [
            "",
            "## Limits",
            "",
            "- Identifiers can appear in first-party manuscripts, copied bibliographies, plans, or secondary notes.",
            "- Alias paths preserve provenance but do not add independent content documents or literature votes.",
            "- One paper can have both a DOI and arXiv ID; cross-identifier resolution is not yet performed.",
            "- Papers without DOI/arXiv strings are absent.",
            "- Verify metadata and quotations against the original paper before creating a canonical paper note.",
            "",
            "The full path-bearing ledger is `.cache/paper-candidates.jsonl`; the machine summary is `generated/paper-candidate-summary.json`.",
            "",
        ]
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=Path.cwd())
    args = parser.parse_args()
    vault = args.vault.expanduser().resolve()
    corpus_summary = json.loads(
        (vault / "generated" / "source-summary.json").read_text(encoding="utf-8")
    )
    documents = load_fts_documents(vault / ".cache" / "corpus.sqlite")
    candidates = build_candidates(documents)
    ledger_path = vault / ".cache" / "paper-candidates.jsonl"
    write_jsonl(ledger_path, candidates)
    ledger_sha256 = hashlib.sha256(ledger_path.read_bytes()).hexdigest()
    extractor_sha256 = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    summary = make_summary(candidates, corpus_summary["corpus_snapshot_id"])
    candidate_payload = {
        "corpus_snapshot_id": summary["corpus_snapshot_id"],
        "candidate_ledger_sha256": ledger_sha256,
        "extractor_sha256": extractor_sha256,
    }
    candidate_digest = hashlib.sha256(
        json.dumps(candidate_payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    summary.update(
        {
            **candidate_payload,
            "candidate_snapshot_id": f"candidates-{candidate_digest[:24]}",
            "generated_at_utc": datetime.now(timezone.utc).isoformat(),
            "candidate_ledger_path": str(ledger_path),
        }
    )
    summary_path = vault / "generated" / "paper-candidate-summary.json"
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    write_markdown(vault / "maps" / "External Identifier Registry.md", summary)
    print(json.dumps({
        "documents_scanned": len(documents),
        "unique_identifier_candidates": len(candidates),
        "summary": str(summary_path),
    }, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
