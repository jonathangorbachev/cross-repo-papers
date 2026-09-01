import re
import unittest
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


if __name__ == "__main__":
    unittest.main()
