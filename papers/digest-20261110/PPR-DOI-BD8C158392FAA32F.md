---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BD8C158392FAA32F
title: "Shifting the Gradient: Understanding How Defensive Training Methods Protect Language Model Integrity"
authors: ["Satchel Grant", "Victor Gillioz", "Jake Ward", "Thomas McGrath"]
year: 2026
doi: "10.48550/arxiv.2604.16423"
doi_type: arxiv-repository-doi
arxiv: "2604.16423v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2604.16423"
latest_url: "https://arxiv.org/abs/2604.16423"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "267902b2127040df2b60c04a4519feafe7d846ddbd5a29f16b385e7dc7dcb5a4"
datacite_json_sha256: "b17eb0db5573dcc78879826bb9991e91ec70f2969f08ee806686e4406dd66e91"
arxiv_abs_html_sha256: "367b263a42f23a35b55b91f51ef75b82961229443b51260656fb7b46750bc5df"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Shifting the Gradient: Understanding How Defensive Training Methods Protect Language Model Integrity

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

- `Digest: November 10`; ledger line 334; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Shifting the Gradient: Understanding How Defensive Training Methods Protect Language Model Integrity** · P1
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The paper compares positive preventative steering and inoculation prompting, two defensive training methods that add trait-inducing objects during training, behaviorally and mechanistically on the acquisition of an evil persona by Qwen2.5-7B-Instruct, replicating key measurements across six traits and four models. It reports that PPS induces a concentrated activation-gradient change that flips the trait-direction signal from amplifying to attenuating while IP changes the gradient diffusely toward zero, that gradient manipulations make this direction causally relevant to trait acquisition, and that PPS also reduces pre-existing trait expression while IP does so only modestly. ([abstract](https://arxiv.org/abs/2604.16423))
- `Digest: November 10` relevance and boundary cell (verbatim): A model case for the durability question: two interventions that both prevent trait acquisition are shown to act through different gradient geometry and to differ on pre-existing behaviour, so the defence having worked is not a single mechanism. Abstract-only: effect sizes, the measurement instruments for each trait and whether the gradient manipulation transfers beyond the reported traits are not given, so the causal claim is bounded to the reported manipulation. ([abstract](https://arxiv.org/abs/2604.16423))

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

- Current record page: https://arxiv.org/abs/2604.16423
- Versioned PDF: https://arxiv.org/pdf/2604.16423v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-03.xml` (SHA-256 `267902b2127040df2b60c04a4519feafe7d846ddbd5a29f16b385e7dc7dcb5a4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2604.16423 (captured bytes SHA-256 `b17eb0db5573dcc78879826bb9991e91ec70f2969f08ee806686e4406dd66e91`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 334

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

