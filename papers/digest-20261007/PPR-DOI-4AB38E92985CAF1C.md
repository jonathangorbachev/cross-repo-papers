---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4AB38E92985CAF1C
title: "Behavioral Guarantees for Proxy-Based Unlearning"
authors: ["Virgile Dine", "Teddy Furon"]
year: 2026
doi: "10.48550/arxiv.2605.10680"
doi_type: arxiv-repository-doi
arxiv: "2605.10680v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.10680"
latest_url: "https://arxiv.org/abs/2605.10680"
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
digest_date: October 7
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb"
datacite_json_sha256: "1f0e3d568b1264f064ef34c629b50a6d429ca79d40646d7c672c72b16e2269c7"
arxiv_abs_html_sha256: "20f06f361c9bc6a3c8e79a9ddd26cdb1c5b9eee1aaa73f700163cdb8d177c9f3"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Behavioral Guarantees for Proxy-Based Unlearning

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

- `Digest: October 7`; ledger line 420; section: Robot datapoint value and model-relative learnability; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **Behavioral Guarantees for Proxy-Based Unlearning** · P3
- `Digest: October 7` status/evidence cell (verbatim): Revision; v2; abstract
- `Digest: October 7` finding cell (verbatim): The authors propose a framework generalizing proxy-based unlearning by modeling approximate unlearning as constrained optimization whose solutions introduce a scaled unlearning signal derived from proxies of the posterior data distributions, with proved upper bounds on the Kullback-Leibler divergence of the unlearned model to the ideal posterior distribution of the retain data. The approach is experimentally validated over two forgetting scenarios as reaching the closest classifier to the model retrained from scratch. ([abstract](https://arxiv.org/abs/2605.10680))
- `Digest: October 7` relevance and boundary cell (verbatim): It is peripheral to the 9D topics: the retrain-from-scratch comparator and the focus on the behavioral effect of removing data share vocabulary with attribution and influence work, but the abstract makes no datapoint-value, memory or learning-dynamics claim. Abstract-only: dataset names, base models, evaluation metrics and comparator identities are unstated, so the reported closeness to retraining cannot be checked. ([abstract](https://arxiv.org/abs/2605.10680))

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

- Current record page: https://arxiv.org/abs/2605.10680
- Versioned PDF: https://arxiv.org/pdf/2605.10680v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-00.xml` (SHA-256 `5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.10680 (captured bytes SHA-256 `1f0e3d568b1264f064ef34c629b50a6d429ca79d40646d7c672c72b16e2269c7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 420

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

