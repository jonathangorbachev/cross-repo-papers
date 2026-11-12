---
type: paper
provenance: external-literature
paper_id: PPR-DOI-256EFE71688ACC10
title: "MotionBench-XAI: Benchmarking What Shapes Shapley Explanations in Spatiotemporal Machine Learning"
authors: ["Mathilde Papillon", "Louisa Cornelis", "Nina Miolane"]
year: 2026
doi: "10.48550/arxiv.2611.08797"
doi_type: arxiv-repository-doi
arxiv: "2611.08797v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.08797"
latest_url: "https://arxiv.org/abs/2611.08797"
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
digest_date: 2026-11-09
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b"
datacite_json_sha256: "c011eb5a2395f4af502fc8e01376151175dc4c3d4ba7048177a8a0cf7919362b"
arxiv_abs_html_sha256: "78d4aac8b8351fc7692a9e0611ccb69b26cd416731d59905fbe4eb8a58f69411"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# MotionBench-XAI: Benchmarking What Shapes Shapley Explanations in Spatiotemporal Machine Learning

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

- `Digest: November 9`; ledger line 309; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **MotionBench-XAI: Benchmarking What Shapes Shapley Explanations in Spatiotemporal Machine Learning** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): Across five synthetic datasets with exact Shapley ground truths and three real datasets, grouping features into players mattered more than the imputer: on skel+gait, KS-VAEAC EC3 fell from 0.87 with temporal players to 0.22 with spatial players. On CARE-PD temporal players the two no-oracle metrics disagreed, with faithfulness picking KS-Marginal (0.96 and 0.95 for models A and B) and PlayerAOPC picking KS-Mean (0.29 and 0.35). ([full text](https://arxiv.org/pdf/2611.08797v1))
- `Digest: November 9` relevance and boundary cell (verbatim): The benchmark decisive result for 9D is that no-oracle attribution metrics can disagree on the same explanations, so an attribution score not checked against a known game cannot certify a data decision. It measures explanation quality only and reports no data-selection or retraining outcome. ([full text](https://arxiv.org/pdf/2611.08797v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- on skel+gait, KS-VAEAC, game-matched EC3, temporal vs spatial players — 0.87 with temporal players vs 0.22 with spatial players (p. 8): "KS-VAEAC’s EC3 falls from 0.87 for temporal players to 0.22 for spatial players (Table 4a)."
- non-periodic synthetic datasets, game-matched grading, temporal and spatial players — KS-VAEAC lowest EC3 on every non-periodic dataset; KS-Flow trails by 0.10-0.29 (p. 8): "Under game-matched grading, KS-VAEAC reaches the lowest EC3 among the displayed methods
on every non-periodic dataset at temporal and spatial players (Tables 3 and 4a). KS-Flow trails it
by 0.10–0.29 on the same columns."
- joint×window cells (20-68 players), skeleton and burr — learned-imputer advantage over KS-Marginal disappears; differences at most 0.005 (p. 8): "At joint×window cells, the learned-imputer advantage over
KS-Marginal disappears on skeleton and burr: differences are at most 0.005, below the target
variability reported in Appendix D."
- skeleton joint×window cells, 68 players, conditional target — target budget 8,192 -> 32,768 coalitions reduces EC3 disagreement from about 0.12 to about 0.03 (p. 8): "For skeleton cells
(M =68), increasing the target budget from 8,192 to 32,768 coalitions reduces conditional-target
disagreement from EC3 ≈ 0.12 to ≈ 0.03 (Appendix D)."
- KS-Zero, temporal players, gauss dataset — EC3 0.00 game-matched vs 0.25 against the conditional target (p. 8): "Its temporal EC3 on gauss is 0.00 under
game-matched grading but 0.25 when graded against the conditional target (Appendix C)."
- CARE-PD temporal players, models A and B, no oracle — faithfulness: KS-Marginal 0.96 and 0.95; PlayerAOPC: KS-Mean 0.29 and 0.35 (p. 9): "On CARE-PD temporal players, faithfulness assigns the highest score
to KS-Marginal (0.96 and 0.95 on models A and B; Table 5a), while PlayerAOPC ranks KS-Mean
highest (0.29 and 0.35; Table 5b)."

- Boundary (search pipeline): Does not show that any attribution method improves a downstream data decision (selection, curation or retraining); real-data results are metric-dependent and checkpoint-specific; the synthetic ground truths cover only Gaussian and copula families, so the ranking need not transfer to articulated or discrete-event data.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.08797v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.08797
- Versioned PDF: https://arxiv.org/pdf/2611.08797v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-14.xml` (SHA-256 `571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08797 (captured bytes SHA-256 `c011eb5a2395f4af502fc8e01376151175dc4c3d4ba7048177a8a0cf7919362b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 309

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

