---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BF8AA8ED4C0E90A6
title: "Reward Budgeting Reduces Premature Convergence in Reinforcement Learning for LLM Reasoning"
authors: ["Mengni Jia", "Mengyu Zhou", "Xiaoxi Jiang", "Guanjun Jiang"]
year: 2026
doi: "10.48550/arxiv.2611.05942"
doi_type: arxiv-repository-doi
arxiv: "2611.05942v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.05942"
latest_url: "https://arxiv.org/abs/2611.05942"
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
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a"
datacite_json_sha256: "6c40504078edd83d8d2f543e4d5312874a9680eb9c0e3c9c6c52aa9021cfaaa1"
arxiv_abs_html_sha256: "0579ff1dc98cb2a909865d09071e23ba370f71d9fcc3e9ec31708b42ee7a2957"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Reward Budgeting Reduces Premature Convergence in Reinforcement Learning for LLM Reasoning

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

- `Digest: November 9`; ledger line 415; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Reward Budgeting Reduces Premature Convergence in Reinforcement Learning for LLM Reasoning** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v3; targeted full text; Mon listing; prior search
- `Digest: November 9` finding cell (verbatim): Reward budgeting improved almost every evaluated benchmark as a plug-in to six RL baselines, raising the Qwen3-8B GRPO average from 59.87% to 66.53% (+6.66) and adding +12.50 AMC23 points to the Llama3.2-3B GRPO baseline of 7.50%. The gain is not an entropy effect: both 500-step entropy interventions left the post-intervention plateau unchanged, and the KL x reward-budgeting ablation still shows +5.38 percentage points with the reference KL removed. ([full text](https://arxiv.org/pdf/2611.05942v3))
- `Digest: November 9` relevance and boundary cell (verbatim): Reward budgeting is a cheap, matched-baseline change to advantage construction, but it regulates sharpening pressure rather than assigning value to any datapoint, so it does not inform a 9D data decision. Its causal story rests on one training seed per configuration and descriptive kappa trajectories, and the general-reward objective holds only asymptotically. ([full text](https://arxiv.org/pdf/2611.05942v3))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- best reported gains across six RL baselines and two models — up to +12.50 on AMC 23, +10.00 on AIME24 and AIME25 (p. 2): "Empirically, our method substantially improves on Qwen3-8B and Llama3.2-3B-Instruct across various
RL baselines (up to +12.50 on AMC 23 and +10.00 on AIME24 & AIME25). The gains do not require
higher entropy; after applying reward budgeting, entropy often decreases while final performance improves."
- Qwen3-8B GRPO average over five benchmarks, with and without the reference-policy KL — +6.66 percentage points with KL and +5.38 without KL; every benchmark improves in both settings (p. 11): "Reward budgeting improves the average by +6.66 percentage points with KL and +5.38 without KL,
improving every evaluated benchmark in both settings. Thus, the gains are primarily attributable to reward"
- average score comparisons among entropy-control variants and DAPO — Qwen3-8B: DAPO 61.94 vs ClipCov 57.98 vs KLCov 61.11; Llama3.2-3B: KLCov 25.12 vs DAPO 23.95 vs ClipCov 23.26 (p. 10): "On average, on Qwen3-8B, DAPO even outperforms its variants (DAPO 61.94 vs. ClipCov
57.98 vs. KLCov 61.11); on Llama3.2-3B, KLCov marginally outperforms DAPO (25.12 vs. 23.95) while ClipCov
slightly under-performs (23.26 vs. 23.95). In contrast, our method consistently improves in almost all cases."
- Qwen3-8B, two early entropy interventions, first 500 steps then reverted to the baseline — neither intervention improves the final plateau (p. 4): "From Figure 2a, both interventions increase entropy, yet neither improves final performance. Figure 2b"
- Qwen3-8B, DAPO-Math-17K, DRGRPO, three configurations with all other hyperparameters fixed — (reward gap, beta) = (5, 0.001), (2, 0.001), (1, 0.005) give kappa = 5000, 2000, 200 (p. 6): "(5, 0.001), (2, 0.001), and
(1, 0.005), yielding decreasing sharpening pressures
of 𝜅 = 5000, 2000, 200. To simplify the analysis, we"

- Boundary (search pipeline): Does not establish that reward budgeting beats any baseline beyond the two evaluated models and five benchmarks, nor that kappa or kappa_eff causes the gains; the general-reward objective holds only asymptotically. It assigns no per-datapoint value, so it cannot inform a 9D data-selection decision.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.05942v3` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.05942
- Versioned PDF: https://arxiv.org/pdf/2611.05942v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-12.xml` (SHA-256 `d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.05942 (captured bytes SHA-256 `6c40504078edd83d8d2f543e4d5312874a9680eb9c0e3c9c6c52aa9021cfaaa1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 415

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

