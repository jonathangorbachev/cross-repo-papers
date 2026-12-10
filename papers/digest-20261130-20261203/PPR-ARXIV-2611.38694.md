---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2611.38694
title: "Trajectory Replay in Sequential Flow Matching: Concentration & Coverage"
authors: ["Karan J. Andrade", "Felipe Tobar"]
year: 2026
doi: null
doi_type: null
arxiv: "2611.38694v1"
arxiv_version: v1
url: "https://arxiv.org/abs/2611.38694"
latest_url: "https://arxiv.org/abs/2611.38694"
identity_status: verified-arxiv-api-only
doi_identity_verified: false
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: arxiv-preprint
peer_review_status: not-established-by-arxiv-preprint
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["stat.ML", "cs.LG"]
primary_category: "stat.ML"
digest_date: 2026-12-03
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b"
datacite_json_sha256: "c450677fc41f198496df16da454089dce0499ec3ded6b75547adc6fd391a2f2b"
arxiv_abs_html_sha256: "2d4af7da83d013e7a8881a1678341e01ce2d5930438789f4f0fab279740dc25b"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Trajectory Replay in Sequential Flow Matching: Concentration & Coverage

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
- Identity note: verified against official arXiv export API and live abstract page; DataCite repository-DOI verification did not confirm exact match at capture time (`identity_status: verified-arxiv-api-only`), so the canonical ID uses `PPR-ARXIV-*`.

## Digest-reported triage (NOT verified by this note)

- `Digest: November 30–December 3`; ledger line 533; section: Model dynamics and physics; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Trajectory Replay in Sequential Flow Matching: Concentration & Coverage** · P3
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Characterizing when infinite-capacity sequential flow matching collapses from kernel regression into nearest-neighbour trajectory replay under Gaussian conditional paths, the authors analyze replay onset in high dimensions as a function of transition geometry and path choice, and prove constant-in-flow-time covariance traps the empirical velocity field inside the convex hull of stored velocity targets. Chaotic-system experiments validate the predicted concentration and coverage effects, while finite-capacity neural networks depart from the empirical minimiser through an open mechanism. ([abstract](https://arxiv.org/abs/2611.38694))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Clarifies memorization-versus-generalization dynamics in sequential flow matching, distinguishing replay concentration from target coverage. Abstract-only: lacks explicit dimensional or sample-size bounds, chaotic-system benchmark details, quantitative replay/coverage metrics, and a mechanistic account of finite-capacity network departures. ([abstract](https://arxiv.org/abs/2611.38694))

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

- Current record page: https://arxiv.org/abs/2611.38694
- Versioned PDF: https://arxiv.org/pdf/2611.38694v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-12.xml` (SHA-256 `58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b`)
- DataCite repository DOI query capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/datacite/2611.38694.json` (SHA-256 `c450677fc41f198496df16da454089dce0499ec3ded6b75547adc6fd391a2f2b`; not verified as DOI alias)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.38694.html` (SHA-256 `2d4af7da83d013e7a8881a1678341e01ce2d5930438789f4f0fab279740dc25b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 533

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes (DataCite unverified; arXiv-only canonical ID)
- [x] Current version and withdrawal status recorded
- [ ] DataCite DOI reconciliation pending
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
