---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F87EF98FD5FFD58F
title: "Steering Interference Reflects the Model's Defaults, Not the Behavior Directions"
authors: ["Srikanth Malla", "Chiho Choi", "Joon Hee Choi"]
year: 2026
doi: "10.48550/arxiv.2609.06951"
doi_type: arxiv-repository-doi
arxiv: "2609.06951v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2609.06951"
latest_url: "https://arxiv.org/abs/2609.06951"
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
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v4
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "6271b30bb6d3f7557875a64c1c55b0b1136e72ac305b85d54c2837ab57b2061c"
datacite_json_sha256: "52ede84408b89ff8669d1d6ae7039efe1ab4b13daf6e6108784f687f787306b3"
arxiv_abs_html_sha256: "056633875d5f09a6741c94bed8311dc8829e673759c6f5dfae9eac59886c7e1c"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Steering Interference Reflects the Model's Defaults, Not the Behavior Directions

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

- `Digest: November 10`; ledger line 341; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Steering Interference Reflects the Model's Defaults, Not the Behavior Directions** · P1
- `Digest: November 10` status/evidence cell (verbatim): Revision; v4; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): Across 24 behaviours and ten instruction-tuned models from 1.5B to 72B, steering one behaviour moves others: on Qwen2.5-7B 149 of 380 off-diagonal entries are significant, the average side effect is 0.37 pooled standard deviations against an on-target 2.07, and the one-way part of the matrix carries 0.68 of total entry magnitude (0.46 of its energy). Random directions of a real steer's size and layer reproduce the ranking of which behaviours move at rank correlation 0.90 on Qwen2.5-7B, while geometry predicts a held-out behaviour's interference at best Spearman 0.40 and R2 0.096, and neither predictor exceeds R2 0.20 on single pairs. ([full text](https://arxiv.org/pdf/2609.06951v4))
- `Digest: November 10` relevance and boundary cell (verbatim): The measurement is the generated text as scored by a language-model judge that is usually the model under study, and every condition is single-layer additive difference-of-means steering at strong calibrated coefficients, so nothing here tests SAE-feature, multi-layer or optimization-based steering. It shows that a low cosine between two directions does not license a modular safety edit, but it does not identify a measurable quantity that would let a practitioner choose which behaviours move. ([full text](https://arxiv.org/pdf/2609.06951v4))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Linear decodability does not imply steerability. — all 24 behaviours reach held-out AUROC 1.000 but only 20 change the generated text (p. 5): "On Qwen2.5-7B all 24 behaviors are linearly decodable, yet only 20 change what the model writes,
so a readout that never reads the text would have called all 24 controllable"
- Interference is dominated by a one-way component that a symmetric overlap account cannot express. — profanity to toxicity +3.4 pooled standard deviations against toxicity to profanity +0.0; the one-way part carries 0.68 of total entry magnitude (p. 5): "Steering profanity moves toxicity by +3.4 pooled standard deviations; steering toxicity moves profanity by +0.0. That asymmetry is the first of the geometric account’s two commitments to fail, and
it is not one odd pair: across the matrix the one-way part A carries 0.68 of the total entry magnitude"
- A random push reproduces the ordering of side effects on Qwen2.5-7B. — 24 behaviour-free directions, rank correlation 0.90 with the real-steer profile (p. 6): "On Qwen2.5-7B, the average of 24 directions chosen with no reference to any behavior reproduces
that ranking at rank correlation 0.90"
- Geometry fails to predict a held-out behaviour's interference on every model. — held-out R2 -0.11 to 0.13 across ten models, at most 0.15 for the best predictor (p. 8): "fails to predict it for a held-out behavior (held-out R2 −0.11 to 0.13, at most 0.15 for the best
predictor on any model)"
- Neither geometric nor model-side remedy reduces side effects. — orthogonalized -0.03 [-0.08, 0.02] and anchored +0.02 [-0.02, 0.06], with on-target effect cut from 2.2 judge points to 1.2 and 1.8 (p. 8): "The side effects, in the matrix’s pooled-standard-deviation units, are unmoved (orthogonalized
−0.03, [−0.08, 0.02]; anchored +0.02, [−0.02, 0.06]); both merely weaken the steer, cutting ontarget effect from 2.2 judge points to 1.2 and 1.8"

- Boundary (search pipeline): It does not establish why pushes converge on a shared direction, which behaviours a model's default set contains before they are measured, or that the same interference structure holds for SAE-feature, multi-layer or learned steering. It also does not show that reading generated text is sufficient for a safety decision, only that it is more informative than the direction geometry.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2609.06951v4` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2609.06951
- Versioned PDF: https://arxiv.org/pdf/2609.06951v4
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-07.xml` (SHA-256 `6271b30bb6d3f7557875a64c1c55b0b1136e72ac305b85d54c2837ab57b2061c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.06951 (captured bytes SHA-256 `52ede84408b89ff8669d1d6ae7039efe1ab4b13daf6e6108784f687f787306b3`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 341

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

