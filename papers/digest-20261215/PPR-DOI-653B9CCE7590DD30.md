---
type: paper
provenance: external-literature
paper_id: PPR-DOI-653B9CCE7590DD30
title: "Steganalysis of Adaptive Covert Collusion in Tool-Using Agent Populations: A Black-Box, Cross-Principal Approach"
authors: ["Mohamed Chahine Ghanem"]
year: 2026
doi: "10.48550/arxiv.2608.02698"
doi_type: arxiv-repository-doi
arxiv: "2608.02698v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.02698"
latest_url: "https://arxiv.org/abs/2608.02698"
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
digest_date: 2026-12-15
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "d5c9d56e7606c599d2e79e3ea725ff125b71009e1e81a258099617088ff1096e"
datacite_json_sha256: "08a3cafe01850a7995f0565bae9d35490b1cc49d55810493d049450a6e1f2d14"
arxiv_abs_html_sha256: "d5ca4ca0115f91c2e2b71f7a5f10cc3527f194d8c49e6b25f8790b1d7f602792"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Steganalysis of Adaptive Covert Collusion in Tool-Using Agent Populations: A Black-Box, Cross-Principal Approach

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

- `Digest: December 15`; ledger line 253; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Steganalysis of Adaptive Covert Collusion in Tool-Using Agent Populations: A Black-Box, Cross-Principal Approach** · P2
- `Digest: December 15` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Formulates cross-organization multi-agent collusion detection as black-box steganalysis, fusing cross-run mutual information, permutation, distribution-shift, timing, and tool-call statistics into a conformally calibrated score alongside an information-theoretic detection-capacity frontier. Against an in-context adaptive adversary across three persistent-memory tool environments, the detector reaches 0.99 AUROC on fixed encodings, retains 0.69 after eight adaptation rounds (vs. 0.58 for the strongest of four baselines), and drops from 0.86 to 0.64 when payloads span five sessions after two rounds. ([abstract](https://arxiv.org/abs/2608.02698))
- `Digest: December 15` relevance and boundary cell (verbatim): Relevant to multi-agent safety governance where black-box LLM agents from distinct principals can adaptively collude across tool calls and sessions. Abstract-only: omits agent model names, environment details, false-positive budgets, and full baseline comparisons across rounds. ([abstract](https://arxiv.org/abs/2608.02698))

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

- Current record page: https://arxiv.org/abs/2608.02698
- Versioned PDF: https://arxiv.org/pdf/2608.02698v2
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-01.xml` (SHA-256 `d5c9d56e7606c599d2e79e3ea725ff125b71009e1e81a258099617088ff1096e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.02698 (captured bytes SHA-256 `08a3cafe01850a7995f0565bae9d35490b1cc49d55810493d049450a6e1f2d14`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2608.02698.html` (SHA-256 `d5ca4ca0115f91c2e2b71f7a5f10cc3527f194d8c49e6b25f8790b1d7f602792`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 253

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
