---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DECD49208F73C02F
title: "Detecting a Shift Is Not Enough: Exact Minimax Limits of Linear Representation Repair"
authors: ["Anuar Aimoldin", "Yankai Chen", "Ayana Mussabayeva", "Xue Liu"]
year: 2026
doi: "10.48550/arxiv.2610.08069"
doi_type: arxiv-repository-doi
arxiv: "2610.08069v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.08069"
latest_url: "https://arxiv.org/abs/2610.08069"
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
categories: ["cs.LG", "math.ST", "stat.ML"]
primary_category: "cs.LG"
digest_date: October 7
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "ee594e12483822fb31ead0f2a78bb9848cd39069e346688d91a8c94c8f15912b"
datacite_json_sha256: "780974e5fe2237b6a9d6a3b1e06387b3fd2142c2a7cfd834a24ec458edae00bb"
arxiv_abs_html_sha256: "56baa68ff1218f658effab4af4ce4af155cf5b7058f658975851926549cb7912"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Detecting a Shift Is Not Enough: Exact Minimax Limits of Linear Representation Repair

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

- `Digest: October 7`; ledger line 419; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **Detecting a Shift Is Not Enough: Exact Minimax Limits of Linear Representation Repair** · P2
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Casts removal of a mean shift between two data sources as a statistical decision problem and derives the exact finite-sample minimax risk over hard-distortion-budget linear maps, (d-k) E[1/(d+2J)] with J~Pois(kappa/2), attained by projecting out the mean calibration difference without knowing the calibration signal-to-noise ratio kappa or the noise scale. The authors report a detection-repair gap - detection needs only kappa >> sqrt(d), whereas removing a fixed fraction at constant distortion needs kappa of order d - and that on paired clinical and wearable sleep EEG the formula predicts the device shift left in new participants. ([abstract](https://arxiv.org/abs/2610.08069))
- `Digest: October 7` relevance and boundary cell (verbatim): Provides exact detectability and calibration-budget theory bearing on the 9D concern with resolution limits - how much calibration a correction needs, and whether a shortfall calls for a better method, more recordings, or more participants - and bounds what standard linear concept erasers (MP, SAL, LEACE) leave on fresh data. Abstract-only: no derivation or dataset detail beyond the sleep-EEG illustration is given, so the theory's tightness for 9D settings is unverified. ([abstract](https://arxiv.org/abs/2610.08069))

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

- Current record page: https://arxiv.org/abs/2610.08069
- Versioned PDF: https://arxiv.org/pdf/2610.08069v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-07.xml` (SHA-256 `ee594e12483822fb31ead0f2a78bb9848cd39069e346688d91a8c94c8f15912b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.08069 (captured bytes SHA-256 `780974e5fe2237b6a9d6a3b1e06387b3fd2142c2a7cfd834a24ec458edae00bb`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 419

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

