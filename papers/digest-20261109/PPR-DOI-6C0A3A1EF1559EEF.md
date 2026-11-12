---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6C0A3A1EF1559EEF
title: "DexDICE: Reconciling Safety and Performance via Dual-Expert Offline Imitation Learning"
authors: ["Seokin Seo", "Sung Kuk Shyn", "Minji Seo", "Yisoo Lee", "Jongmin Lee", "Hongseok Yang", "Kee-Eung Kim"]
year: 2026
doi: "10.48550/arxiv.2611.09433"
doi_type: arxiv-repository-doi
arxiv: "2611.09433v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09433"
latest_url: "https://arxiv.org/abs/2611.09433"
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
digest_date: 2026-11-09
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "2c9980fca82408fbe503857eba8053519a18b2d2a9c06ecfe37648b6771f95c0"
datacite_json_sha256: "0eb43a79b343dd0db2f8603ee3ba3c44cf694cbbaf269b663193dbff34d4cfc2"
arxiv_abs_html_sha256: "83092dbc04b4c8a97f8fab12a360ea3d3475e615b2aba08b7afb14e6f2da84d9"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# DexDICE: Reconciling Safety and Performance via Dual-Expert Offline Imitation Learning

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

- `Digest: November 9`; ledger line 282; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **DexDICE: Reconciling Safety and Performance via Dual-Expert Offline Imitation Learning** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): DexDICE combines two complementary demonstration sources, safety-compliant but suboptimal demonstrations and high-return demonstrations that may violate safety guidelines, replacing conventional distribution constraints with safe support constraints inside a DICE-style offline learner. The authors prove that the ideal solution satisfying the constraint has zero unsafe-region visitation with high probability, and report gains on a re-curated DSRL benchmark and on a real-world mobile-robot navigation task trained directly from human teleoperation. ([abstract](https://arxiv.org/abs/2611.09433))
- `Digest: November 9` relevance and boundary cell (verbatim): It reframes demonstration value as conditional on a constraint: the same trajectory is useful or harmful depending on which support region the learner is allowed to visit, a testable variant of per-datapoint value for 9D curation. Abstract-only: no dataset sizes, baseline list or safety-violation rates are given, and the theorem concerns the ideal constrained solution rather than a trained finite-sample policy. ([abstract](https://arxiv.org/abs/2611.09433))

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

- Current record page: https://arxiv.org/abs/2611.09433
- Versioned PDF: https://arxiv.org/pdf/2611.09433v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-16.xml` (SHA-256 `2c9980fca82408fbe503857eba8053519a18b2d2a9c06ecfe37648b6771f95c0`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09433 (captured bytes SHA-256 `0eb43a79b343dd0db2f8603ee3ba3c44cf694cbbaf269b663193dbff34d4cfc2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 282

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

