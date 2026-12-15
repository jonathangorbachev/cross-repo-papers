---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B75CCD8FECA82CA4
title: "AI Agent Governance with Formal Verification"
authors: ["Jie-Jing Shao", "Xiao-Wen Yang", "Tao Han", "Lan-Zhe Guo", "Haiyan Yin"]
year: 2026
doi: "10.48550/arxiv.2612.19882"
doi_type: arxiv-repository-doi
arxiv: "2612.19882v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.19882"
latest_url: "https://arxiv.org/abs/2612.19882"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-12-15
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "86317e1c9a7788b050ccb4663605c9e05ed5777efce20865e0f45a432a50e882"
datacite_json_sha256: "f8f65a3674d3d626f6b332babb87bed7b65546f1daa88856ca750b8455c52ac6"
arxiv_abs_html_sha256: "6b3d6326e516e3ae10a853cc9b8cdc7791de6efe1fa838d908caf82200dfeab0"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# AI Agent Governance with Formal Verification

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

- `Digest: December 15`; ledger line 258; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **AI Agent Governance with Formal Verification** · P2
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): TAP encodes institutional SOPs as formal Lean contracts, uses a coding agent to synthesize a guard with a machine-checked compliance proof, and validates its translation into a deterministic harness plugin via differential testing. Mounted in DeepSeek-Harness across 680 held-out tasks in seven SOPBench domains, TAP achieves 100% constraint satisfaction and lifts three-trial average compliant completion from 56.2% to 85.2% on DeepSeek-V4.1-Flash and from 56.5% to 80.4% on Qwen4-35B-A3B. ([abstract](https://arxiv.org/abs/2612.19882))
- `Digest: December 15` relevance and boundary cell (verbatim): Demonstrates a practical agent-safety architecture that moves compliance guarantees from fallible LLM weights into formally verified deterministic harness plugins. Abstract-only: leaves open the Lean-to-plugin translation trust gap, differential-testing coverage, guard synthesis failure rates, and adversarial prompt-injection stress tests. ([abstract](https://arxiv.org/abs/2612.19882))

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

- Current record page: https://arxiv.org/abs/2612.19882
- Versioned PDF: https://arxiv.org/pdf/2612.19882v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-03.xml` (SHA-256 `86317e1c9a7788b050ccb4663605c9e05ed5777efce20865e0f45a432a50e882`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.19882 (captured bytes SHA-256 `f8f65a3674d3d626f6b332babb87bed7b65546f1daa88856ca750b8455c52ac6`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.19882.html` (SHA-256 `6b3d6326e516e3ae10a853cc9b8cdc7791de6efe1fa838d908caf82200dfeab0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 258

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
