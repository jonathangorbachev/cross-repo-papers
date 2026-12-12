import re
import unittest
from collections import Counter
from pathlib import Path


VAULT = Path(__file__).resolve().parents[1]
SHA256_RE = re.compile(r"\b[0-9a-f]{64}\b")


class VaultGovernanceTests(unittest.TestCase):
    def read(self, relative: str) -> str:
        return (VAULT / relative).read_text(encoding="utf-8")

    def test_seeded_claims_bind_exact_sources_and_remain_outside_external_consensus(self):
        for path in sorted((VAULT / "claims").glob("CLM-*.md")):
            with self.subTest(path=path.name):
                text = path.read_text(encoding="utf-8")
                self.assertIn("consensus_eligible: false", text)
                self.assertIn("source_location:", text)
                self.assertRegex(text, r"source_sha256: [0-9a-f]{64}")
                self.assertIn("source_selectors:", text)

    def test_seeded_experiments_bind_hashes_and_selectors(self):
        for path in sorted((VAULT / "experiments").glob("EXP-*.md")):
            with self.subTest(path=path.name):
                text = path.read_text(encoding="utf-8")
                self.assertIn("source_hashes:", text)
                self.assertTrue(SHA256_RE.search(text))
                self.assertIn("evidence_selectors:", text)

    def test_audit_record_splits_validity_from_effect_claims(self):
        text = self.read("experiments/EXP-LRN-CLOSED-LOOP-SELECTOR-AUDIT.md")
        self.assertIn("validity_claim_allowed: true", text)
        self.assertIn("selector_effect_claim_allowed: false", text)
        self.assertIn("independent_replayability: audit-reported-not-independently-replayable", text)

    def test_claim_templates_force_provenance_choice(self):
        chooser = self.read("templates/Claim Template.md")
        external = self.read("templates/External Claim Template.md")
        first_party = self.read("templates/First-Party Claim Template.md")
        self.assertIn("type: template-guide", chooser)
        self.assertIn("provenance: external-literature", external)
        self.assertIn("provenance: first-party-experiment", first_party)
        self.assertIn("consensus_eligible: false", first_party)

    def test_home_links_collection_rules_and_id_procedure(self):
        home = self.read("00 Home.md")
        for target in [
            "papers/README",
            "claims/README",
            "experiments/README",
            "syntheses/README",
            "Note Creation and ID Rules",
        ]:
            self.assertIn(f"[[{target}", home)

    def test_source_cards_label_candidate_lists_as_capped_previews(self):
        cards = sorted((VAULT / "sources" / "repositories").glob("*.md"))
        self.assertEqual(len(cards), 11)
        for card in cards:
            with self.subTest(card=card.name):
                text = card.read_text(encoding="utf-8")
                self.assertIn("High-signal source-file preview (up to 40)", text)
                self.assertIn("not exhaustive and not a scientific ranking", text)
                self.assertIn("corpus_snapshot_id: corpus-7ca780b83ff718e813410163", text)

    def test_sep_first_digest_papers_are_canonical_and_metadata_only(self):
        synthesis_id = "SYN-ALL-TOPICS-ARXIV-DIGEST-20260901"
        papers = sorted(
            path
            for path in (VAULT / "papers").glob("PPR-*.md")
            if f'digest_source: "[[{synthesis_id}]]"' in path.read_text(encoding="utf-8")
        )
        self.assertEqual(len(papers), 43)
        statuses: Counter[str] = Counter()
        paper_readme = self.read("papers/README.md")
        for paper in papers:
            with self.subTest(paper=paper.name):
                text = paper.read_text(encoding="utf-8")
                self.assertIn(f"paper_id: {paper.stem}", text)
                self.assertIn("provenance: external-literature", text)
                self.assertIn("created_from_corpus: corpus-7ca780b83ff718e813410163", text)
                self.assertRegex(text, r"arxiv: \"\d{4}\.\d{5}v\d+\"")
                self.assertIn(
                    "extraction_status: metadata-and-abstract-verified-full-text-not-read",
                    text,
                )
                status = re.search(r"^digest_status: (.+)$", text, re.MULTILINE)
                self.assertIsNotNone(status)
                statuses[status.group(1)] += 1
                self.assertIn(f"[[{synthesis_id}|", text)
                self.assertIn(f"[[{paper.stem}|", paper_readme)
        self.assertEqual(statuses, Counter({"promote": 15, "watch": 15, "carry-forward": 13}))

    def test_sep_first_digest_remains_nonconsensus_until_full_text_audit(self):
        text = self.read("syntheses/SYN-ALL-TOPICS-ARXIV-DIGEST-20260901.md")
        self.assertIn("status: retrieved-evidence-pattern", text)
        self.assertIn("metadata_verified_papers: 43", text)
        self.assertIn("full_text_extracted_papers: 0", text)
        self.assertIn("direct_studies: []", text)
        self.assertIn("indirect_studies: []", text)
        self.assertIn("Atomic external claim notes created: **0**", text)
        self.assertIn("not a literature consensus", text)
        frame = self.read("papers/PPR-ARXIV-2608.28672.md")
        self.assertIn("identity_status: verified-arxiv-doi-alias-unresolved-year-conflict", frame)
        self.assertIn('doi_candidate: "10.1145/3769102.3770611"', frame)


    def test_sep_second_digest_new_papers_are_canonical_and_metadata_only(self):
        synthesis_id = "SYN-ALL-TOPICS-ARXIV-DIGEST-20260902"
        papers = sorted(
            path
            for path in (VAULT / "papers").glob("PPR-*.md")
            if f'digest_source: "[[{synthesis_id}]]"' in path.read_text(encoding="utf-8")
        )
        self.assertEqual(len(papers), 29)
        statuses: Counter[str] = Counter()
        paper_readme = self.read("papers/README.md")
        synthesis = self.read(f"syntheses/{synthesis_id}.md")
        for paper in papers:
            with self.subTest(paper=paper.name):
                text = paper.read_text(encoding="utf-8")
                self.assertIn(f"paper_id: {paper.stem}", text)
                self.assertIn("provenance: external-literature", text)
                self.assertIn("created_from_corpus: corpus-7ca780b83ff718e813410163", text)
                self.assertRegex(text, r'arxiv: "2609\.\d{5}v\d+"')
                self.assertIn(
                    "extraction_status: metadata-and-abstract-verified-full-text-not-read",
                    text,
                )
                status = re.search(r"^digest_status: (.+)$", text, re.MULTILINE)
                self.assertIsNotNone(status)
                statuses[status.group(1)] += 1
                self.assertIn(f"[[{synthesis_id}|", text)
                self.assertIn(f"[[{paper.stem}|", paper_readme)
                self.assertIn(paper.stem, synthesis)
        self.assertEqual(statuses, Counter({"watch": 17, "promote": 12}))

    def test_sep_second_digest_reuses_carry_forward_ids_and_remains_nonconsensus(self):
        synthesis_id = "SYN-ALL-TOPICS-ARXIV-DIGEST-20260902"
        carry_ids = [
            "2606.05588",
            "2606.16208",
            "2607.06442",
            "2608.20784",
            "2605.15675",
            "2608.27996",
            "2608.28007",
            "2608.28375",
        ]
        for arxiv_id in carry_ids:
            with self.subTest(arxiv_id=arxiv_id):
                text = self.read(f"papers/PPR-ARXIV-{arxiv_id}.md")
                self.assertIn(f'additional_digest_sources: ["[[{synthesis_id}]]"]', text)
                self.assertIn("## Sep 2 carry-forward classification", text)
                self.assertIn(f"[[{synthesis_id}|", text)
        synthesis = self.read(f"syntheses/{synthesis_id}.md")
        self.assertIn("status: retrieved-evidence-pattern", synthesis)
        self.assertIn("metadata_verified_papers: 37", synthesis)
        self.assertIn("new_canonical_papers: 29", synthesis)
        self.assertIn("reused_canonical_papers: 8", synthesis)
        self.assertIn("full_text_extracted_papers: 0", synthesis)
        self.assertIn("direct_studies: []", synthesis)
        self.assertIn("indirect_studies: []", synthesis)
        self.assertIn("atomic external claim notes created: **0**", synthesis)
        self.assertIn("not a literature consensus", synthesis)

if __name__ == "__main__":
    unittest.main()
