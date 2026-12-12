---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A072BEA729048AB0
title: "Seeing but Not Speaking: Most Token-Mass Interference in Budget-Bounded Video Question Answering Is a Decoding Artifact"
authors: ["Aman Verma", "Anupam Rawat"]
year: 2026
doi: "10.48550/arxiv.2612.16174"
doi_type: arxiv-repository-doi
arxiv: "2612.16174v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.16174"
latest_url: "https://arxiv.org/abs/2612.16174"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-12-11
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2"
datacite_json_sha256: "15708d927ffdf527286497a43ef9171fcc32b30482ecde683c3eaec24fd250aa"
arxiv_abs_html_sha256: "88e1eaa0fcded34f7ff64d1b79d6cbdcabb4a403cf69b4b88f2672fdcb4ffb96"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Seeing but Not Speaking: Most Token-Mass Interference in Budget-Bounded Video Question Answering Is a Decoding Artifact

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label. This digest is **first-party**: produced by this vault's own
> literature-window-digests pipeline (screening and annotation drafted by agent readers, parent-verified),
> not supplied by an outside author; its cells remain triage, not evidence. The paper text, tables, figures,
> methods and results have **not** been audited for this note. Repository DOI establishes no journal
> publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- `Digest: December 11`; ledger line 199; section: Broader very interesting machine learning; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Seeing but Not Speaking: Most Token-Mass Interference in Budget-Bounded Video Question Answering Is a Decoding Artifact** · P1
- `Digest: December 11` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: December 11` finding cell (verbatim): Across six Qwen checkpoints (2-8B), three other model families, and seven benchmarks where per-frame pixel budgets vary visual-token consumption by 4.2x, reducing non-evidence frame tokens raises accuracy by up to 0.28, yet reading answers at the model's actual emission position rather than free generation removes 83% of this effect (bootstrap 95% CI [0.689, 1.000], n=1,055) and drops gold-span token-mass impact from +0.132 (p=6.2e-11) to +0.022 (p=0.054). Under high token mass, one susceptible checkpoint collapses to 92% one-letter generation despite zero-cost recoverable discriminative knowledge, which a label-free diagnostic separates from five unaffected sibling checkpoints (0.970 vs. 0.222-0.284) and a LoRA update to 0.12% of weights repairs. ([abstract](https://arxiv.org/abs/2612.16174))
- `Digest: December 11` relevance and boundary cell (verbatim): Strong mechanistic and model-dynamics evidence that apparent long-context visual interference can be a decoding-collapse artifact rather than lost internal representation. Abstract-only: evaluates the 92%-collapse and diagnostic separation on one susceptible checkpoint with five siblings, leaves the three other model families and seven benchmarks unnamed, and has not re-tested published baselines. ([abstract](https://arxiv.org/abs/2612.16174))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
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

- Current record page: https://arxiv.org/abs/2612.16174
- Versioned PDF: https://arxiv.org/pdf/2612.16174v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-01.xml` (SHA-256 `e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.16174 (captured bytes SHA-256 `15708d927ffdf527286497a43ef9171fcc32b30482ecde683c3eaec24fd250aa`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.16174.html` (SHA-256 `88e1eaa0fcded34f7ff64d1b79d6cbdcabb4a403cf69b4b88f2672fdcb4ffb96`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 199

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
