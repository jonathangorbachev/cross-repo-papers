#!/usr/bin/env python3
"""Verify that every local file:// link in vault Markdown resolves."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlparse

FILE_LINK_RE = re.compile(r"file://[^)\s]+")
SKIP_PARTS = {".cache", ".git", "__pycache__"}


def extract_file_links(text: str) -> list[str]:
    return FILE_LINK_RE.findall(text)


def _uri_target(uri: str) -> Path:
    parsed = urlparse(uri)
    path = unquote(parsed.path)
    if parsed.netloc and parsed.netloc not in {"", "localhost"}:
        path = f"//{parsed.netloc}{path}"
    return Path(path)


def validate_file_links(vault: Path) -> dict[str, object]:
    vault = vault.expanduser().resolve()
    markdown_files = 0
    file_links = 0
    missing: list[dict[str, str]] = []
    for note in sorted(vault.rglob("*.md")):
        relative_parts = note.relative_to(vault).parts
        if any(part in SKIP_PARTS for part in relative_parts):
            continue
        markdown_files += 1
        text = note.read_text(encoding="utf-8")
        for uri in extract_file_links(text):
            file_links += 1
            target = _uri_target(uri)
            if not target.exists():
                missing.append(
                    {
                        "note": str(note),
                        "uri": uri,
                        "target": str(target),
                    }
                )
    return {
        "vault": str(vault),
        "markdown_files": markdown_files,
        "file_links": file_links,
        "missing_count": len(missing),
        "missing": missing,
        "ok": not missing,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault", type=Path, default=Path.cwd())
    args = parser.parse_args()
    report = validate_file_links(args.vault)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
