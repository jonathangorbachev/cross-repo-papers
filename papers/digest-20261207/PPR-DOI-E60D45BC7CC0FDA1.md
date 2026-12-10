---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E60D45BC7CC0FDA1
title: "ReLPO: Resolution-Lifted Policy Optimization for RL Post-Training of Autoregressive--Diffusion Language Models"
authors: ["Junde Wu", "Jiayuan Zhu", "Minhao Hu", "Weixiang Shen", "Fenglin Liu", "Jiazhen Pan", "Qirong Ho", "Min Xu"]
year: 2026
doi: "10.48550/arxiv.2612.06768"
doi_type: arxiv-repository-doi
arxiv: "2612.06768v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06768"
latest_url: "https://arxiv.org/abs/2612.06768"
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
digest_date: 2026-12-07
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "6e219904dda2722509bb23ef280299e01b41485126a3d23ae4a8497a2ae100df"
datacite_json_sha256: "38265ed8ea48235df6288df0f4be478f16001bb4f87fd832e0cd04dc4592098e"
arxiv_abs_html_sha256: "0928837a87817fc4e9a5b16687adc051afb83969d7322271b6b5013fa872faa5"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# ReLPO: Resolution-Lifted Policy Optimization for RL Post-Training of Autoregressive--Diffusion Language Models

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

- `Digest: December 7`; ledger line 192; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **ReLPO: Resolution-Lifted Policy Optimization for RL Post-Training of Autoregressive--Diffusion Language Models** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): On a shared Evo-XXL (8.5B) backbone at 2.0B rollout tokens (1.24× GRPO training FLOPs, 3 seeds), ReLPO raises 8-benchmark average accuracy from 52.5 (SFT) to 59.7, outperforming eight RL baselines led by TraDo (56.4) and J-GRPO (56.2), with largest gains over TraDo on AIME 2024 (30.0 vs. 20.0), SWE-Context (33.0 vs. 29.0), and SWE-Bench Verified (16.2 vs. 12.6). Across six backbones, ReLPO improves all models (+4.0 to +7.2 on hybrids, +2.9 on masked diffusion), while ablations show a matched-capacity separate-potential variant drops to 57.7 (increasing premature resolution from 8.0% to 12.3%) and at G = 2 rollouts per prompt ReLPO reaches 58.2 versus 56.3 for GRPO and 57.0 for TraDo at G = 16. ([full text](https://arxiv.org/pdf/2612.06768v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Matters for RL post-training of hybrid AR-diffusion models: lifting binary outcomes onto partially resolved completion fibers via a single shared potential provides credit without process rewards, curbing premature resolution and sustaining performance at G = 2 rollouts per prompt. Sharp boundaries apply: multi-baseline comparisons run only on Evo-XXL without native baselines on other backbones or a purely autoregressive control, evaluation covers only math/scientific reasoning and coding (with the two SWE benchmarks run as single-pass 4K-window patch generation) without non-STEM retention tests, and training filters 58K prompts to 41K while anchoring to a frozen reference policy. ([full text](https://arxiv.org/pdf/2612.06768v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- ReLPO achieves the highest overall 8-benchmark accuracy on the shared Evo-XXL backbone compared with SFT and eight RL baselines — 59.7 vs 52.5 (SFT) and 56.4 (TraDo) (p. 7): "R E LPO is the strongest method on all eight benchmarks and lifts the overall average from 52.5 for the supervised checkpoint to 59.7, against 56.4 for TraDo, the best baseline."
- ReLPO produces its largest margins over the best baseline on sparse-reward reasoning and coding benchmarks — +10.0 AIME 2024, +4.0 SWE-Context, +3.6 SWE-Bench Verified (p. 7): "The margin is widest on the benchmarks with the sparsest reward-bearing completions, 10.0 points on AIME 2024 (30.0 vs. 20.0), 4.0 points on SWE-Context (33.0 vs. 29.0), and 3.6 points on SWE-Bench Verified (16.2 vs. 12.6)."
- Sharing a single potential across refinement and realization outperforms a matched-capacity separate-potential variant and reduces premature resolution — 59.7 vs 57.7; premature res. 8.0% vs 12.3% (p. 7): "A matched-capacity variant with separate potentials for the two branches reaches 57.7 compared with 59.7 for R E LPO, reduces correlation with the Monte-Carlo target from 0.81 to 0.63, and increases premature resolution from 8.0% to 12.3%."
- ReLPO with 2 rollouts per prompt exceeds GRPO and TraDo with 16 rollouts per prompt under fixed total rollout tokens — 58.2 (G=2) vs 56.3 GRPO and 57.0 TraDo (G=16) (p. 8): "Between G = 16 and G = 2, GRPO and TraDo each lose 2.3 points overall, while R E LPO loses 1.7. R E LPO at G = 2 reaches 58.2, above both GRPO (56.3) and TraDo (57.0) at G = 16"

- Boundary (search pipeline): ReLPO uses 1.24x GRPO training FLOPs per rollout-token budget (plus a LoRA-backed value head and EMA target), and inference latency/FLOPs are not directly reported alongside steps/token. Prompt filtering discards 0/8 and 8/8 reference-solved items (58K to 41K), masked-diffusion-only backbones gain less (+2.9 vs. +4.0 to +7.2 on hybrids), and middle appendix pages (10–25) were omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.06768v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.06768
- Versioned PDF: https://arxiv.org/pdf/2612.06768v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-02.xml` (SHA-256 `6e219904dda2722509bb23ef280299e01b41485126a3d23ae4a8497a2ae100df`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06768 (captured bytes SHA-256 `38265ed8ea48235df6288df0f4be478f16001bb4f87fd832e0cd04dc4592098e`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.06768.html` (SHA-256 `0928837a87817fc4e9a5b16687adc051afb83969d7322271b6b5013fa872faa5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 192

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
