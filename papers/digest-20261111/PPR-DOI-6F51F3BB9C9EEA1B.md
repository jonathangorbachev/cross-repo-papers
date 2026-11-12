---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6F51F3BB9C9EEA1B
title: "Fermat ProbCover: Coverage-Based Active Learning on Fermat Distance Graphs"
authors: ["Gokul Bhusal", "Delanna Do", "Kevin Miller", "Ekaterina Merkurjev", "Stephan Wojtowytsch"]
year: 2026
doi: "10.48550/arxiv.2611.13448"
doi_type: arxiv-repository-doi
arxiv: "2611.13448v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13448"
latest_url: "https://arxiv.org/abs/2611.13448"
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
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092"
datacite_json_sha256: "72a528d6f63936bd6ea87003a58a76cac98f7d8bb0284e1012c0ede43f74f43b"
arxiv_abs_html_sha256: "1fad54262c144e8f5d8be61598b62584719c1cfdab0a3e57445ea460c9099ad8"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Fermat ProbCover: Coverage-Based Active Learning on Fermat Distance Graphs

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

- `Digest: November 11`; ledger line 264; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Fermat ProbCover: Coverage-Based Active Learning on Fermat Distance Graphs** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): PC-Fermat replaces the Euclidean coverage neighborhoods of ProbCover with neighborhoods defined by a Fermat distance, computed on a weighted Euclidean neighborhood graph with a truncated shortest-path algorithm. The authors give sufficient conditions under which the truncated construction exactly preserves the Fermat coverage of the complete graph, and report that on eight classification datasets across varying labeling budgets, with emphasis on the very low-budget regime, PC-Fermat outperforms several existing active learning methods on the majority of the datasets. ([abstract](https://arxiv.org/abs/2611.13448))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a direct comparator for data selection under a fixed labeling budget: coverage in a data-adaptive metric is the set-level, redundancy-aware side of the value question 9D asks, and the low-budget regime is where uncertainty scoring is reported to fail. Abstract-only: the abstract reports only a majority-of-datasets win with no budget values, no per-dataset margins and no size-matched random-subset control, so no closed-loop or retraining benefit follows. ([abstract](https://arxiv.org/abs/2611.13448))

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

- Current record page: https://arxiv.org/abs/2611.13448
- Versioned PDF: https://arxiv.org/pdf/2611.13448v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-28.xml` (SHA-256 `311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13448 (captured bytes SHA-256 `72a528d6f63936bd6ea87003a58a76cac98f7d8bb0284e1012c0ede43f74f43b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 264

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

