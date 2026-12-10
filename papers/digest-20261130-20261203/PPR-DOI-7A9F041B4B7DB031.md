---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7A9F041B4B7DB031
title: "Replication of Agentic Security Events: Audit and Investigation (ROGUE-AI)"
authors: ["Mengxiao Wang", "Mahbub Alam", "Kalyan Nakka", "Nitesh Saxena"]
year: 2026
doi: "10.48550/arxiv.2611.26553"
doi_type: arxiv-repository-doi
arxiv: "2611.26553v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.26553"
latest_url: "https://arxiv.org/abs/2611.26553"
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
categories: ["cs.CR", "cs.AI", "cs.MA"]
primary_category: "cs.CR"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b"
datacite_json_sha256: "b5fbc37f4faf97206a43e3cb234e95c21efc6fbcdd864cf84d3817082ca85805"
arxiv_abs_html_sha256: "9b9915bde49019e8360aefafaf30a9d885ebf42b96a1327e93f8c3a719812fa4"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Replication of Agentic Security Events: Audit and Investigation (ROGUE-AI)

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

- `Digest: November 30–December 3`; ledger line 459; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Replication of Agentic Security Events: Audit and Investigation (ROGUE-AI)** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing; prior digest
- `Digest: November 30–December 3` finding cell (verbatim): ROGUE-AI offline-rebuilds reported agentic security incidents alongside matched controls lacking only the blamed cause, reproducing the reported harm in 89% of 108 attempted replications across five GPT, Claude, Gemini, and DeepSeek models (18% to 33% failure rate with the blamed cause vs. at most 1% without). Of 72 real-world harm incidents, 62 involved no attacker—agents failed due to ordinary environmental hazards like shared live databases—and post-tool hazard-and-consequence warnings lowered harm across all five models whereas equal-length generic notes did not. ([abstract](https://arxiv.org/abs/2611.26553))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Directly relevant to agentic safety audits and deployment guardrails, isolating non-adversarial failure modes that prompt-injection defenses do not address. Abstract-only: omits specific model versions, exact post-warning harm reductions, over-refusal or task-utility costs, and control-construction protocols. ([abstract](https://arxiv.org/abs/2611.26553))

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

- Current record page: https://arxiv.org/abs/2611.26553
- Versioned PDF: https://arxiv.org/pdf/2611.26553v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-06.xml` (SHA-256 `5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.26553 (captured bytes SHA-256 `b5fbc37f4faf97206a43e3cb234e95c21efc6fbcdd864cf84d3817082ca85805`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.26553.html` (SHA-256 `9b9915bde49019e8360aefafaf30a9d885ebf42b96a1327e93f8c3a719812fa4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 459

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
