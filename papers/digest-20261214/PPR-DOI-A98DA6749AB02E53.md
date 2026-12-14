---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A98DA6749AB02E53
title: "Token-Level Evidential Support Is Linearly Decodable from the Residual Stream"
authors: ["Bill Kay", "Bhaskarjit Sarmah", "Stefano Pasquali"]
year: 2026
doi: "10.48550/arxiv.2612.18702"
doi_type: arxiv-repository-doi
arxiv: "2612.18702v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18702"
latest_url: "https://arxiv.org/abs/2612.18702"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-12-14
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab"
datacite_json_sha256: "9670e43adf789eac3d43ae06f43fbe071e23ac36d745fc74ff1f277695faa3c8"
arxiv_abs_html_sha256: "442894095a9359bb1656667a74c5b67dd8aff086d2e06db7c2bafb2ef8a909cf"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Token-Level Evidential Support Is Linearly Decodable from the Residual Stream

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

- `Digest: December 14`; ledger line 137; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Token-Level Evidential Support Is Linearly Decodable from the Residual Stream** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): On 493 scorable two-part 10-K QA answers in Minitron-4B-Base, a layer-16 linear probe separates evidence-present from evidence-deleted tokens at 0.862 within-answer AUC ([0.841, 0.882]; pre-set bar 0.70; replicated at 0.852 at layer 21 in google/gemma-2-2b), localizes supported tokens at 0.545 IoU vs. 0.461 for next-token entropy, and on 488 matched answers leads entropy by +0.164 AUC per token (0.865 vs. 0.701) and +0.088 per part (0.904 vs. 0.816) and Lookback Lens by +0.077 per token (0.788). On a 150-item padded corpus (300 to 3,200 tokens), evidence-deleted declines drop from 57.3% to 9.3% while item-level probe depth stays at layer 16 ([16, 16] on 4 probed layers), and on 70 wrong-but-supported spans the probe's standardized score (+0.118 vs. +0.187 correct-supported; -0.413 withheld) stays near supported answers unlike sign-flipped entropy (+0.004 vs. +0.324). ([full text](https://arxiv.org/pdf/2612.18702v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Sharpens context-grounding interpretability and runtime monitoring by separating evidential availability from output correctness and showing a probe remains stable at 3,200-token lengths where model self-refusal collapses. However, it provides only a within-answer ranking rather than an absolute calibrated score because a pre-registered locality test failed (adding the other part's evidence shifts scores at 0.938 and 0.899 AUC), a slot-identity null failed (0.434 vs 0.5), and evaluations are restricted to at-least-three-digit integer 10-K answers in two small base models without cross-corpus transfer. ([full text](https://arxiv.org/pdf/2612.18702v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Within-answer linear probe AUC at layer 16 against the pre-declared 0.70 bar — 0.862 AUC [0.841, 0.882] (n = 493) (p. 1): "A linear probe on mid-network activations ranks the supported part’s tokens above the withheld part’s at 0.862 AUC, bootstrap interval [0.841, 0.882] over 493 answers, against a bar of 0.70 fixed before the data was collected."
- Probe advantage over Lookback Lens at the per-token unit on 488 matched answers — +0.077 AUC (0.865 vs 0.788) (p. 7): "The Lookback Lens, scored per token on these same 488 answers and transferred as the probe is, reaches 0.788, which the probe leads by a paired difference of +0.077 whose interval excludes zero."
- Drop in model refusal rate as padded document length grows from 300 to 3,200 tokens — 57.3% to 9.3% (p. 8): "Answers that decline to give a value fall from 57.3% to 9.3% as the document grows, while the supported control stays low throughout (Appendix B)."
- Failure of pre-registered locality test showing prompt-level evidence shifts a span's score — 0.938 and 0.899 AUC (target 0.5) (p. 9): "Holding a span’s own evidence present and adding the other part’s raises that span’s score, at 0.938 within-answer AUC against a declared target of 0.5; holding its own evidence absent and adding the other part’s raises it as well, at 0.899."

- Boundary (search pipeline): Greedy decoding is non-reproducible across runs (11.1% sequence divergence on the 1,500 aligned dense-sweep generations, which was also truncated at 1,579/1,668 leaving a 59:41 fit imbalance); the dense sweep was run on a different regenerated sample than the headline; and the four-layer padded-length grid is too coarse to resolve subtle depth shifts.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.18702v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.18702
- Versioned PDF: https://arxiv.org/pdf/2612.18702v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-02.xml` (SHA-256 `28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.18702 (captured bytes SHA-256 `9670e43adf789eac3d43ae06f43fbe071e23ac36d745fc74ff1f277695faa3c8`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.18702.html` (SHA-256 `442894095a9359bb1656667a74c5b67dd8aff086d2e06db7c2bafb2ef8a909cf`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 137

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
