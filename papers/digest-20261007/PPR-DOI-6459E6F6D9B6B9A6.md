---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6459E6F6D9B6B9A6
title: "ESP: Energy-Score Policy for One-Step Multimodal Action Generation"
authors: ["Lilika Makabe", "Heecheol Kim", "Yasuyuki Matsushita"]
year: 2026
doi: "10.48550/arxiv.2610.07696"
doi_type: arxiv-repository-doi
arxiv: "2610.07696v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07696"
latest_url: "https://arxiv.org/abs/2610.07696"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a"
datacite_json_sha256: "82e46f1b70f60e24308aab9783ae099bd1241b6a5631fbcd67c23014177cd906"
arxiv_abs_html_sha256: "374d6bbce42a6a8334908d5e6d879175d71546f22bca04ba38327a2ca3ed1bd7"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# ESP: Energy-Score Policy for One-Step Multimodal Action Generation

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

- `Digest: October 7`; ledger line 384; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **ESP: Energy-Score Policy for One-Step Multimodal Action Generation** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Proposes ESP, a teacher-free approach that maps policy context and noise directly to an action chunk in a single network evaluation, training the action head with the energy score — a strictly proper objective whose expected value is uniquely minimized by the target distribution, giving exact recovery at the population optimum when the model can represent the target. Experiments on simulation and real-world manipulation report competitive task success with substantially lower action-generation latency than the flow matching baseline. ([abstract](https://arxiv.org/abs/2610.07696))
- `Digest: October 7` relevance and boundary cell (verbatim): Relevant to 9D's VLA interests as an energy-score-based alternative to iterative generative policies, trading multimodal fidelity against inference latency. Abstract-only: success rates, latency numbers, compute, and mode-coverage evidence are not given, so the multimodality claim cannot be checked against baselines. ([abstract](https://arxiv.org/abs/2610.07696))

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

- Current record page: https://arxiv.org/abs/2610.07696
- Versioned PDF: https://arxiv.org/pdf/2610.07696v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-05.xml` (SHA-256 `834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07696 (captured bytes SHA-256 `82e46f1b70f60e24308aab9783ae099bd1241b6a5631fbcd67c23014177cd906`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 384

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

