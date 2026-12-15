---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CF6A5F0F07065D07
title: "Rescuing Zero-Gradient Groups in Agent Reinforcement Learning through Execution-Certified Hindsight Relabeling"
authors: ["Xiaotang Shang", "Hongbo Wang", "Yuanhao Li", "Shaochen Lin"]
year: 2026
doi: "10.48550/arxiv.2612.22000"
doi_type: arxiv-repository-doi
arxiv: "2612.22000v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22000"
latest_url: "https://arxiv.org/abs/2612.22000"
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
datacite_json_sha256: "a31956bca4aeae1268e792cfee5d0811b253c36f5982398baab7eb061de1bb8d"
arxiv_abs_html_sha256: "bb10107a2eb3a86f2b608f4785970ff1556cead59c9c53a6957722e92c5c896c"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Rescuing Zero-Gradient Groups in Agent Reinforcement Learning through Execution-Certified Hindsight Relabeling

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

- `Digest: December 15`; ledger line 173; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Rescuing Zero-Gradient Groups in Agent Reinforcement Learning through Execution-Certified Hindsight Relabeling** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Across 5 seeds on 1,000 SWE-Gym and R2E-Gym tasks (24.0k rollouts, K=8), the authors report that RESCUE recycles 11.7% of failed rollouts (rescuing 23.5% of all-fail groups) and raises repository-disjoint SWE-bench Verified-200 resolution from 14.1% to 18.2% on Qwen2.5-Coder-7B and 21.4% to 24.8% on 14B, outperforming partial credit (15.3%/22.3%), dynamic sampling (16.0%/22.8%), AgentHER-style (15.7%/22.4%), SSR-lite (16.4%/23.0%), and Subtask-SFT (16.9%/23.6%). At equal end-to-end cost (accounting for 18.2% certification and token overhead), RESCUE maintains +3.3 and +2.8 point margins over GRPO-discard (14.9% and 22.0%) and matches discard's final 7B performance with 0.61× the rollouts (0.70× pro rata), whereas dropping certification cuts 7B resolution to 15.8% and doubles regressions (2.9% to 6.7%). ([full text](https://arxiv.org/pdf/2612.22000v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Crucial for repository-level post-training RL, showing how execution-grounded independent-solution certificates can turn wasted all-fail groups into valid supervision while avoiding the tautology and regression traps of uncertified hindsight relabeling. Sharp boundaries: gold patches discharge 165 of 174 executable witnesses (the gold-free variant relies on cross-family frontier samplers Llama-3.3-70B and GLM-4.5-Air plus DeepSeek-V3.2 back-translation at 1.24× cost, retaining 83% of the gain), about half the gain (+2.1 of +4.1) tracks easier difficulty-matched tasks, Q4 hard-slice improvement (+2.8 [−1.8, +7.4]) is imprecise, and experiments are Python-only under a single-tool bash scaffold without SFT warm start. ([full text](https://arxiv.org/pdf/2612.22000v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Matched-budget and equal-cost held-out resolution gains over GRPO-discard across 5 seeds — +4.1 (7B) and +3.4 (14B) matched budget; +3.3 and +2.8 equal cost (p. 5): "RESCUE improves over GRPO-discard by +4.1 points for 7B and +3.4 for 14B at paired bootstrap p <0.01; equal-cost margins remain +3.3 and +2.8."
- Sample-efficiency speedup relative to GRPO-discard final 7B resolution — 0.61× rollouts (0.70× pro rata) (p. 6): "RESCUE reaches discard’s final resolution with 0.61× the rollouts, or 0.70× with certification-execution overhead pro rata."
- Impact of removing the execution certification gate on 7B resolution, regressions, and patch length — 15.8% vs. 18.2%; regressions 6.7% vs. 2.9%; patch length 58 vs. 44 lines (p. 6): "In Table 5, uncertified relabels cut resolution from 18.2% to 15.8%, double regressions, and inflate patches from 44 to 58 lines."
- Gold-free cross-family certification variant performance and cost — 17.5% (7B) and 24.2% (14B), 83% of matched-budget gain at 1.24× cost (p. 6): "A gold-free variant instead disables the gold patch and certifies both witness channels against the two cross-family samplers alone. It keeps 93 of 117 recycles per 1,000 failures and reaches 17.5% at 7B and 24.2% at 14B"

- Boundary (search pipeline): Equal-cost margin over Subtask-SFT (+0.9, [−0.3, +2.1], p = 0.15) is underpowered; the group-size sweep (K=4, 8, 16) confounds all-fail rate with group count; the 14B model still trails the released R2E-Gym checkpoint (24.8% vs. 29.0% under its 4-tool scaffold and teacher supervision); and Qwen2.5 pretraining postdates the evaluation repositories.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.22000v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.22000
- Versioned PDF: https://arxiv.org/pdf/2612.22000v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-06.xml` (SHA-256 `c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.22000 (captured bytes SHA-256 `a31956bca4aeae1268e792cfee5d0811b253c36f5982398baab7eb061de1bb8d`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.22000.html` (SHA-256 `bb10107a2eb3a86f2b608f4785970ff1556cead59c9c53a6957722e92c5c896c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 173

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
