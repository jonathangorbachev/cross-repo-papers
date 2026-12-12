import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.curated_snapshot import build_curated_snapshot, write_curated_snapshot


class CuratedSnapshotTests(unittest.TestCase):
    def _initialize_git_vault(self, vault: Path) -> str:
        (vault / "generated").mkdir(parents=True)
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
        return subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=vault, check=True, capture_output=True, text=True
        ).stdout.strip()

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
            (vault / ".pytest_cache").mkdir()
            (vault / ".pytest_cache" / "README.md").write_text(
                "# Pytest cache\n", encoding="utf-8"
            )
            (vault / "notes" / ".tool-cache").mkdir(parents=True)
            (vault / "notes" / ".tool-cache" / "README.md").write_text(
                "# Tool cache\n", encoding="utf-8"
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

    def test_external_markdown_symlink_is_excluded(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            vault = base / "vault"
            vault.mkdir()
            (vault / "generated").mkdir()
            (vault / "generated" / "source-summary.json").write_text(
                json.dumps({"corpus_snapshot_id": "corpus-test", "source_revisions": {}}),
                encoding="utf-8",
            )
            outside = base / "outside.md"
            outside.write_text("# Outside\n", encoding="utf-8")
            (vault / "linked.md").symlink_to(outside)

            snapshot = build_curated_snapshot(vault)

            self.assertNotIn("linked.md", [item["path"] for item in snapshot["files"]])

    def test_dirty_curated_markdown_is_not_git_bound(self):
        with tempfile.TemporaryDirectory() as directory:
            vault = Path(directory)
            self._initialize_git_vault(vault)
            (vault / "README.md").write_text("# Dirty\n", encoding="utf-8")

            snapshot = build_curated_snapshot(vault)

            self.assertIsNone(snapshot["git_commit"])
            self.assertEqual(snapshot["status"], "content-addressed-uncommitted")

    def test_untracked_curated_markdown_is_not_git_bound(self):
        with tempfile.TemporaryDirectory() as directory:
            vault = Path(directory)
            self._initialize_git_vault(vault)
            (vault / "NEW.md").write_text("# New\n", encoding="utf-8")

            snapshot = build_curated_snapshot(vault)

            self.assertIsNone(snapshot["git_commit"])
            self.assertEqual(snapshot["status"], "content-addressed-uncommitted")


if __name__ == "__main__":
    unittest.main()
