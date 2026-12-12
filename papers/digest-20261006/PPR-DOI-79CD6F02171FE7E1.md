---
type: paper
provenance: external-literature
paper_id: PPR-DOI-79CD6F02171FE7E1
title: "Does Fine-Tuning Undo Activation Steering? Behavioural Recovery Without Weight-Edit Reversal"
authors: ["Philipp E. Glass", "Allan Tucker", "Yongmin Li", "Alina Miron"]
year: 2026
doi: "10.48550/arxiv.2608.24988"
doi_type: arxiv-repository-doi
arxiv: "2608.24988v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.24988"
latest_url: "https://arxiv.org/abs/2608.24988"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: arxiv-preprint
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
digest_date: October 6
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2"
datacite_json_sha256: "108cad11ab211814ee14af348c7aad627d4445d1f3f67844755ece7e1b5c9b43"
arxiv_abs_html_sha256: "552992f2212113d6b117a6fa039c6e73bbccc4fe074c91b8a0fe01ec370bf6dc"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# Does Fine-Tuning Undo Activation Steering? Behavioural Recovery Without Weight-Edit Reversal

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label.
> The paper text, tables, figures, methods and results have **not** been audited for this note. The digest row is
> user-supplied triage by the digest author, not evidence and not a quotation from the paper. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- Digest date: October 6; section: AI safety and alignment; priority: P1; review depth: targeted full text by digest author
- Digest title: Does Fine-Tuning Undo Activation Steering? Behavioural Recovery Without Weight-Edit Reversal
- Digest status/evidence cell: Revision; v2; targeted full text
- Digest finding: Embedded refusal ablation loses 69% of its behavioral effect after the tested SFT setup but only 2% after its RLHF setup, while the mean projection recovery ratio is 0.004. ([arXiv](https://arxiv.org/html/2608.24988v2)) Full-matrix linear reversal of the embedded edit averages 0.09% and never exceeds 0.79%, with non-steered training controls showing that behavioral changes cannot simply be attributed to training alone. ([arXiv](https://arxiv.org/html/2608.24988v2))
- Digest relevance and boundary: SFT uses 1,024 OpenOrca steps and RLHF roughly 420 PPO steps on different data, so their contrast is not a causal training-algorithm comparison; contrary-data dose is not systematically varied. ([arXiv](https://arxiv.org/html/2608.24988v2)) Prompt-paired bootstraps cover 100 harmful and 300 brevity prompts, but only one RLHF condition has five training-seed repeats; five models and two behaviors do not establish broad durability. ([arXiv](https://arxiv.org/html/2608.24988v2)) The measurements show behavioral recovery without linear weight-edit reversal, not the circuit implementing recovery; re-steering after training, LoRA, quantization and training-only equivalent-behavior controls remain untested, so revalidate outcomes after each downstream training stage. ([arXiv](https://arxiv.org/html/2608.24988v2))

The digest's finding and boundary cells are frozen user-supplied triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2608.24988
- Versioned PDF: https://arxiv.org/pdf/2608.24988v2
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-00.xml` (SHA-256 `c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.24988 (captured bytes SHA-256 `108cad11ab211814ee14af348c7aad627d4445d1f3f67844755ece7e1b5c9b43`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 156

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

