---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3CB796C4E7102E1C
title: "H-JEPA: End-to-End Learning of Hierarchical World Models for Visual Planning"
authors: ["Wancong Zhang", "Basile Terver", "Michael Rabbat", "Yann LeCun", "Randall Balestriero"]
year: 2026
doi: "10.48550/arxiv.2610.06805"
doi_type: arxiv-repository-doi
arxiv: "2610.06805v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.06805"
latest_url: "https://arxiv.org/abs/2610.06805"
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
categories: ["cs.LG", "cs.RO"]
primary_category: "cs.LG"
digest_date: October 6
digest_section: "Robotics and world models"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "ed1b67f068b08f81f9da057b9a55cd1b34eee9461eaae7ee49237fe03b9becce"
datacite_json_sha256: "590bb4bfd0b1a5fbc4ffd9bb05576ff4a50650dc4ca787443e31d389e455a2e8"
arxiv_abs_html_sha256: "927e4fc54c455ae33a3a1b13c45d85d6d5fd076cc01e22f8e4a73675966e1005"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# H-JEPA: End-to-End Learning of Hierarchical World Models for Visual Planning

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label.
> The paper text, tables, figures, methods and results have **not** been audited for this note. The digest row is
> user-supplied triage by the digest author, not evidence and not a quotation from the paper. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- Digest date: October 6; section: Robotics and world models; priority: P1; review depth: targeted full text by digest author
- Digest title: H-JEPA: End-to-End Learning of Hierarchical World Models for Visual Planning
- Digest status/evidence cell: New; v1; targeted full text
- Digest finding: H-JEPA separates temporal hierarchy from goal-cost abstraction; simulation evaluation fixes settings before a separate 50-task set and reports three paired model/planner seeds. [H-JEPA](https://arxiv.org/html/2610.06805v1) Its stagewise AntMaze study reports 67% success for exploratory lower-level data plus coherent upper-level data versus 2% for the reverse assignment, while DROID evidence is offline path fidelity on 16 selected held-out clips. [H-JEPA](https://arxiv.org/html/2610.06805v1)
- Digest relevance and boundary: This is direct motivation for level- and training-state-relative data allocation, not evidence for a universal trajectory ranking; training is epoch-matched but optimizer steps and FLOPs are not matched across depths. [H-JEPA](https://arxiv.org/html/2610.06805v1) DROID needs inverse-dynamics action supervision and its xyz-path metric does not establish grasp or task completion; AntMaze additionally uses proprioception. [H-JEPA](https://arxiv.org/html/2610.06805v1) Proposed test: cross data type with hierarchy level at equal transitions, optimizer updates and training FLOPs, then evaluate independent closed-loop goals and later retention. [H-JEPA](https://arxiv.org/html/2610.06805v1)

The digest's finding and boundary cells are frozen user-supplied triage, reproduced for provenance. They are not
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

- Current record page: https://arxiv.org/abs/2610.06805
- Versioned PDF: https://arxiv.org/pdf/2610.06805v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-06.xml` (SHA-256 `ed1b67f068b08f81f9da057b9a55cd1b34eee9461eaae7ee49237fe03b9becce`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.06805 (captured bytes SHA-256 `590bb4bfd0b1a5fbc4ffd9bb05576ff4a50650dc4ca787443e31d389e455a2e8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 212

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

