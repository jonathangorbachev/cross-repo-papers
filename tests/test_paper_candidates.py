import sqlite3
import tempfile
import unittest
from pathlib import Path

from scripts.corpus import assign_duplicate_representatives, build_sqlite_index, scan_sources
from scripts.paper_candidates import build_candidates, extract_identifiers, load_fts_documents, make_summary


class PaperCandidateTests(unittest.TestCase):
    def test_arxiv_versions_collapse_and_doi_punctuation_is_trimmed(self):
        text = (
            "See https://arxiv.org/abs/2401.12345v2 and arXiv:2401.12345. "
            "Published as https://doi.org/10.1000/xyz-123)."
        )
        found = extract_identifiers(text)
        self.assertEqual(found["arxiv:2401.12345"], 2)
        self.assertEqual(found["doi:10.1000/xyz-123"], 1)

    def test_old_style_arxiv_identifier_is_supported(self):
        found = extract_identifiers("arXiv:hep-th/9901001v3")
        self.assertEqual(found, {"arxiv:hep-th/9901001": 1})

    def test_doi_bibtex_quoted_plain_and_near_match_forms(self):
        text = (
            "doi = {10.1000/bib-123}\n"
            "DOI = \"10.2000/quoted.456\"\n"
            "Plain 10.3000/plain_789 appears here.\n"
            "Reject x10.4000/not-a-boundary."
        )
        found = extract_identifiers(text)
        self.assertEqual(found["doi:10.1000/bib-123"], 1)
        self.assertEqual(found["doi:10.2000/quoted.456"], 1)
        self.assertEqual(found["doi:10.3000/plain_789"], 1)
        self.assertNotIn("doi:10.4000/not-a-boundary", found)

    def test_candidates_merge_source_mentions_without_counting_files_as_studies(self):
        docs = [
            {
                "root_id": "repo-a",
                "path": "/repo-a/lit.md",
                "body": "https://arxiv.org/abs/2401.12345",
            },
            {
                "root_id": "repo-b",
                "path": "/repo-b/copy.md",
                "body": "arXiv:2401.12345 and arXiv:2401.12345v2",
            },
        ]
        candidates = build_candidates(docs)
        self.assertEqual(len(candidates), 1)
        item = candidates[0]
        self.assertEqual(item["paper_key"], "arxiv:2401.12345")
        self.assertEqual(item["mention_count"], 3)
        self.assertEqual(item["content_document_count"], 2)
        self.assertEqual(item["source_count"], 2)
        self.assertEqual(item["root_ids"], ["repo-a", "repo-b"])
        self.assertEqual(item["status"], "identifier-candidate-unverified")
        summary = make_summary(candidates, corpus_snapshot_id="corpus-test")
        self.assertEqual(summary["corpus_snapshot_id"], "corpus-test")
        self.assertEqual(summary["top_candidates"][0]["content_document_count"], 2)
        self.assertEqual(summary["top_candidates"][0]["alias_path_count"], 2)

    def test_loads_documents_from_the_corpus_fts_schema(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            root_a = base / "repo-a"
            root_b = base / "repo-b"
            root_a.mkdir()
            root_b.mkdir()
            text = "# Paper\n\ndoi = {10.1000/alias-test}\n"
            (root_a / "paper.md").write_text(text, encoding="utf-8")
            (root_b / "copy.md").write_text(text, encoding="utf-8")
            config = {
                "version": 1,
                "scan": {"max_content_bytes": 100_000, "exclude_directories": []},
                "sources": [
                    {"id": "repo-a", "path": str(root_a), "family": "test"},
                    {"id": "repo-b", "path": str(root_b), "family": "test"},
                ],
            }
            records, _ = scan_sources(config)
            assign_duplicate_representatives(records)
            database = base / "corpus.sqlite"
            build_sqlite_index(records, database)

            documents = load_fts_documents(database)
            self.assertEqual(len(documents), 1)
            self.assertEqual(
                documents[0]["source_paths"],
                sorted([str((root_a / "paper.md").resolve()), str((root_b / "copy.md").resolve())]),
            )
            self.assertEqual(documents[0]["root_ids"], ["repo-a", "repo-b"])
            candidate = build_candidates(documents)[0]
            self.assertEqual(candidate["source_count"], 2)
            self.assertEqual(candidate["content_document_count"], 1)
            self.assertEqual(candidate["root_ids"], ["repo-a", "repo-b"])

    def test_loading_missing_database_does_not_create_it(self):
        with tempfile.TemporaryDirectory() as temporary:
            missing = Path(temporary) / "missing.sqlite"
            with self.assertRaises(FileNotFoundError):
                load_fts_documents(missing)
            self.assertFalse(missing.exists())


if __name__ == "__main__":
    unittest.main()
