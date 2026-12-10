---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EA1CA677A99B427C
title: "LOCAL: Local-Curvature Advantage Logit Regression for Scalable Policy Optimization"
authors: ["Yingxiao Huo", "Yihe Zhou", "Adrian Mircea Nenu", "Wendelin Böhmer", "Mingfei Sun"]
year: 2026
doi: "10.48550/arxiv.2612.04462"
doi_type: arxiv-repository-doi
arxiv: "2612.04462v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.04462"
latest_url: "https://arxiv.org/abs/2612.04462"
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
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-04
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1"
datacite_json_sha256: "36d1cd0fe4b6403f85dc7089f453b3778c00d807f624e41959bf2e8d5b1738af"
arxiv_abs_html_sha256: "091d4874c406043482f4565c878551309e9f377b0e81213cb758dd7e15c4534a"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# LOCAL: Local-Curvature Advantage Logit Regression for Scalable Policy Optimization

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

- `Digest: December 4`; ledger line 195; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: December 4` paper/priority cell (verbatim): **LOCAL: Local-Curvature Advantage Logit Regression for Scalable Policy Optimization** · P1 †
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): The authors report that analytically profiling out the state-dependent logit offset (LOCAL) preserves state-wise Fisher geometry and recovers NPG under linearization, outperforming all baselines over 5 seeds on Atari (IQM 151.39±5.53 vs. MDPO's 105.12±4.84, a 44.0% gain) and Procgen (IQM 42.48±2.69 vs. PPO's 26.00±3.40). On 3B–8B Llama and Qwen models, LOCAL increases final RLHF training reward over PPO across all four models (18.6 to 19.2 on Llama-3.2-3B, 14.0 to 16.6 on Llama-3.1-8B, 14.4 to 17.0 on Qwen2.5-3B, and 14.9 to 16.5 on Qwen2.5-7B) while matching PPO and GRPO on 3-seed RLVR math reasoning (Math Avg. differences of 0.00 to +2.09 points) and preventing accuracy collapse at larger step sizes η ∈ {1, 10}. ([full text](https://arxiv.org/pdf/2612.04462v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Matters to RL post-training and policy optimization because it explains why uncentered logit-regression objectives (including negative-entropy AMPO, zero-offset, and uniform-centering variants) distort Fisher curvature under function approximation, and offers a Top-K variant (retaining ~99.6% mass at K = 16 on Llama-3.2-3B-Instruct) that scales to LLM vocabularies. Bounded by modest RLVR gains over PPO and GRPO (0.00 to +2.09 Math Avg. points), omitted RLHF seed counts and held-out evaluations in pages 11–40, and visible RLVR SDO/Top-K ablations restricted to a 10% MATH-500 subset (with Atari/RLHF SDO ablations and Table 17 in omitted appendices). ([full text](https://arxiv.org/pdf/2612.04462v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Over 5 seeds on Atari, LOCAL achieves the highest IQM (151.39±5.53), mean (812.96±177.62), and median (141.53±4.83), beating the strongest baselines by 44.0%, 90.6%, and 52.1%. — +44.0% IQM, +90.6% mean, +52.1% median (p. 7): "As shown in Table 1, L OCAL achieves the highest IQM, mean, and median Atari HNS, outperforming the strongest baseline for each metric by 44.0%, 90.6%, and 52.1%, respectively."
- In RLHF across four Llama and Qwen models, LOCAL improves final training reward over PPO from 18.6 to 19.2, 14.0 to 16.6, 14.4 to 17.0, and 14.9 to 16.5. — 19.2, 16.6, 17.0, 16.5 vs. 18.6, 14.0, 14.4, 14.9 (p. 8): "Over four different models, L OCAL improves the final reward from 18.6 to 19.2, 14.0 to 16.6, 14.4 to 17.0, and 14.9 to 16.5."
- Across 8 paired RLVR comparisons over 3 seeds, LOCAL's Math Avg. difference over PPO and GRPO ranges from 0.00 to +2.09 points (with General Avg. differing by −0.11 to +1.16 points). — 0.00 to +2.09 points (p. 8): "With three training seeds, the Math Avg. difference between L OCAL and the corresponding baseline ranges from 0.00 to +2.09 points across the eight comparisons in Table 2."
- In the Qwen2.5-3B-Instruct RLVR SDO ablation (10% MATH-500 subset), only optimal SDO avoids accuracy collapse at step sizes η ∈ {1, 10}. — +3.7% and +6.4% vs. −36.1% to −59.3% (p. 9): "At the more aggressive step sizes η ∈ {1, 10}, only the optimal SDO runs avoid accuracy collapse."

- Boundary (search pipeline): RLVR math differences over PPO and GRPO are modest (0.00 to +2.09 points across 8 pairings, often within 1 SD); RLHF visible results report only training reward without seed counts or human preference evaluation; SDO and Top-K ablations test only a fixed 10% subset of MATH-500; and pages 11–40 (proofs, per-environment curves, and unseen reward model evaluations) are omitted from the excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.04462v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.04462
- Versioned PDF: https://arxiv.org/pdf/2612.04462v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-01.xml` (SHA-256 `d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.04462 (captured bytes SHA-256 `36d1cd0fe4b6403f85dc7089f453b3778c00d807f624e41959bf2e8d5b1738af`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.04462.html` (SHA-256 `091d4874c406043482f4565c878551309e9f377b0e81213cb758dd7e15c4534a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 195

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
