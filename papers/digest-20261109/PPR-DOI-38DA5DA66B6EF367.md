---
type: paper
provenance: external-literature
paper_id: PPR-DOI-38DA5DA66B6EF367
title: "Accuracy Is Not Value: Choosing Weak Supervisors by What the Student Inherits"
authors: ["Romano Li", "Xunfan Cai"]
year: 2026
doi: "10.48550/arxiv.2611.08959"
doi_type: arxiv-repository-doi
arxiv: "2611.08959v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.08959"
latest_url: "https://arxiv.org/abs/2611.08959"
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
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b"
datacite_json_sha256: "39459b9abfb487dea239208bd11184de95ed669f8f2e10330a73b7d7281d7490"
arxiv_abs_html_sha256: "399adef982e50d0d476571049aeae68fde9509c7de132f08b11f76337d7f4e93"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Accuracy Is Not Value: Choosing Weak Supervisors by What the Student Inherits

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

- `Digest: November 9`; ledger line 300; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Accuracy Is Not Value: Choosing Weak Supervisors by What the Student Inherits** · P1
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): The student's risk depends on the transmitted error Gram, not the raw one: for a projection student with a fixed raw Gram of rank at most min{dS, d-perp}, risk can be any point of [A, A + w^T Sigma w], and raw-optimal weights can be arbitrarily worse than student-optimal weights in relative excess risk (Corollary 4.3). In a two-world construction with identical unlabeled data, supervisor 1's gain is -1 under f+ and 3 under f- (supervisor 2 the reverse) at the single-supervisor weights, while the student-optimal weights are (5/8, 3/8) and (3/8, 5/8), so no anchor-free procedure can choose correctly. ([full text](https://arxiv.org/pdf/2611.08959v1))
- `Digest: November 9` relevance and boundary cell (verbatim): This is population theory for one shared linear learner and squared loss: it tells 9D that a supervisor's or datapoint's value is not identified from unlabeled data without two finite-dimensional target projections, and it prices that gap in clean anchors. It does not test whether the same identification boundary holds for the nonlinear, adaptive students that 9D actually fine-tunes. ([full text](https://arxiv.org/pdf/2611.08959v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- A fixed raw error Gram does not determine student risk, and can leave the gain sign undetermined. — If rank Sigma <= min{dS, d-perp}, student risk covers all of [A, A + w^T Sigma w] and every point is attained (p. 5): "If rank Σ ≤ min{dS , d⊥ }, then for every fixed w ∈ Waff
RS (w) ∈ [A, A + w⊤ Σw],

G(w) ∈ [−A, w⊤ Σw − A],

and every point of these intervals is attained."
- Weighting supervisors by raw error inner products can be arbitrarily worse than the best weighting. — Arbitrarily large relative excess risk; stated in the abstract as a consequence of the transmitted-versus-raw gap (p. 1): "and weighting supervisors by them can be arbitrarily worse than the best weighting in relative excess risk."
- Two targets with identical unlabeled observations require opposite supervisor choices. — Supervisor 1 gain -1 under f+ and 3 under f-; optimal weights (5/8, 3/8) and (3/8, 5/8); anchor-free worst-world sign error at least 1/2 (p. 6): "In both worlds A = 1 and the clean student
beats every supervisor. Supervisor 1 has gain −1 under f+ and 3 under f− (supervisor 2 the reverse), and the
unique affine and simplex student-optimal weights are (5/8, 3/8) and (3/8, 5/8)."
- Selection cost is governed by the unresolved trace, not by the student's dimension. — Without structure dN = k <= m - 1; minimax rate Theta(sigma^2 dN / n) with lower-bound constant 3/256 (p. 9): "Without structure dN = k ≤ m − 1. Within the lower-bound class (v02 ≤ 2σ 2 ), affine selection thus
has minimax rate Θ(σ 2 dN /n) (lower-bound constant 3/256)."
- Known teacher structure improves the anchor term over unregularized stacking. — Residual regression E Reg = sigma^2 dN/(n - r - 1) versus stacking E Reg at least sigma^2 k/(n - k - 1) (p. 9): "(i) If f¯ ∈ span{zi }, residual regression has E Reg = σ 2 dN /(n − r − 1), and weak supervision with anchors
has risk Ragg + σ 2 dN /(n − r − 1); unregularized stacking has E Reg ≥ σ 2 k/(n − k − 1)."

- Boundary (search pipeline): Establishes an identification and label-cost theory for affine aggregation of weak supervisors under squared loss and one fixed linear learner; it does not establish the same decisions for adaptive, nonlinear or fine-tuned students, and it reports no real-data experiment. The anchor costs are minimax statements, not measured budgets for a specific dataset.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.08959v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.08959
- Versioned PDF: https://arxiv.org/pdf/2611.08959v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-14.xml` (SHA-256 `571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08959 (captured bytes SHA-256 `39459b9abfb487dea239208bd11184de95ed669f8f2e10330a73b7d7281d7490`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 300

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

