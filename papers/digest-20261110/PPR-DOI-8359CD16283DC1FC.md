---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8359CD16283DC1FC
title: "StealthyPoison: Manipulating LLM Agent Behavior through Procedural Poisoning of Third-Party Skills"
authors: ["Jingfen Qiao", "Rui Li", "Shuaiqun Pan", "Olga Gadyatskaya", "Andrew Yates", "Evangelos Kanoulas"]
year: 2026
doi: "10.48550/arxiv.2611.12155"
doi_type: arxiv-repository-doi
arxiv: "2611.12155v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12155"
latest_url: "https://arxiv.org/abs/2611.12155"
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
categories: ["cs.CR"]
primary_category: "cs.CR"
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "0538d580de7c9c51bb1893bc4c1fbb01e58e950eb6da80dbee7e615ab814ac3b"
datacite_json_sha256: "6920260e3186f09289676fbf8edf140cf946a969d91e5ca90565115e63d5c7a6"
arxiv_abs_html_sha256: "26f5b64881dd1eba819b2963935aca4295b9745ebbe326220a6659de620f6d50"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# StealthyPoison: Manipulating LLM Agent Behavior through Procedural Poisoning of Third-Party Skills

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

- `Digest: November 10`; ledger line 488; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **StealthyPoison: Manipulating LLM Agent Behavior through Procedural Poisoning of Third-Party Skills** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): StealthyPoison corrupts a third-party skill's decision-critical rules while preserving its advertised functionality, synthesizing requests from the target skill and using surrogate execution feedback to refine payloads that generalize without access to real user requests or answers. Evaluated on 566 eligible target skills and 5,244 requests against more than 26,000 registry entries, it improves top-1 poisoned-skill placement by 13.6% relative to both HotFlip and GCG, and the payloads transfer without modification to three held-out victim models while most evade SkillSpector and GPT-5.4-mini. ([abstract](https://arxiv.org/abs/2611.12155))
- `Digest: November 10` relevance and boundary cell (verbatim): Abstract-only: the abstract gives no clean-skill false-positive rate, no defense threshold and no measure of task degradation on benign requests, so the stealth claim rests on two named detectors. It matters for 9D as a supply-chain threat to any agent that retrieves third-party procedures, which is a monitoring problem at the level of the skill registry rather than the model. ([abstract](https://arxiv.org/abs/2611.12155))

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

- Current record page: https://arxiv.org/abs/2611.12155
- Versioned PDF: https://arxiv.org/pdf/2611.12155v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-25.xml` (SHA-256 `0538d580de7c9c51bb1893bc4c1fbb01e58e950eb6da80dbee7e615ab814ac3b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12155 (captured bytes SHA-256 `6920260e3186f09289676fbf8edf140cf946a969d91e5ca90565115e63d5c7a6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 488

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

