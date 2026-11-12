---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EC96859275DF7BDB
title: "Few-Shot Residual Adaptation of Pretrained Latent World Models"
authors: ["Jakub Suliga", "Pankhuri Vanjani", "Nisarga Nilavadi", "Wolfram Burgard", "Rudolf Lioutikov"]
year: 2026
doi: "10.48550/arxiv.2611.13592"
doi_type: arxiv-repository-doi
arxiv: "2611.13592v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13592"
latest_url: "https://arxiv.org/abs/2611.13592"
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
digest_date: 2026-11-11
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5"
datacite_json_sha256: "cbd0284186c5f512e76af3c938082f6b527b0a6330639cf2924e640dda4e806c"
arxiv_abs_html_sha256: "2dcd3407fd964c42a2ba77e46b3ff2f25fec2f130ee6630155b3f4c7b97ed8cd"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Few-Shot Residual Adaptation of Pretrained Latent World Models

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

- `Digest: November 11`; ledger line 230; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Few-Shot Residual Adaptation of Pretrained Latent World Models** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper learns self-supervised residual corrections from latent prediction errors and applies them both inside a frozen latent predictor and directly to its predicted latent state, without modifying pretrained weights or identifying the changed physical parameters. Under center-of-mass and friction shifts that reduce the frozen model's success to near zero, three interaction episodes recover 90% success under the center-of-mass shift and 100% under the modified friction on the real robot, and ablations show that correcting both sites beats single-site adaptation. ([abstract](https://arxiv.org/abs/2611.13592))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a useful test of what a frozen latent world model can absorb from very few interactions: the dual-site correction under a frozen-weight constraint is close to 9D's question of whether a persistent store can carry a change the weights cannot. Abstract-only: three episodes on one real robot under two shift types with no seed variation and no retraining or finetuning baseline cannot establish that the correction generalizes to unseen shifts or that it is not a general prediction-mismatch fix. ([abstract](https://arxiv.org/abs/2611.13592))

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

- Current record page: https://arxiv.org/abs/2611.13592
- Versioned PDF: https://arxiv.org/pdf/2611.13592v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-29.xml` (SHA-256 `15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13592 (captured bytes SHA-256 `cbd0284186c5f512e76af3c938082f6b527b0a6330639cf2924e640dda4e806c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 230

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

