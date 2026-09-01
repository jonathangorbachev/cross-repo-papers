import tempfile
import unittest
from pathlib import Path

from scripts.verify_vault import extract_file_links, validate_file_links


class VerifyVaultTests(unittest.TestCase):
    def test_extracts_file_uri_without_trailing_markdown_delimiter(self):
        links = extract_file_links("[source](file:///tmp/paper%20one.md) and text")
        self.assertEqual(links, ["file:///tmp/paper%20one.md"])

    def test_reports_only_missing_file_links(self):
        with tempfile.TemporaryDirectory() as temporary:
            vault = Path(temporary)
            existing = vault / "source.md"
            existing.write_text("# Source\n", encoding="utf-8")
            note = vault / "note.md"
            note.write_text(
                f"[ok]({existing.as_uri()})\n[missing]({(vault / 'missing.md').as_uri()})\n",
                encoding="utf-8",
            )
            report = validate_file_links(vault)
            self.assertEqual(report["markdown_files"], 2)
            self.assertEqual(report["file_links"], 2)
            self.assertEqual(len(report["missing"]), 1)
            self.assertEqual(report["missing"][0]["note"], str(note.resolve()))
            self.assertTrue(report["missing"][0]["target"].endswith("missing.md"))


if __name__ == "__main__":
    unittest.main()
