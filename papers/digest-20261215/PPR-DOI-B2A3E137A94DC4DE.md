---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B2A3E137A94DC4DE
title: "Do Reasoning Models Learn When to Revise, or Only How Often?"
authors: ["Weihan Li", "Shenghao Jiang", "Yuhan Song", "Xiaofeng Lin", "Tianshi Zheng"]
year: 2026
doi: "10.48550/arxiv.2612.21468"
doi_type: arxiv-repository-doi
arxiv: "2612.21468v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21468"
latest_url: "https://arxiv.org/abs/2612.21468"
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
arxiv_api_bytes_sha256: "c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c"
datacite_json_sha256: "4c0c605ea693b09e245548e2f88197ce0d4782ddeb1adb6ad5ddd06089ee9c1d"
arxiv_abs_html_sha256: "d3dc09633f51249fe66031ee8b88c818ce20dd762b3bc59f8eb789b896225da9"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Do Reasoning Models Learn When to Revise, or Only How Often?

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

- `Digest: December 15`; ledger line 170; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Do Reasoning Models Learn When to Revise, or Only How Often?** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Across 45 stage evaluations spanning six model lineages up to 32B parameters on arithmetic word problems, Countdown, RL training problems, and alternative prompt formats, Table 1's 16-stage silent-error comparison at distance 0 on word problems shows every imitation stage (SFT or distillation) raises error discrimination by a factor of 1.4 to 3.7, whereas DPO fails on silent errors (ratios 0.98 and 0.86) and outcome-reward RL reaches at most 1.28 while shifting the criterion by up to 14 nat (though Olmo-3-7B-RL-Zero-Math reaches 1.33x to 1.52x at 17 to 70 tokens on its training problems). They trace this gap to habitual re-checking collapsing the value of knowing the state S from 0.042 (Qwen2.5-Math-1.5B) and 0.028 (Olmo-3-1025-7B) to within 0.01 of zero after imitation, and show on Olmo 3 base that hidden-state steering at readout-selected boundaries raises revise openers from 0% to 51% with a 0.4-point [-1.0, 1.8] accuracy shift versus 2.8 points [1.2, 4.7] from a written hint. ([full text](https://arxiv.org/pdf/2612.21468v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Reframes post-training diagnostics for reasoning and CoT monitoring by separating state-conditional timing (split) from overall reflection frequency (shift) and scale (sharpen), showing that written CoT—not hidden-state steering alone—mediates genuine error verification. Counterfactual pairs test injected single-step discrepancies rather than repeatable model misconceptions (where sensitivity is negative by 2.3 to 8.0 nat), visible text omits pages 9-37, and base steering/hint interventions are evaluated on Qwen2.5-Math-1.5B and Olmo-3-1025-7B word problems. ([full text](https://arxiv.org/pdf/2612.21468v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Imitation (SFT or distillation) consistently raises silent-error discrimination across all six lineages, outperforming DPO and outcome-reward RL. — 1.4 to 3.7x d′ ratio (p. 2): "Every imitation stage, whether supervised fine-tuning or distillation, produces a substantial split, raising error discrimination by a factor of 1.4 to 3.7."
- On Olmo 3 base's natural reasoning boundaries, SFT aligns revision log-odds with counterfactual revision value ten times more strongly than RL from the same base. — 9.4 vs. 0.9 nat per unit Δ (p. 5): "Per unit of ∆, imitation raises revision log-odds by 9.4 nat [7.1, 12.2] and outcome reward by 0.9 nat [0.6, 1.3], a tenth as much."
- Base models have positive value of knowing the state S before imitation, whereas S collapses within 0.01 of zero after imitation. — 0.042 and 0.028 before imitation (p. 6): "On Qwen2.5-Math-1.5B, S = 0.042 [0.028, 0.057] on word problems, and on the Olmo 3 base 0.028 [0.015, 0.039]."
- On Olmo 3 base, hidden-state steering at readout-selected states induces revision openers without improving accuracy, unlike a written hint. — 51% openers, 0.4 points accuracy (p. 7): "on the Olmo 3 base steering raises revise openers from 0% to 51%, yet accuracy moves by 0.4 points [−1.0, 1.8]."

- Boundary (search pipeline): Visible text omits middle pages 9-37 (including Proofreading Process proofs, Appendix C-G tables, and hosted-model details); opener-based log-odds miss checkpoints that phrase revisions with non-vocabulary openers (such as Open-Reasoner-Zero-32B), requiring a judge model on sampled continuations; and steering/hint interventions are reported on Qwen2.5-Math-1.5B, Olmo-3-1025-7B, and three thinking checkpoints on word problems.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.21468v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.21468
- Versioned PDF: https://arxiv.org/pdf/2612.21468v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-06.xml` (SHA-256 `c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.21468 (captured bytes SHA-256 `4c0c605ea693b09e245548e2f88197ce0d4782ddeb1adb6ad5ddd06089ee9c1d`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.21468.html` (SHA-256 `d3dc09633f51249fe66031ee8b88c818ce20dd762b3bc59f8eb789b896225da9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 170

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
