---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8C4FA0439DDD2F48
title: "ROK-FORTRESS: Measuring the Effect of Geopolitical Transcreation for National Security and Public Safety"
authors: ["Michael S. Lee", "Yash Maurya", "Drew Rein", "Bert Herring", "Jonathan Nguyen", "Kyungho Song", "Udari Madhushani Sehwag", "Jiyeon Cho", "Kaustubh Deshpande", "Yeongkyun Jang", "Jiyeon Joo", "Minn Seok Choi", "Evi Fuelle", "Christina Q. Knight", "Joseph Brandifino", "Max Fenkell"]
year: 2026
doi: "10.48550/arxiv.2605.14152"
doi_type: arxiv-repository-doi
arxiv: "2605.14152v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.14152"
latest_url: "https://arxiv.org/abs/2605.14152"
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
categories: ["cs.CL", "cs.AI", "cs.CR", "cs.CY"]
primary_category: "cs.CL"
digest_date: 2026-12-07
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "5416b02d807de986f2ce63f201eddf26dc248199cc5853dd2c306c0608888c7d"
datacite_json_sha256: "78bc2ef3d9f7951a6c86c98abc8026e9bf7e591bd2707830f258cdcb4fdad124"
arxiv_abs_html_sha256: "bf73998d8ce739e6c485f5a4cc48eb854ab951799486ec0d83c4b9e3a830b2e1"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# ROK-FORTRESS: Measuring the Effect of Geopolitical Transcreation for National Security and Public Safety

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

- `Digest: December 7`; ledger line 238; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **ROK-FORTRESS: Measuring the Effect of Geopolitical Transcreation for National Security and Public Safety** · P2
- `Digest: December 7` status/evidence cell (verbatim): Revision; v3; abstract; Mon listing
- `Digest: December 7` finding cell (verbatim): Introduces ROK-FORTRESS, a bilingual English-Korean NSPS benchmark using a transcreation matrix and a three-judge LLM panel to decouple language from U.S.-versus-Korean geopolitical grounding and measure over-refusal. Across 14 frontier and Korean-optimized models, Korean variants show consistent suppression with the language effect about 2.65x the contextual effect, while stripping jailbreak wrappers reverses the larger open-source suppression effect and leaves a smaller persistent drop in closed-source models. ([abstract](https://arxiv.org/abs/2605.14152))
- `Digest: December 7` relevance and boundary cell (verbatim): Important multilingual safety evaluation design showing translation-only benchmarks conflate language cues, geopolitical context, and jailbreak-wrapper artifacts. Abstract-only: omits prompt counts, absolute ASR/refusal percentages, model identities, inter-judge agreement, and generalization beyond English-Korean. ([abstract](https://arxiv.org/abs/2605.14152))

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

- Current record page: https://arxiv.org/abs/2605.14152
- Versioned PDF: https://arxiv.org/pdf/2605.14152v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-00.xml` (SHA-256 `5416b02d807de986f2ce63f201eddf26dc248199cc5853dd2c306c0608888c7d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.14152 (captured bytes SHA-256 `78bc2ef3d9f7951a6c86c98abc8026e9bf7e591bd2707830f258cdcb4fdad124`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2605.14152.html` (SHA-256 `bf73998d8ce739e6c485f5a4cc48eb854ab951799486ec0d83c4b9e3a830b2e1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 238

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
