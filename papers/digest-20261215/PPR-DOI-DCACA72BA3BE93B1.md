---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DCACA72BA3BE93B1
title: "One Model, Two Verdicts: When GRPO Sharpens and When It Expands, Measured Against Exact Luck Baselines"
authors: ["Zhenhao Zhang", "Hancen Fan", "Xinyi Yang"]
year: 2026
doi: "10.48550/arxiv.2612.19439"
doi_type: arxiv-repository-doi
arxiv: "2612.19439v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.19439"
latest_url: "https://arxiv.org/abs/2612.19439"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-15
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "86317e1c9a7788b050ccb4663605c9e05ed5777efce20865e0f45a432a50e882"
datacite_json_sha256: "cd5ec5b272719f530eeb4a4e4d9f82a8977cc7580386e00d3813b72872dd62c0"
arxiv_abs_html_sha256: "4fad362bf44f069aeec506da8cf6ec3b82aabf6a6e25c1ce4515f0935e11c948"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# One Model, Two Verdicts: When GRPO Sharpens and When It Expands, Measured Against Exact Luck Baselines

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

- `Digest: December 15`; ledger line 164; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **One Model, Two Verdicts: When GRPO Sharpens and When It Expands, Measured Against Exact Luck Baselines** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): On 500 4-number Countdown problems with Qwen3-0.6B trained under one GRPO recipe (lr 1e-6, G = 8, 400 steps) and evaluated up to n = 2,048 samples per problem, an answer-only prompt (64-token cap) raises seed-0 pass@1 from 0.025 to 0.117 but drops pass@1024 from 0.360 to 0.140 with the base certified ahead from k = 18 (17–20 across seeds at n = 256; k = 21 in seed 1 at n = 2,048), whereas a reasoning prompt (1,024-token cap) lifts seed-0 pass@1 from 0.166 to 0.422 and pass@1024 from 0.743 to 0.862 with GRPO certified ahead up to k = 1,024 against the identically decoded base at both T = 0.6 and T = 1.0. Candidate extraction attributes 88% of the reasoning log pass@1 gain across seeds to persistence (12.3 vs. 3.4 candidates in seed 0, 8.3–12.3 across seeds) versus 10% to proposal quality and 2% to format, while an exact target-blind prior sampler reaches pass@512 = 0.854 and overtakes the strongest trained model (0.833) from k = 512 at default decoding. ([full text](https://arxiv.org/pdf/2612.19439v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Establishes an evaluation standard for RLVR post-training claims by demonstrating that opposite pass@k verdicts (sharpening vs. expansion) arise from how a sample allocates search within a prompt format and token cap, and that large-k gains can fall below target-blind guessing. Bounded to a single synthetic arithmetic task (Countdown) on small non-thinking Qwen3 models (0.6B and 1.7B), one prompt per format, one learning rate, one algorithm (with KL, group-size, DAPO-loss, cap, and step ablations), k <= 1,024 at n = 2,048, and per-sample rather than equal-token cross-mode comparisons. ([full text](https://arxiv.org/pdf/2612.19439v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Answer-only GRPO collapses onto a modal answer and loses to base from k = 18 — pass@1: 0.025 -> 0.117; pass@1024: 0.360 -> 0.140; base ahead from k = 18 (p. 5): "GRPO raises pass@1 from 0.025 to 0.117 and lowers pass@1024 from 0.360 to 0.140; the curve is flat from pass@16 on, and 0.94 of a problem’s samples fall on its modal answer (base 0.23)."
- Reasoning-prompt GRPO lifts pass@k across the full curve up to k = 1,024 — pass@1: 0.166 -> 0.422; pass@1024: 0.743 -> 0.862 (certified ahead all k <= 1,024) (p. 5): "The same recipe raises pass@1 from 0.166 to 0.422 (strict 0.100 to 0.422) and pass@1024 from 0.743 to 0.862."
- Persistence dominates the reasoning pass@1 gain over proposal quality and format — 88% persistence (0.77), 10% proposal (0.08), 2% format (0.02) (p. 7): "The terms are 0.02, 0.77 and 0.08 over the seeds (Figure 5, right); that is, 88% from persistence, 10% from better proposals and 2% from format."
- Target-blind prior sampler overtakes the strongest trained model at k = 512 — prior sampler 0.854 vs. trained model 0.833 at k = 512 (T = 0.6) (p. 4): "The strongest trained model is ahead of the prior sampler at k = 256 (0.802) and behind it at k = 512 (0.833)."

- Boundary (search pipeline): Because the reasoning model uses ~12.3 candidates (and 56% of samples hit the 1,024-token cap) while the answer-only model uses 1 candidate in <= 64 tokens, per-sample pass@k conflates sampling unit with token budget, and the target-blind prior sampler already exceeds pass@512 = 0.854 on 4-number Countdown; additionally, the answer-only Qwen3-1.7B base produced 0 answers within 64 tokens (100% cut), making that scale comparison ahead by construction.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.19439v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.19439
- Versioned PDF: https://arxiv.org/pdf/2612.19439v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-03.xml` (SHA-256 `86317e1c9a7788b050ccb4663605c9e05ed5777efce20865e0f45a432a50e882`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.19439 (captured bytes SHA-256 `cd5ec5b272719f530eeb4a4e4d9f82a8977cc7580386e00d3813b72872dd62c0`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.19439.html` (SHA-256 `4fad362bf44f069aeec506da8cf6ec3b82aabf6a6e25c1ce4515f0935e11c948`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 164

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
