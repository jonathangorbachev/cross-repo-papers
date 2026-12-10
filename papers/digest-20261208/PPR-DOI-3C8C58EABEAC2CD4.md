---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3C8C58EABEAC2CD4
title: "Beyond Chance: Measuring and Reducing Within-Task Forgetting in RLVR"
authors: ["Zhijie Xia", "Samuel Oliveira", "Haruto Tanaka", "A. Rupam Mahmood"]
year: 2026
doi: "10.48550/arxiv.2612.11064"
doi_type: arxiv-repository-doi
arxiv: "2612.11064v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11064"
latest_url: "https://arxiv.org/abs/2612.11064"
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
digest_date: 2026-12-08
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "660d83e7ffab341042f15a93eb70e200d01478bdc674722b4eac5f8f87fbbadf"
datacite_json_sha256: "2d43d6b2a8cdf66b1aec8cc7e2ae77a594288c872ae7b50bffa7a3a49f313d3a"
arxiv_abs_html_sha256: "85d0d76737aebafdc4a78621a8c28a0c5e48507985e955283f868164b1f75a37"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Beyond Chance: Measuring and Reducing Within-Task Forgetting in RLVR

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

- `Digest: December 8`; ledger line 206; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Beyond Chance: Measuring and Reducing Within-Task Forgetting in RLVR** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Using a sampling-error-corrected metric on five-seed MATH-lighteval Dr. GRPO runs, the authors detect no forgetting during the first 90% of validation accuracy gain, followed by post-plateau forgetting of 6.0 versus 0.64 chance on Qwen3-0.6B-Base (3.4 versus 0.46 on Qwen3-1.7B-Base) at 10^-6 and 24.8 versus 0.84 (18.4 versus 0.56 on 1.7B) at 3 × 10^-6. Holding Adam's second moment fixed from step 100 on Qwen3-0.6B shows forgetting beyond chance per 20-update window scales with update-noise variance at fixed expected update (1.32 at 4× prompts vs. 7.47 reference and 14.76 at Noise ×2), motivating Adaptive Group Number (AGN), which removes two thirds of the forgetting on Qwen3-0.6B under Dr. GRPO at 3 × 10^-6 and achieves 2.4 points higher validation accuracy. ([full text](https://arxiv.org/pdf/2612.11064v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Establishes a sampling-error-corrected baseline that keeps false forgetting on unchanged weights near zero (0.02% of solved questions vs. 8.4% in Li et al. across nine batch-size evaluations and about 17% in Qin et al. across two checks) and shows RLVR within-task forgetting is driven by gradient update-noise variance rather than policy drift, explaining why KL penalties curb learning equally. Scope is bounded by small 0.6B–1.7B models on MATH-lighteval, length-runaway truncations in 2 of 5 high-LR Dr. GRPO seeds (3 × 10^-6) and 3 of 5 low-batch continuations (P = 16), and truncation of the excerpt on page 8 that omits the full AGN, Qwen3-1.7B, Llama-3.2-1B-Instruct, PPO, and DAPO results. ([full text](https://arxiv.org/pdf/2612.11064v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Within-task forgetting beyond chance at verl default learning rate (eta = 1e-6) — 6.0 forgotten vs 0.64 chance on Qwen3-0.6B-Base (P = 2e-19); 3.4 vs 0.46 on Qwen3-1.7B-Base (P < 1e-9) (p. 6): "For Qwen3-0.6B-Base, of the 303 questions (of 500) solved at t∗ in a run, 6.0 are forgotten by step 900, against a chance value of 0.64 (P-value 2 × 10−19 )."
- KL penalty reduces forgetting and learning proportionally — KL drops ~37x and forgetting drops 5.6x (5.13 to 0.91/window), while learned questions also drop (5.39 to 0.93/window) (p. 7): "At β = 0.5 the KL to the step-100 policy is about 37 times smaller than at β = 0, but forgetting beyond chance is only 5.6 times smaller, falling from 5.13 to 0.91 questions per 20-step window."
- Forgetting scales with update-noise variance at fixed expected update — Noise x2 adds +7.17 [5.16, 9.18] forgotten/window vs reference; 4x prompts (0.25x noise variance) cuts forgetting from 7.47 to 1.32 (p. 8): "Noise ×1.5 forgets 2.85 more questions per window than the reference, but the 95 % interval of this difference includes zero ([−0.68, 6.38]). Noise ×2 forgets 7.17 more ([5.16, 9.18]), and it also forgets more than Noise ×1.5 (+4.32 [0.81, 7.82])."
- AGN forgetting reduction and validation accuracy gain under Dr. GRPO at 3e-6 — Removes two thirds of forgetting (14.79 to 5.64 by step 300) and gains +2.4 validation accuracy points (p. 1): "At three times the default learning rate, AGN removes two thirds of the forgetting on Qwen3-0.6B and achieves 2.4 points higher accuracy on the validation set under Dr. GRPO."

- Boundary (search pipeline): Pages 9–29 (containing Section 5 and Tables 4–11 with full accuracy and statistical comparisons for PPO, DAPO, Qwen3-1.7B, and Llama-3.2-1B-Instruct) are omitted from the provided excerpt; experiments are restricted to 0.6B–1.7B models on single-domain MATH-lighteval (500 validation questions, G = 8).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11064v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11064
- Versioned PDF: https://arxiv.org/pdf/2612.11064v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-08.xml` (SHA-256 `660d83e7ffab341042f15a93eb70e200d01478bdc674722b4eac5f8f87fbbadf`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11064 (captured bytes SHA-256 `2d43d6b2a8cdf66b1aec8cc7e2ae77a594288c872ae7b50bffa7a3a49f313d3a`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.11064.html` (SHA-256 `85d0d76737aebafdc4a78621a8c28a0c5e48507985e955283f868164b1f75a37`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 206

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
