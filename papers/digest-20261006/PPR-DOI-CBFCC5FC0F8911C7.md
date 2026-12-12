---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CBFCC5FC0F8911C7
title: "FLEX-WAM: Flexible Block-Causal World-Action Models for Long-Horizon Imagination and Planning"
authors: ["R. Khorrambakht", "Joseph Amigo", "Félix Lebel", "Leon Seetoo", "Jean Ponce", "Zhenzhen Li", "Ludovic Righetti"]
year: 2026
doi: "10.48550/arxiv.2610.05483"
doi_type: arxiv-repository-doi
arxiv: "2610.05483v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.05483"
latest_url: "https://arxiv.org/abs/2610.05483"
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
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
digest_date: October 6
digest_section: "Robotics and world models"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "97981db5581087734985854429ba20e199264dea17d2b436f2b7b383baa8f3e6"
datacite_json_sha256: "a93b5097dc5a6643dcfd425bfb72064adfeb0a02630cf47629c5916f1a513921"
arxiv_abs_html_sha256: "bdd5e7fbdb55d04d06e97b2a01cbd8239980ec07b3c636fc2d27876bbcf5c81c"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# FLEX-WAM: Flexible Block-Causal World-Action Models for Long-Horizon Imagination and Planning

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
- Digest title: FLEX-WAM: Flexible Block-Causal World-Action Models for Long-Horizon Imagination and Planning
- Digest status/evidence cell: New; v1; targeted full text
- Digest finding: FLEX-WAM combines block-causal cached generation with training-time regulation of action sensitivity; its OGBench table reports 80/100 imagined successes across five tasks, not closed-loop task execution. [FLEX-WAM](https://arxiv.org/html/2610.05483v1) OpenArm deployment collects prediction-versus-reality mismatches after two hours of play data, while retraining on those mismatches is explicitly future work. [FLEX-WAM](https://arxiv.org/html/2610.05483v1)
- Digest relevance and boundary: Treat FD elasticity as an action-responsiveness proxy, not a prospective training-value score: its PushT check uses a quasi-static stop-action counterfactual and DINO distance. [FLEX-WAM](https://arxiv.org/html/2610.05483v1) Training uses eight H100s for roughly four days per model, and latency comparisons use each baseline's native settings rather than equal denoising compute. [FLEX-WAM](https://arxiv.org/html/2610.05483v1) Proposed test: freeze the mismatch selector before collecting matched-budget random, high-prediction-error and action-sensitive subsets, then measure executed success and retention rather than imagined success. [FLEX-WAM](https://arxiv.org/html/2610.05483v1)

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

- Current record page: https://arxiv.org/abs/2610.05483
- Versioned PDF: https://arxiv.org/pdf/2610.05483v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-04.xml` (SHA-256 `97981db5581087734985854429ba20e199264dea17d2b436f2b7b383baa8f3e6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.05483 (captured bytes SHA-256 `a93b5097dc5a6643dcfd425bfb72064adfeb0a02630cf47629c5916f1a513921`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 208

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

