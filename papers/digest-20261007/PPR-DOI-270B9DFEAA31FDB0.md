---
type: paper
provenance: external-literature
paper_id: PPR-DOI-270B9DFEAA31FDB0
title: "Modeling Latent Disturbances for Robust Decision-Making in World Models"
authors: ["Junwon Seo", "Andrea Bajcsy"]
year: 2026
doi: "10.48550/arxiv.2610.07599"
doi_type: arxiv-repository-doi
arxiv: "2610.07599v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07599"
latest_url: "https://arxiv.org/abs/2610.07599"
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
categories: ["cs.RO", "cs.AI", "cs.LG"]
primary_category: "cs.RO"
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a"
datacite_json_sha256: "af862542cb8deed705d8639f039591222a8b260adcdd38318e5c1d3194ff9eab"
arxiv_abs_html_sha256: "3e07e77633f04c048bdbaedd3810d90e04c352b2323d26d31e662ce0a73fde59"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Modeling Latent Disturbances for Robust Decision-Making in World Models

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

- `Digest: October 7`; ledger line 382; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Modeling Latent Disturbances for Robust Decision-Making in World Models** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Models a latent-space disturbance as a perturbation to the learned latent dynamics that induces pessimistic but plausible transitions: a set of plausible latent dynamics is built from a dynamics-aware similarity metric plus out-of-distribution detection, calibrated with conformal prediction, and optimized jointly with robust robot actions through game-theoretic optimization. The authors report controlled simulation experiments supporting robust decision-making directly in world-model latent spaces, and hardware experiments with a Franka manipulator reducing failures by 70% in safety filtering and 54% in sampling-based policy steering. ([abstract](https://arxiv.org/abs/2610.07599))
- `Digest: October 7` relevance and boundary cell (verbatim): Relevant to 9D's latent-world-model interest: it makes uncertainty in learned latent dynamics explicit and calibrated for robust control rather than implicit. Abstract-only: simulation-to-hardware carryover, calibration costs, and comparisons against strong calibrated baselines are not established. ([abstract](https://arxiv.org/abs/2610.07599))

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

- Current record page: https://arxiv.org/abs/2610.07599
- Versioned PDF: https://arxiv.org/pdf/2610.07599v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-05.xml` (SHA-256 `834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07599 (captured bytes SHA-256 `af862542cb8deed705d8639f039591222a8b260adcdd38318e5c1d3194ff9eab`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 382

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

