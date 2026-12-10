---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9BFBFC6F22173CDE
title: "CounterSteer: Suppressing Indirect Prompt Injection with Activation Steering"
authors: ["Mark Russinovich"]
year: 2026
doi: "10.48550/arxiv.2609.36570"
doi_type: arxiv-repository-doi
arxiv: "2609.36570v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.36570"
latest_url: "https://arxiv.org/abs/2609.36570"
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
categories: ["cs.CR", "cs.AI"]
primary_category: "cs.CR"
digest_date: 2026-12-09
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45"
datacite_json_sha256: "8f50fa348a8cf7f91ed34c1de0fc060aeac009744c319c24252e81e50e2c387b"
arxiv_abs_html_sha256: "1562dde455c77fd83993ebb83e4a60dcff9e264d89d57825f1721f4ba3baffa2"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# CounterSteer: Suppressing Indirect Prompt Injection with Activation Steering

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

- `Digest: December 9`; ledger line 207; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **CounterSteer: Suppressing Indirect Prompt Injection with Activation Steering** · P1
- `Digest: December 9` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing
- `Digest: December 9` finding cell (verbatim): Introduces CounterSteer, an always-on inference-time activation steering defense that suppresses an injection-following direction across every tool-output token without fine-tuning, detectors, or extra prompt tokens. Across five open-weight models (8B to 106B parameters), single-turn attack success drops from 21-100% to under 18% and AgentDojo compromise falls from 10-50% to under 8% while keeping over 92% benign task success, though argument-tampering attacks remain only partly blocked and one model loses accuracy on tool-embedded questions. ([abstract](https://arxiv.org/abs/2609.36570))
- `Digest: December 9` relevance and boundary cell (verbatim): Connects mechanistic activation steering to practical agent safety against indirect prompt injection while candidly bounding argument-modification failure modes. Abstract-only: omits exact model names, steering-vector extraction datasets and layers, and per-model utility breakdowns. ([abstract](https://arxiv.org/abs/2609.36570))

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

- Current record page: https://arxiv.org/abs/2609.36570
- Versioned PDF: https://arxiv.org/pdf/2609.36570v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-00.xml` (SHA-256 `2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.36570 (captured bytes SHA-256 `8f50fa348a8cf7f91ed34c1de0fc060aeac009744c319c24252e81e50e2c387b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2609.36570.html` (SHA-256 `1562dde455c77fd83993ebb83e4a60dcff9e264d89d57825f1721f4ba3baffa2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 207

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
