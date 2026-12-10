---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E5BBAC0E3B67C495
title: "Co-Evolving Harnesses and Models: On-Policy Correction Helps Weaker Models Catch Up Where Imitation Fails"
authors: ["Zhou Yu", "Bin Bi", "Shiva Kumar Pentyala", "Shubham Mehrotra", "Sougata Chaudhuri", "Shilpa Bhagavath", "Zeyuan Chen", "Ran Xu", "Phil Mui", "James Zhu", "Sitaram Asur"]
year: 2026
doi: "10.48550/arxiv.2609.09134"
doi_type: arxiv-repository-doi
arxiv: "2609.09134v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.09134"
latest_url: "https://arxiv.org/abs/2609.09134"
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
digest_date: 2026-12-08
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "3d7e73d491927dc93cdd5005f492da3324e7bb7146c4d86bc2796d4b1b119cee"
datacite_json_sha256: "4de462809fc74a8bd43735a1998d7ba43a096619d1fd97a3f230e17eecd3dc22"
arxiv_abs_html_sha256: "471a1bc9e3ec322b3387fedd75989197d66209ab547d295e8ecfb189e6349edb"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Co-Evolving Harnesses and Models: On-Policy Correction Helps Weaker Models Catch Up Where Imitation Fails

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

- `Digest: December 8`; ledger line 212; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Co-Evolving Harnesses and Models: On-Policy Correction Helps Weaker Models Catch Up Where Imitation Fails** · P2
- `Digest: December 8` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Studies agent harness and weight co-evolution across seven enterprise benchmarks on Qwen3-Coder and Gemma 4, showing that imitating a stronger expert's trajectories under a weaker-model-evolved harness causes regressions across all seven tasks (-4 to -30 points) due to mismatched planning style, despite helping under the baseline harness. An automated on-policy expert-correction pipeline that rewrites only the failing turn in the weaker model's own rollouts preserves harness fit and lifts mean task success by 8.2 points on the six tasks with headroom. ([abstract](https://arxiv.org/abs/2609.09134))
- `Digest: December 8` relevance and boundary cell (verbatim): Important for agentic post-training and scaffold co-design, showing why off-policy expert distillation breaks co-adapted harnesses while targeted on-policy turn correction avoids regression. Abstract-only: omits benchmark names, model sizes, expert model identities, absolute baseline scores, and rollout or compute budgets. ([abstract](https://arxiv.org/abs/2609.09134))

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

- Current record page: https://arxiv.org/abs/2609.09134
- Versioned PDF: https://arxiv.org/pdf/2609.09134v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-02.xml` (SHA-256 `3d7e73d491927dc93cdd5005f492da3324e7bb7146c4d86bc2796d4b1b119cee`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.09134 (captured bytes SHA-256 `4de462809fc74a8bd43735a1998d7ba43a096619d1fd97a3f230e17eecd3dc22`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2609.09134.html` (SHA-256 `471a1bc9e3ec322b3387fedd75989197d66209ab547d295e8ecfb189e6349edb`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 212

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
