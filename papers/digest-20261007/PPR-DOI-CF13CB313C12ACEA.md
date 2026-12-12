---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CF13CB313C12ACEA
title: "Computationally efficient goodness-of-fit tests through kernelized Stein discrepancy"
authors: ["Zhihan Huang", "Ziang Niu"]
year: 2025
doi: "10.48550/arxiv.2512.20007"
doi_type: arxiv-repository-doi
arxiv: "2512.20007v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2512.20007"
latest_url: "https://arxiv.org/abs/2512.20007"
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
categories: ["stat.ML", "cs.LG", "stat.ME"]
primary_category: "stat.ML"
digest_date: October 7
digest_section: "Energy-based datamodels and curriculum operators"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P3
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb"
datacite_json_sha256: "6e069feff5a888b718d39514fbd3da2d425a30ae45301f9563ae0284ba116a77"
arxiv_abs_html_sha256: "c0eda7d081f1a3d6915f4f01ab0982446cd89e23687db0566b09cd751a8a1e84"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Computationally efficient goodness-of-fit tests through kernelized Stein discrepancy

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

- `Digest: October 7`; ledger line 468; section: Energy-based datamodels and curriculum operators; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Computationally efficient goodness-of-fit tests through kernelized Stein discrepancy** · P3 †
- `Digest: October 7` status/evidence cell (verbatim): Revision; v3; abstract
- `Digest: October 7` finding cell (verbatim): The authors develop a semiparametric goodness-of-fit test based on the kernelized Stein discrepancy for models with intractable normalizing constants, establishing consistency and the asymptotic null distribution under general nuisance estimation and proposing an influence-adjusted wild bootstrap that requires neither refitting the model nor sampling from it. Across simulations from classical normality testing to models with intractable likelihoods the test is reported to deliver competitive or superior power at computational cost orders of magnitude lower than existing approaches, illustrated on a protein signaling network model for reverse-phase protein array data from lung adenocarcinoma tumors. ([abstract](https://arxiv.org/abs/2512.20007))
- `Digest: October 7` relevance and boundary cell (verbatim): It is peripheral to the 9D topics: the Stein-discrepancy machinery avoids normalizing constants, which connects only loosely to energy-based model diagnostics, and the abstract makes no energy-based, memory or learning-dynamics claim. Abstract-only: no power values, baseline identities or test-level details are given, so the claimed cost and power advantages cannot be checked. ([abstract](https://arxiv.org/abs/2512.20007))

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

- Current record page: https://arxiv.org/abs/2512.20007
- Versioned PDF: https://arxiv.org/pdf/2512.20007v3
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-00.xml` (SHA-256 `5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2512.20007 (captured bytes SHA-256 `6e069feff5a888b718d39514fbd3da2d425a30ae45301f9563ae0284ba116a77`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 468

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

