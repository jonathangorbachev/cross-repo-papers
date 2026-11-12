---
type: paper
provenance: external-literature
paper_id: PPR-DOI-21D05B95C6BBBCEE
title: "We Should Distinguish Unlearning From Untraining"
authors: ["Eleni Triantafillou", "Ahmed Imtiaz Humayun", "Monica Ribero", "Alexander Matt Turner", "Michael C. Mozer", "Georgios Kaissis"]
year: 2026
doi: "10.48550/arxiv.2604.07962"
doi_type: arxiv-repository-doi
arxiv: "2604.07962v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2604.07962"
latest_url: "https://arxiv.org/abs/2604.07962"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d"
datacite_json_sha256: "0963de547d85229b8067a4c2abb70677caca62cee5e93cf4a7d573d92469086c"
arxiv_abs_html_sha256: "3f20c31ef20f0633568f8c0b97f424cf319705b22fd1a77dd5a1ad4f99d59f9c"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# We Should Distinguish Unlearning From Untraining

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

- `Digest: November 10`; ledger line 302; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **We Should Distinguish Unlearning From Untraining** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The position paper argues that machine unlearning conflates two problems: untraining, which aims to reverse the influence a specific forget set had during training, and unlearning, which aims to remove the influence of the entire subdistribution those examples were sampled from, and hence of the concept or behaviour they represent. It argues the missing distinction produces inappropriate metrics and baselines and misread results, and maps existing problem settings onto the two notions. ([abstract](https://arxiv.org/abs/2604.07962))
- `Digest: November 10` relevance and boundary cell (verbatim): A clean statement of two different targets for influence removal, which is exactly the specification question behind any per-datapoint influence or datamodel estimate used to decide about training data. Abstract-only: the technical definitions, the mapping of settings and any empirical validation are not given, so it cannot establish that the two problems need different algorithms rather than different evaluation sets. ([abstract](https://arxiv.org/abs/2604.07962))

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

- Current record page: https://arxiv.org/abs/2604.07962
- Versioned PDF: https://arxiv.org/pdf/2604.07962v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-02.xml` (SHA-256 `bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2604.07962 (captured bytes SHA-256 `0963de547d85229b8067a4c2abb70677caca62cee5e93cf4a7d573d92469086c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 302

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

