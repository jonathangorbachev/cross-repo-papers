import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.curated_snapshot import build_curated_snapshot, write_curated_snapshot


class CuratedSnapshotTests(unittest.TestCase):
    def test_snapshot_hashes_manual_notes_and_excludes_generated_derivatives(self):
        with tempfile.TemporaryDirectory() as temporary:
            vault = Path(temporary)
            (vault / "generated").mkdir()
            (vault / "maps").mkdir()
            (vault / "sources" / "repositories").mkdir(parents=True)
            (vault / "README.md").write_text("# Vault\n", encoding="utf-8")
            (vault / "maps" / "Manual.md").write_text("# Manual\n", encoding="utf-8")
            (vault / "maps" / "Generated.md").write_text(
                "---\ngenerated: true\n---\n# Generated\n", encoding="utf-8"
            )
            (vault / "sources" / "repositories" / "repo.md").write_text(
                "---\ngenerated: true\n---\n# Repo\n", encoding="utf-8"
            )
            (vault / "generated" / "source-summary.json").write_text(
                json.dumps(
                    {
                        "corpus_snapshot_id": "corpus-test",
                        "source_revisions": {"repo": {"head": "a" * 40}},
                    }
                ),
                encoding="utf-8",
            )

            first = build_curated_snapshot(vault)
            paths = [item["path"] for item in first["files"]]
            self.assertEqual(paths, ["README.md", "maps/Manual.md"])
            self.assertEqual(first["file_count"], 2)
            self.assertRegex(first["curated_snapshot_id"], r"^curated-[0-9a-f]{24}$")
            self.assertEqual(first["corpus_snapshot_id"], "corpus-test")
            self.assertEqual(first["git_commit"], None)

            output = write_curated_snapshot(vault)
            self.assertEqual(output, (vault / "generated" / "curated-snapshot.json").resolve())
            written = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(written["curated_snapshot_id"], first["curated_snapshot_id"])

            (vault / "maps" / "Manual.md").write_text("# Changed\n", encoding="utf-8")
            second = build_curated_snapshot(vault)
            self.assertNotEqual(first["curated_snapshot_id"], second["curated_snapshot_id"])

    def test_git_binding_uses_latest_curated_content_commit(self):
        with tempfile.TemporaryDirectory() as directory:
            vault = Path(directory)
            (vault / "generated").mkdir()
            (vault / "generated" / "source-summary.json").write_text(
                json.dumps(
                    {
                        "corpus_snapshot_id": "corpus-test",
                        "source_revisions": {"repo-a": {"head": "abc"}},
                    }
                ),
                encoding="utf-8",
            )
            (vault / "README.md").write_text("# Manual\n", encoding="utf-8")
            subprocess.run(["git", "init", "-q"], cwd=vault, check=True)
            subprocess.run(["git", "config", "user.name", "Test"], cwd=vault, check=True)
            subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=vault, check=True)
            subprocess.run(["git", "add", "README.md", "generated/source-summary.json"], cwd=vault, check=True)
            subprocess.run(["git", "commit", "-q", "-m", "curated content"], cwd=vault, check=True)
            content_commit = subprocess.run(
                ["git", "rev-parse", "HEAD"], cwd=vault, check=True, capture_output=True, text=True
            ).stdout.strip()

            first = build_curated_snapshot(vault)
            self.assertEqual(first["git_commit"], content_commit)
            write_curated_snapshot(vault)
            subprocess.run(["git", "add", "generated", "maps/Curated Snapshot Receipt.md"], cwd=vault, check=True)
            subprocess.run(["git", "commit", "-q", "-m", "snapshot receipt"], cwd=vault, check=True)

            second = build_curated_snapshot(vault)
            self.assertEqual(second["git_commit"], content_commit)
            self.assertEqual(second["curated_snapshot_id"], first["curated_snapshot_id"])


if __name__ == "__main__":
    unittest.main()
