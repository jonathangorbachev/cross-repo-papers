---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6E52977A6B5AAF0A
title: "Safety Alignment for Reasoning Models via Segment-aware Reinforcement Learning with On-Policy Self-Reflective Distillation"
authors: ["Yichen Sun", "Qirui Liu", "Licheng Pan", "Xuekun Zhang", "Lei Liu", "Yue Shen", "Zhixuan Chu"]
year: 2026
doi: "10.48550/arxiv.2612.12990"
doi_type: arxiv-repository-doi
arxiv: "2612.12990v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.12990"
latest_url: "https://arxiv.org/abs/2612.12990"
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
digest_date: 2026-12-09
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc"
datacite_json_sha256: "9b6ba46d2bddace9c09bb242194d257b093fc07802a0e44df1e11649eec454be"
arxiv_abs_html_sha256: "6f7d6bbfa62088274fc4293019fa5201e02604789969b73358c49503304df99f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Safety Alignment for Reasoning Models via Segment-aware Reinforcement Learning with On-Policy Self-Reflective Distillation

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

- `Digest: December 9`; ledger line 221; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Safety Alignment for Reasoning Models via Segment-aware Reinforcement Learning with On-Policy Self-Reflective Distillation** · P2
- `Digest: December 9` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: December 9` finding cell (verbatim): VISOR aligns large reasoning models by scoring reasoning traces and final answers with separate safety verifiers, applying segment-specific RL advantages only to matching tokens, and using a segment-specific reflector over sampled behavior and verifier rewards to condition the same policy as a teacher for dense on-policy token-level distillation. Across safety and general reasoning benchmarks, VISOR reports improved safety alignment with better preservation of helpfulness and reasoning capability than baselines. ([abstract](https://arxiv.org/abs/2612.12990))
- `Digest: December 9` relevance and boundary cell (verbatim): Relevant to post-training safety alignment for reasoning models, addressing credit assignment between intermediate reasoning tokens and final responses via self-reflective distillation. Abstract-only: reports no quantitative effect sizes, benchmark names, base models, verifier details, compute overhead, or baseline comparisons. ([abstract](https://arxiv.org/abs/2612.12990))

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

- Current record page: https://arxiv.org/abs/2612.12990
- Versioned PDF: https://arxiv.org/pdf/2612.12990v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-02.xml` (SHA-256 `d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.12990 (captured bytes SHA-256 `9b6ba46d2bddace9c09bb242194d257b093fc07802a0e44df1e11649eec454be`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.12990.html` (SHA-256 `6f7d6bbfa62088274fc4293019fa5201e02604789969b73358c49503304df99f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 221

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
