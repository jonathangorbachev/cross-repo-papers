from __future__ import annotations

import hashlib
import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.build_learnability_recall_registry import (
    ALLOWED_DISPOSITIONS,
    ALLOWED_PROPOSAL_CLASSIFICATIONS,
    assign_dispositions,
    derive_proposal_map,
    merge_candidate_parts,
    scan_file_sources,
    scan_session_database,
    verify_bundle,
)
from scripts.integrate_learnability_recall_registry import (
    chronology_primary_candidates,
    cloud_candidate,
    modal_hash_rows,
    provider_run_records,
    validate_chronology,
)


class LearnabilityRecallRegistryTests(unittest.TestCase):
    def _git(self, root: Path, *args: str) -> str:
        completed = subprocess.run(
            ["git", "-C", str(root), *args],
            check=True,
            capture_output=True,
            text=True,
        )
        return completed.stdout.strip()

    def test_scan_includes_untracked_files_and_preserves_file_universe(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "repo"
            root.mkdir()
            self._git(root, "init", "-q")
            self._git(root, "config", "user.email", "test@example.com")
            self._git(root, "config", "user.name", "Test")
            tracked = root / "results" / "RESULT.json"
            tracked.parent.mkdir()
            tracked.write_text('{"status":"COMPLETE","experiment_id":"E1"}\n')
            self._git(root, "add", ".")
            self._git(root, "commit", "-q", "-m", "tracked result")
            untracked = root / "research" / "build_advisor_pipeline_page.py"
            untracked.parent.mkdir()
            untracked.write_text("# advisor experiment ledger\n")
            ignored = root / "scratch.log"
            ignored.write_text("ordinary runtime output\n")

            config = {
                "scan": {"exclude_directories": [".git"], "max_content_bytes": 2000000},
                "sources": [
                    {
                        "id": "learnability-test",
                        "family": "learnability",
                        "path": str(root),
                    }
                ],
            }
            universe, candidates, _ = scan_file_sources(config, vault_root=None)

            universe_paths = {row["relative_path"] for row in universe}
            self.assertEqual(
                universe_paths,
                {"research/build_advisor_pipeline_page.py", "results/RESULT.json", "scratch.log"},
            )
            by_path = {row["relative_path"]: row for row in candidates}
            self.assertEqual(by_path["results/RESULT.json"]["git_state"], "tracked")
            self.assertEqual(
                by_path["research/build_advisor_pipeline_page.py"]["git_state"],
                "untracked",
            )
            self.assertNotIn("scratch.log", by_path)

    def test_other_family_requires_learnability_fingerprint(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            generic = root / "plans" / "generic_plan.md"
            relevant = root / "plans" / "datapoint_value_plan.md"
            generic.parent.mkdir()
            generic.write_text("# unrelated memory deployment plan\n")
            relevant.write_text("# pi0.5 RoboTwin data value experiment plan\n")
            config = {
                "scan": {"exclude_directories": [], "max_content_bytes": 2000000},
                "sources": [
                    {"id": "memory-test", "family": "memory", "path": str(root)}
                ],
            }
            universe, candidates, _ = scan_file_sources(config, vault_root=None)
            self.assertEqual(len(universe), 2)
            self.assertEqual(
                [row["relative_path"] for row in candidates],
                ["plans/datapoint_value_plan.md"],
            )

    def test_duplicate_bytes_receive_one_canonical_disposition(self) -> None:
        payload = b'{"status":"COMPLETE"}\n'
        digest = hashlib.sha256(payload).hexdigest()
        rows = [
            {
                "candidate_id": "file:a:first",
                "store": "file",
                "source_id": "a",
                "primary_locator": "/a/RESULT.json",
                "relative_path": "RESULT.json",
                "bytes": len(payload),
                "sha256": digest,
                "artifact_classes": ["result"],
                "status_values": ["COMPLETE"],
                "relevant": True,
                "git_state": "tracked",
            },
            {
                "candidate_id": "file:b:second",
                "store": "file",
                "source_id": "b",
                "primary_locator": "/b/copied_RESULT.json",
                "relative_path": "copied_RESULT.json",
                "bytes": len(payload),
                "sha256": digest,
                "artifact_classes": ["result"],
                "status_values": ["COMPLETE"],
                "relevant": True,
                "git_state": "untracked",
            },
        ]
        classified = assign_dispositions(rows)
        self.assertEqual(classified[0]["disposition"], "included")
        self.assertEqual(classified[1]["disposition"], "duplicate")
        self.assertEqual(classified[1]["duplicate_of"], classified[0]["candidate_id"])

    def test_semantic_status_precedes_inclusion(self) -> None:
        template = {
            "store": "file",
            "source_id": "x",
            "primary_locator": "/x",
            "relative_path": "x.json",
            "bytes": 1,
            "sha256": "0" * 64,
            "artifact_classes": ["status"],
            "relevant": True,
            "git_state": "tracked",
        }
        rows = []
        expected = {
            "ACTIVE": "active",
            "INVALIDATED": "invalid",
            "BLOCKED_FLOOR": "blocked",
            "SUPERSEDED": "superseded",
            "COMPLETE": "included",
        }
        for index, (status, disposition) in enumerate(expected.items()):
            row = dict(template)
            row.update(
                candidate_id=f"row-{index}",
                primary_locator=f"/x/{index}",
                sha256=f"{index + 1:064x}",
                status_values=[status],
            )
            rows.append(row)
        classified = assign_dispositions(rows)
        self.assertEqual(
            {row["status_values"][0]: row["disposition"] for row in classified},
            expected,
        )
        self.assertTrue(all(row["disposition"] in ALLOWED_DISPOSITIONS for row in classified))

    def test_session_scan_is_bounded_by_cut_and_root_or_lexicon(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            db = Path(directory) / "state.db"
            connection = sqlite3.connect(db)
            connection.executescript(
                """
                CREATE TABLE sessions (
                    id TEXT PRIMARY KEY, source TEXT, started_at REAL,
                    cwd TEXT, git_repo_root TEXT, title TEXT
                );
                CREATE TABLE messages (
                    id INTEGER PRIMARY KEY, session_id TEXT, role TEXT,
                    content TEXT, tool_calls TEXT, tool_name TEXT,
                    timestamp REAL, active INTEGER
                );
                """
            )
            connection.executemany(
                "INSERT INTO sessions VALUES (?,?,?,?,?,?)",
                [
                    ("rooted", "cli", 1.0, "/scope/repo", "/scope/repo", "work"),
                    ("keyword", "cli", 1.0, "/elsewhere", None, "other"),
                    ("irrelevant", "cli", 1.0, "/elsewhere", None, "other2"),
                ],
            )
            connection.executemany(
                "INSERT INTO messages VALUES (?,?,?,?,?,?,?,?)",
                [
                    (1, "rooted", "assistant", "experiment verdict complete", None, None, 2.0, 1),
                    (2, "keyword", "user", "RoboTwin feature leverage result", None, None, 3.0, 1),
                    (3, "irrelevant", "user", "buy groceries", None, None, 4.0, 1),
                    (4, "rooted", "user", "later message", None, None, 5.0, 1),
                ],
            )
            connection.commit()
            connection.close()

            universe, candidates, coverage = scan_session_database(
                db,
                scope_roots=[Path("/scope/repo")],
                cutoff_message_id=3,
            )
            self.assertEqual(coverage["cutoff_message_id"], 3)
            self.assertEqual({row["message_id"] for row in universe}, {1, 2, 3})
            self.assertEqual({row["message_id"] for row in candidates}, {1, 2})

    def test_session_primary_hash_includes_nontext_tool_payload(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            database = root / "state.db"
            connection = sqlite3.connect(database)
            connection.executescript(
                """
                CREATE TABLE sessions (
                    id TEXT PRIMARY KEY, source TEXT, started_at REAL,
                    cwd TEXT, git_repo_root TEXT, title TEXT
                );
                CREATE TABLE messages (
                    id INTEGER PRIMARY KEY, session_id TEXT, role TEXT, content TEXT,
                    tool_calls TEXT, tool_name TEXT, timestamp REAL, active INTEGER
                );
                """
            )
            connection.execute(
                "INSERT INTO sessions VALUES (?, ?, ?, ?, ?, ?)",
                ("s1", "cli", 1.0, str(root), str(root), "Scoped"),
            )
            connection.executemany(
                "INSERT INTO messages VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                [
                    (1, "s1", "assistant", "", '[{"result": "learnability plan A"}]', None, 1.0, 1),
                    (2, "s1", "assistant", "", '[{"result": "learnability plan B"}]', None, 2.0, 1),
                ],
            )
            connection.commit()
            connection.close()
            _, candidates, _ = scan_session_database(
                database, scope_roots=[root], cutoff_message_id=2
            )
            classified = assign_dispositions(candidates)
            self.assertEqual(len(classified), 2)
            self.assertNotEqual(classified[0]["sha256"], classified[1]["sha256"])
            self.assertFalse(any(row["disposition"] == "duplicate" for row in classified))

    def test_verify_rejects_missing_primary_bytes_or_incremental_unknown(self) -> None:
        candidates = [
            {
                "candidate_id": "x",
                "store": "file",
                "primary_locator": "/x",
                "bytes": 1,
                "sha256": None,
                "disposition": "included",
                "disposition_reason": "result",
            }
        ]
        proposals = [
            {
                "proposal_id": "p",
                "classification": "unanswered",
                "exact_incremental_unknown": "",
            }
        ]
        with self.assertRaisesRegex(ValueError, "sha256"):
            verify_bundle(candidates, proposals, [], {})

        candidates[0]["sha256"] = "a" * 64
        with self.assertRaisesRegex(ValueError, "incremental unknown"):
            verify_bundle(candidates, proposals, [], {})

        proposals[0]["exact_incremental_unknown"] = "Whether the sealed arm changes success."
        report = verify_bundle(candidates, proposals, [], {})
        self.assertEqual(report["unclassified_count"], 0)
        self.assertIn(proposals[0]["classification"], ALLOWED_PROPOSAL_CLASSIFICATIONS)

    def test_verify_allows_unavailable_payload_only_for_explicitly_blocked_candidate(self) -> None:
        candidate = {
            "candidate_id": "cloud:blocked",
            "store": "cloud",
            "primary_locator": "modal://volume/missing.json",
            "bytes": 17,
            "sha256": None,
            "primary_bytes_status": "unavailable",
            "primary_bytes_unavailable_reason": "provider rate limit at frozen cut",
            "artifact_classes": ["status"],
            "disposition": "blocked",
            "disposition_reason": "payload unavailable at frozen cut",
        }
        report = verify_bundle([candidate], [], [], {})
        self.assertEqual(report["classified_count"], 1)
        candidate["disposition"] = "included"
        with self.assertRaisesRegex(ValueError, "sha256"):
            verify_bundle([candidate], [], [], {})

    def test_derive_proposal_map_covers_included_plans_protocols_and_active_runs(self) -> None:
        def candidate(candidate_id: str, classes: list[str], disposition: str) -> dict[str, object]:
            payload = candidate_id.encode()
            return {
                "candidate_id": candidate_id,
                "store": "file",
                "source_id": "test",
                "primary_locator": f"/tmp/{candidate_id.replace(':', '_')}",
                "bytes": len(payload),
                "sha256": hashlib.sha256(payload).hexdigest(),
                "artifact_classes": classes,
                "status_values": [],
                "relevant": True,
                "disposition": disposition,
                "disposition_reason": "test fixture",
            }

        candidates = [
            candidate("file:a", ["plan_or_protocol"], "included"),
            candidate("file:b", ["protocol", "result"], "included"),
            candidate("cloud:c", ["active_run"], "active"),
            candidate("file:d", ["calculation"], "included"),
        ]
        candidates[0]["scientific_question"] = "Does intervention A improve endpoint Q?"
        candidates[1]["status_values"] = ["COMPLETE"]

        proposals = derive_proposal_map(candidates)
        by_candidate = {row["candidate_id"]: row for row in proposals}
        self.assertEqual(set(by_candidate), {"file:a", "file:b", "cloud:c"})
        self.assertEqual(by_candidate["file:a"]["classification"], "unanswered")
        self.assertEqual(by_candidate["file:b"]["classification"], "already answered")
        self.assertEqual(by_candidate["cloud:c"]["classification"], "active")
        self.assertTrue(all(row["exact_incremental_unknown"].strip() for row in proposals))
        verify_bundle(candidates, proposals, [], {})

    def test_merge_candidate_parts_reassigns_cross_root_duplicates(self) -> None:
        def candidate(candidate_id: str, locator: str) -> dict[str, object]:
            return {
                "candidate_id": candidate_id,
                "store": "file",
                "source_id": "test",
                "primary_locator": locator,
                "bytes": 4,
                "sha256": hashlib.sha256(b"same").hexdigest(),
                "artifact_classes": ["result"],
                "status_values": [],
                "relevant": True,
                "git_state": "tracked",
            }

        merged = merge_candidate_parts(
            [[candidate("file:a", "/tmp/a")], [candidate("file:b", "/tmp/b")]]
        )
        self.assertEqual(len(merged), 2)
        self.assertEqual(sum(row["disposition"] == "duplicate" for row in merged), 1)
        self.assertEqual(sum(row["disposition"] == "included" for row in merged), 1)

    def test_merge_marks_nonempty_session_content_as_source_alias_without_losing_payload_identity(self) -> None:
        content = b"terminal result bytes"
        source = {
            "candidate_id": "file:source",
            "store": "file",
            "source_id": "source",
            "primary_locator": "/tmp/result.json",
            "bytes": len(content),
            "sha256": hashlib.sha256(content).hexdigest(),
            "artifact_classes": ["result"],
            "relevant": True,
            "status_values": [],
        }
        payload = b'{"content":"terminal result bytes","role":"tool"}'
        session = {
            "candidate_id": "session:copy",
            "store": "session",
            "source_id": "hermes",
            "primary_locator": "state.db#messages.id=1",
            "bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(),
            "content_bytes": len(content),
            "content_sha256": hashlib.sha256(content).hexdigest(),
            "artifact_classes": ["result"],
            "relevant": True,
            "status_values": [],
        }
        merged = merge_candidate_parts([[source], [session]])
        by_id = {row["candidate_id"]: row for row in merged}
        self.assertEqual(by_id["file:source"]["disposition"], "included")
        self.assertEqual(by_id["session:copy"]["disposition"], "duplicate")
        self.assertEqual(by_id["session:copy"]["duplicate_of"], "file:source")
        self.assertNotEqual(by_id["session:copy"]["sha256"], by_id["file:source"]["sha256"])

    def test_provider_active_mapping_excludes_stopped_apps_and_separates_safety_preflight(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            apps = root / "apps.json"
            containers = root / "containers.json"
            apps.write_text(
                json.dumps(
                    [
                        {
                            "App ID": "live-safety",
                            "Description": "pi05-safety-assay-preflight",
                            "State": "ephemeral",
                        },
                        {
                            "App ID": "stopped-confirmation",
                            "Description": "customer-toolkit-pi05-closed-loop",
                            "State": "stopped",
                        },
                    ]
                )
            )
            containers.write_text("[]")
            _, candidates, _ = provider_run_records(apps, containers)
            by_id = {row["candidate_id"]: row for row in candidates}
            live = by_id["candidate:modal-app:live-safety"]
            stopped = by_id["candidate:modal-app:stopped-confirmation"]
            self.assertIn("active_run", live["artifact_classes"])
            self.assertNotIn("active_run", stopped["artifact_classes"])
            self.assertIn("safety-assay", live["scientific_question"])

    def test_modal_hash_merge_prefers_successful_newer_shard(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "volume.jsonl").write_text(
                json.dumps(
                    {
                        "volume": "volume",
                        "path": "status.json",
                        "provider_mtime": 1,
                        "payload_status": "blocked",
                        "sha256": None,
                    }
                )
                + "\n"
            )
            (root / "volume.shard0.jsonl").write_text(
                json.dumps(
                    {
                        "volume": "volume",
                        "path": "status.json",
                        "provider_mtime": 2,
                        "payload_status": "hashed",
                        "sha256": "a" * 64,
                    }
                )
                + "\n"
            )
            row = modal_hash_rows(root, "volume")["status.json"]
            self.assertEqual(row["payload_status"], "hashed")
            self.assertEqual(row["provider_mtime"], 2)

    def test_cloud_candidate_includes_nested_plural_evidence_basenames(self) -> None:
        for name in ("scores.json", "subsets.json", "metrics.json", "receipts.json"):
            with self.subTest(name=name):
                self.assertTrue(
                    cloud_candidate(
                        {
                            "type": 1,
                            "path": f"experiment/curation/child_phase/{name}",
                        }
                    )
                )
        self.assertFalse(
            cloud_candidate(
                {
                    "type": 1,
                    "path": "experiment/curation/child_phase/checkpoint/tokenizer.json",
                }
            )
        )
        for path in (
            "cache/.venv/lib/python3.11/site-packages/flax/nnx/training/metrics.py",
            "checkout/RoboTwin/policy/openvla-oft/prismatic/training/metrics.py",
            "checkout/RMBench/envs/curobo/benchmark/metrics.py",
        ):
            with self.subTest(path=path):
                self.assertFalse(cloud_candidate({"type": 1, "path": path}))

    def test_chronology_primary_candidate_accepts_local_audit_copy_field(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            audit_copy = Path(directory) / "historical.py"
            audit_copy.write_bytes(b"historical warning bytes\n")
            digest = hashlib.sha256(audit_copy.read_bytes()).hexdigest()
            chronology = [
                {
                    "chronology_id": "DUP-TEST",
                    "prior_available_artifact": {
                        "locator": "git:///repo@abc:path.py",
                        "local_audit_copy": str(audit_copy),
                        "sha256": digest,
                    },
                }
            ]

            candidates = chronology_primary_candidates(chronology)

            self.assertEqual(len(candidates), 1)
            self.assertEqual(candidates[0]["sha256"], digest)
            self.assertEqual(candidates[0]["audit_copy"], str(audit_copy))

    def test_chronology_requires_explicit_later_date_cost_and_nested_preventer_hash(self) -> None:
        digest = "a" * 64
        row = {
            "chronology_id": "DUP-TEST",
            "failure_class": "avoidable-test",
            "prior_available_artifact": {
                "available_at": "2026-09-01",
                "primary_receipts": [
                    {"locator": "modal://volume/status.json", "sha256": digest}
                ],
            },
            "later_work": {"identity": "later run"},
            "exact_incremental_unknown": "different estimator",
            "counterfactual_gate": "read prior status",
            "assessment": "avoidable",
        }

        missing = validate_chronology([row], [])
        self.assertFalse(missing["passed"])
        self.assertTrue(any("missing proceeded_at" in error for error in missing["errors"]))
        self.assertTrue(any("missing cost_attribution" in error for error in missing["errors"]))
        self.assertTrue(any("preventer digest absent" in error for error in missing["errors"]))

        row["later_work"].update(
            {
                "proceeded_at": "2026-09-02",
                "date_basis": "receipt timestamp",
                "cost_attribution": {
                    "status": "not-recovered",
                    "statement": "No receipt-backed amount recovered.",
                },
            }
        )
        present = validate_chronology([row], [{"sha256": digest}])
        self.assertTrue(present["passed"], present["errors"])

    def test_chronology_rejects_nonexistent_structured_git_commit(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
            subprocess.run(["git", "config", "user.name", "Registry Test"], cwd=repo, check=True)
            subprocess.run(["git", "config", "user.email", "registry@example.invalid"], cwd=repo, check=True)
            artifact = repo / "preventer.md"
            artifact.write_text("stop before rerun\n")
            subprocess.run(["git", "add", "preventer.md"], cwd=repo, check=True)
            subprocess.run(["git", "commit", "-q", "-m", "add preventer"], cwd=repo, check=True)
            commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, text=True).strip()
            committed_at = subprocess.check_output(
                ["git", "show", "-s", "--format=%aI", commit], cwd=repo, text=True
            ).strip()
            digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
            row = {
                "chronology_id": "DUP-GIT-TEST",
                "failure_class": "avoidable-test",
                "prior_available_artifact": {
                    "locator": str(artifact),
                    "sha256": digest,
                    "available_at": committed_at,
                    "availability_commit": commit,
                    "availability_commit_repo": str(repo),
                },
                "later_work": {
                    "identity": "later run",
                    "proceeded_at": "2026-09-02",
                    "date_basis": "receipt",
                    "cost_attribution": {
                        "status": "not-recovered",
                        "statement": "No amount attributed.",
                    },
                },
                "exact_incremental_unknown": "new estimator",
                "counterfactual_gate": "read the preventer",
                "assessment": "avoidable",
            }
            valid = validate_chronology([row], [{"sha256": digest}])
            self.assertTrue(valid["passed"], valid["errors"])

            row["prior_available_artifact"]["availability_commit"] = "f" * 40
            invalid = validate_chronology([row], [{"sha256": digest}])
            self.assertFalse(invalid["passed"])
            self.assertTrue(any("unresolved availability commit" in error for error in invalid["errors"]))

    def test_registry_publication_roundtrips_compressed_payloads(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source"
            destination = root / "published"
            source.mkdir()
            for name in (
                "file-universe.jsonl",
                "session-universe.jsonl",
                "pane-universe.jsonl",
                "modal-universe.jsonl",
                "candidate-registry.jsonl",
            ):
                (source / name).write_text('{"row": 1}\n')
            (source / "coverage-receipt.json").write_text('{"gate_status": "RECALL_GATE_PASS"}\n')
            (source / "scope.json").write_text("{}\n")
            (source / "duplication-chronology.json").write_text('{"rows": []}\n')
            (source / "proposed-active-map.jsonl").write_text('{"proposal": 1}\n')
            subprocess.run(
                [
                    sys.executable,
                    str(Path(__file__).parents[1] / "scripts" / "publish_learnability_recall_registry.py"),
                    str(source),
                    str(destination),
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            manifest = json.loads((destination / "publication-manifest.json").read_text())
            self.assertEqual(len(manifest["entries"]), 9)
            self.assertTrue(all(entry["roundtrip_verified"] for entry in manifest["entries"]))


if __name__ == "__main__":
    unittest.main()
