import json
import sqlite3
import subprocess
import tempfile
import unittest
from contextlib import closing
from copy import deepcopy
from pathlib import Path

from scripts.corpus import (
    _corpus_snapshot_id,
    _sha256_file,
    assign_duplicate_representatives,
    build_corpus,
    build_sqlite_index,
    classify_path,
    git_metadata,
    scan_sources,
    search_index,
    verify_corpus,
    write_repository_notes,
)


class CorpusClassificationTests(unittest.TestCase):
    def test_classification_keeps_scientific_roles_separate(self):
        literature = classify_path(Path("foundations/lit.md"))
        theory = classify_path(Path("docs/theory/axiomatic-derivation.tex"))
        protocol = classify_path(Path("benchmarks/frozen_protocol.md"))
        evidence = classify_path(Path("artifacts/run_7/RESULT.json"))
        code = classify_path(Path("src/model.py"))

        self.assertEqual(literature["tier"], "knowledge")
        self.assertIn("literature-candidate", literature["signals"])
        self.assertIn("theory-candidate", theory["signals"])
        self.assertIn("protocol-or-plan", protocol["signals"])
        self.assertEqual(evidence["tier"], "evidence")
        self.assertIn("empirical-evidence-candidate", evidence["signals"])
        self.assertEqual(code["tier"], "implementation")

    def test_vendor_material_is_manifested_but_not_content_indexed(self):
        item = classify_path(Path("upstream/RoboTwin/README.md"))
        self.assertTrue(item["vendor"])
        self.assertFalse(item["content_indexable"])

    def test_synthetic_and_smoke_artifacts_are_explicitly_flagged(self):
        fake = classify_path(Path("artifacts/layer3_example/fake_report.md"))
        synthetic = classify_path(Path("artifacts/synthetic/result.json"))
        smoke = classify_path(Path("results/smoke_run/status.json"))

        self.assertIn("synthetic-or-fixture", fake["signals"])
        self.assertIn("synthetic-or-fixture", synthetic["signals"])
        self.assertIn("empirical-evidence-candidate", synthetic["signals"])
        self.assertIn("smoke-only", smoke["signals"])


class CorpusBuildTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.root_a = self.base / "repo-a"
        self.root_b = self.base / "repo-b"
        self.root_a.mkdir()
        self.root_b.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def _config(self):
        return {
            "version": 1,
            "scan": {
                "max_content_bytes": 1_000_000,
                "exclude_directories": [".git", ".venv", "__pycache__"],
            },
            "sources": [
                {"id": "repo-a", "path": str(self.root_a), "family": "test"},
                {"id": "repo-b", "path": str(self.root_b), "family": "test"},
            ],
        }

    def _build_test_vault(self):
        config_path = self.base / "sources.json"
        config_path.write_text(json.dumps(self._config()), encoding="utf-8")
        vault = self.base / "vault"
        build_corpus(config_path, vault)
        return vault

    def test_oversized_indexable_file_retains_coverage_reason(self):
        path = self.root_a / "papers" / "large.md"
        path.parent.mkdir()
        path.write_text("# Large\n" + "x" * 100, encoding="utf-8")
        config = self._config()
        config["scan"]["max_content_bytes"] = 20

        records, warnings = scan_sources(config)
        record = next(item for item in records if item["absolute_path"] == str(path.resolve()))

        self.assertEqual(record["content_status"], "excluded-size-limit")
        self.assertIn("content exceeds 20 bytes", record["content_skip_reason"])
        self.assertTrue(any("content exceeds 20 bytes" in warning for warning in warnings))

    def test_sparse_offline_placeholder_is_manifested_without_content_read(self):
        placeholder = self.root_a / "results" / "RESULT.json"
        placeholder.parent.mkdir()
        with placeholder.open("wb") as handle:
            handle.truncate(80_321)
        if getattr(placeholder.stat(), "st_blocks", 1) != 0:
            self.skipTest("filesystem does not expose block-zero sparse files")

        records, warnings = scan_sources(self._config())
        record = next(r for r in records if r["absolute_path"] == str(placeholder.resolve()))

        self.assertIsNone(record["body"])
        self.assertIsNone(record["sha256"])
        self.assertTrue(any("offline or sparse placeholder" in warning for warning in warnings))

    def test_git_metadata_records_revision_and_tracked_dirty_state(self):
        subprocess.run(["git", "init", "-q", str(self.root_a)], check=True)
        subprocess.run(["git", "-C", str(self.root_a), "config", "user.email", "test@example.invalid"], check=True)
        subprocess.run(["git", "-C", str(self.root_a), "config", "user.name", "Corpus Test"], check=True)
        tracked = self.root_a / "README.md"
        tracked.write_text("# Initial\n", encoding="utf-8")
        subprocess.run(["git", "-C", str(self.root_a), "add", "README.md"], check=True)
        subprocess.run(["git", "-C", str(self.root_a), "commit", "-q", "-m", "initial"], check=True)

        clean = git_metadata(self.root_a)
        self.assertTrue(clean["is_git"])
        self.assertEqual(len(clean["head"]), 40)
        self.assertFalse(clean["tracked_dirty"])

        tracked.write_text("# Changed\n", encoding="utf-8")
        dirty = git_metadata(self.root_a)
        self.assertTrue(dirty["tracked_dirty"])

    def test_identical_documents_get_one_retrieval_representative(self):
        text = "# Finding\n\nSelective replay improved held-out success.\n"
        (self.root_a / "paper.md").write_text(text, encoding="utf-8")
        (self.root_b / "copy.md").write_text(text, encoding="utf-8")

        records, warnings = scan_sources(self._config())
        self.assertEqual(warnings, [])
        assign_duplicate_representatives(records)

        docs = [r for r in records if r["sha256"]]
        self.assertEqual(len(docs), 2)
        self.assertEqual({d["sha256"] for d in docs}, {docs[0]["sha256"]})
        self.assertEqual(sum(bool(d["is_representative"]) for d in docs), 1)
        self.assertEqual({d["duplicate_count"] for d in docs}, {2})

    def test_active_source_beats_archival_copy_as_duplicate_representative(self):
        text = "# Canonical paper\n\nSame exact bytes.\n"
        (self.root_a / "previous").mkdir()
        (self.root_b / "papers").mkdir()
        archive = self.root_a / "previous" / "copy.md"
        active = self.root_b / "papers" / "original.md"
        archive.write_text(text, encoding="utf-8")
        active.write_text(text, encoding="utf-8")

        records, _ = scan_sources(self._config())
        assign_duplicate_representatives(records)
        representative = next(r for r in records if r["is_representative"])

        self.assertEqual(representative["absolute_path"], str(active.resolve()))

    def test_sqlite_search_returns_source_grounded_result_without_duplicate_vote(self):
        text = "# Replay result\n\nSelective replay improved held-out success by eight points.\n"
        (self.root_a / "paper.md").write_text(text, encoding="utf-8")
        (self.root_b / "copy.md").write_text(text, encoding="utf-8")
        records, _ = scan_sources(self._config())
        assign_duplicate_representatives(records)

        db = self.base / "corpus.sqlite"
        build_sqlite_index(records, db)
        hits = search_index(db, '"selective replay"', limit=10)

        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["duplicate_count"], 2)
        self.assertTrue(Path(hits[0]["absolute_path"]).exists())

    def test_search_missing_database_is_read_only(self):
        missing = self.base / "missing.sqlite"
        with self.assertRaises(FileNotFoundError):
            search_index(missing, "anything")
        self.assertFalse(missing.exists())

    def test_verify_detects_same_count_manifest_database_mismatch(self):
        (self.root_a / "README.md").write_text("# Repo A\n", encoding="utf-8")
        vault = self._build_test_vault()
        manifest = vault / ".cache" / "source-manifest.jsonl"
        manifest_records = [json.loads(line) for line in manifest.read_text(encoding="utf-8").splitlines()]
        self.assertTrue(verify_corpus(vault)["ok"])

        manifest_records[0]["absolute_path"] = "/tampered/path.md"
        manifest.write_text(
            "".join(json.dumps(record, sort_keys=True) + "\n" for record in manifest_records),
            encoding="utf-8",
        )
        report = verify_corpus(vault)
        self.assertFalse(report["ok"])
        self.assertTrue(any("manifest/database mismatch" in item for item in report["failures"]))

    def test_verify_rejects_malformed_summary(self):
        (self.root_a / "README.md").write_text("# Repo A\n", encoding="utf-8")
        vault = self._build_test_vault()
        (vault / "generated" / "source-summary.json").write_text("not-json\n", encoding="utf-8")

        report = verify_corpus(vault)

        self.assertFalse(report["ok"])
        self.assertTrue(any("source summary" in item for item in report["failures"]))

    def test_verify_rejects_summary_source_count_drift(self):
        (self.root_a / "README.md").write_text("# Repo A\n", encoding="utf-8")
        vault = self._build_test_vault()
        summary_path = vault / "generated" / "source-summary.json"
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        summary["source_counts"]["repo-a"] += 1
        summary_path.write_text(json.dumps(summary) + "\n", encoding="utf-8")

        report = verify_corpus(vault)

        self.assertFalse(report["ok"])
        self.assertTrue(any("source_counts" in item for item in report["failures"]))

    def test_verify_rejects_forged_configured_source_count(self):
        (self.root_a / "README.md").write_text("# Repo A\n", encoding="utf-8")
        vault = self._build_test_vault()
        summary_path = vault / "generated" / "source-summary.json"
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        summary["source_count"] = 999
        summary_path.write_text(json.dumps(summary) + "\n", encoding="utf-8")

        report = verify_corpus(vault)

        self.assertFalse(report["ok"])
        self.assertTrue(any("source_count" in item for item in report["failures"]))

    def test_verify_binds_source_count_and_revisions_to_config(self):
        (self.root_a / "README.md").write_text("# Repo A\n", encoding="utf-8")
        vault = self._build_test_vault()
        summary_path = vault / "generated" / "source-summary.json"
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        summary["source_revisions"].pop("repo-b")
        summary["source_count"] = 1
        summary["corpus_snapshot_id"] = _corpus_snapshot_id(
            summary["artifact_sha256"], summary["source_revisions"], summary["scan_policy"]
        )
        summary_path.write_text(json.dumps(summary) + "\n", encoding="utf-8")

        report = verify_corpus(vault)

        self.assertFalse(report["ok"])
        self.assertTrue(any("config source IDs" in item for item in report["failures"]))

    def test_verify_rejects_resealed_duplicate_alias_drift(self):
        duplicate_text = "# Same bytes\n"
        (self.root_a / "paper.md").write_text(duplicate_text, encoding="utf-8")
        (self.root_b / "copy.md").write_text(duplicate_text, encoding="utf-8")
        vault = self._build_test_vault()
        duplicate_path = vault / "generated" / "duplicate-summary.json"
        summary_path = vault / "generated" / "source-summary.json"
        duplicates = json.loads(duplicate_path.read_text(encoding="utf-8"))
        self.assertEqual(len(duplicates), 1)
        duplicates[0]["aliases"][0] = "/forged/outside-vault.md"
        duplicate_path.write_text(json.dumps(duplicates) + "\n", encoding="utf-8")

        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        summary["artifact_sha256"]["duplicate_summary"] = _sha256_file(duplicate_path)
        summary["corpus_snapshot_id"] = _corpus_snapshot_id(
            summary["artifact_sha256"], summary["source_revisions"], summary["scan_policy"]
        )
        summary_path.write_text(json.dumps(summary) + "\n", encoding="utf-8")

        report = verify_corpus(vault)

        self.assertFalse(report["ok"])
        self.assertTrue(any("duplicate summary" in item for item in report["failures"]))

    def test_build_emits_sealed_snapshot_receipt(self):
        (self.root_a / "README.md").write_text("# Repo A\n", encoding="utf-8")
        vault = self._build_test_vault()
        summary = json.loads((vault / "generated" / "source-summary.json").read_text(encoding="utf-8"))

        self.assertRegex(summary["corpus_snapshot_id"], r"^corpus-[0-9a-f]{24}$")
        self.assertEqual(set(summary["artifact_paths"]), set(summary["artifact_sha256"]))
        self.assertTrue(all(len(value) == 64 for value in summary["artifact_sha256"].values()))
        receipt = vault / "maps" / "Corpus Snapshot Receipt.md"
        self.assertTrue(receipt.is_file())
        self.assertIn(summary["corpus_snapshot_id"], receipt.read_text(encoding="utf-8"))

    def test_verify_rejects_missing_fts_row_and_tampered_body(self):
        (self.root_a / "README.md").write_text("# Repo A\n", encoding="utf-8")
        vault = self._build_test_vault()
        database = vault / ".cache" / "corpus.sqlite"
        with closing(sqlite3.connect(database)) as connection:
            rowid = connection.execute("SELECT rowid FROM documents_fts LIMIT 1").fetchone()[0]
            original = connection.execute(
                "SELECT title, body, absolute_path, root_id, family, tier, sha256, "
                "body_sha256, duplicate_count FROM documents_fts WHERE rowid = ?",
                (rowid,),
            ).fetchone()
            connection.execute("DELETE FROM documents_fts WHERE rowid = ?", (rowid,))
            connection.commit()
        missing_report = verify_corpus(vault)
        self.assertFalse(missing_report["ok"])
        self.assertTrue(any("FTS rowid set" in item for item in missing_report["failures"]))

        with closing(sqlite3.connect(database)) as connection:
            connection.execute(
                "INSERT INTO documents_fts(rowid, title, body, absolute_path, root_id, family, tier, sha256, body_sha256, duplicate_count) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (rowid, original[0], "tampered", *original[2:]),
            )
            connection.commit()
        tampered_report = verify_corpus(vault)
        self.assertFalse(tampered_report["ok"])
        self.assertTrue(any("FTS body hash" in item for item in tampered_report["failures"]))

    def test_repository_note_source_ids_are_filename_safe_and_unique(self):
        output = self.base / "vault" / "sources" / "repositories"
        for invalid in ("../../../escaped", "/absolute", "bad/name", "bad\nname", "."):
            config = deepcopy(self._config())
            config["sources"][0]["id"] = invalid
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                write_repository_notes([], config, output)
        duplicate = deepcopy(self._config())
        duplicate["sources"][1]["id"] = duplicate["sources"][0]["id"]
        with self.assertRaises(ValueError):
            write_repository_notes([], duplicate, output)
        self.assertFalse((self.base / "escaped.md").exists())

    def test_repository_notes_report_counts_and_clickable_source_paths(self):
        (self.root_a / "README.md").write_text("# Repo A\n", encoding="utf-8")
        records, _ = scan_sources(self._config())
        assign_duplicate_representatives(records)
        for record in records:
            record.pop("body", None)
        out = self.base / "notes"
        written = write_repository_notes(
            records,
            self._config(),
            out,
            source_revisions={
                "repo-a": {
                    "is_git": True,
                    "git_root": str(self.root_a),
                    "branch": "main",
                    "head": "a" * 40,
                    "tracked_dirty": None,
                },
                "repo-b": {
                    "is_git": False,
                    "git_root": None,
                    "branch": None,
                    "head": None,
                    "tracked_dirty": None,
                },
            },
            corpus_snapshot_id="corpus-test",
        )

        note = (out / "repo-a.md").resolve()
        self.assertIn(note, written)
        body = note.read_text(encoding="utf-8")
        self.assertIn("type: source-repository", body)
        self.assertIn(str(self.root_a), body)
        self.assertIn("file://", body)
        self.assertIn("Retrieval representatives indexed: 1", body)
        self.assertIn("tracked working tree status unknown", body)
        self.assertIn("corpus_snapshot_id: corpus-test", body)
        self.assertIn("preview (up to 40)", body)
        self.assertIn("not exhaustive", body.lower())
        self.assertIn("scripts/corpus.py search", body)

    def test_repository_notes_do_not_promote_fake_evidence_as_high_signal(self):
        (self.root_a / "real_report.md").write_text("# Real result\n", encoding="utf-8")
        fake = self.root_a / "example" / "fake_report.md"
        fake.parent.mkdir()
        fake.write_text("# Fake result\n", encoding="utf-8")

        records, _ = scan_sources(self._config())
        assign_duplicate_representatives(records)
        out = self.base / "notes"
        write_repository_notes(records, self._config(), out)
        body = (out / "repo-a.md").read_text(encoding="utf-8")

        self.assertIn("real_report.md", body)
        self.assertNotIn("fake_report.md", body)

        database = self.base / "fixtures.sqlite"
        build_sqlite_index(records, database)
        hits = search_index(database, '"Fake result"')
        self.assertEqual(len(hits), 1)
        self.assertIn("synthetic-or-fixture", hits[0]["signals"])


if __name__ == "__main__":
    unittest.main()
