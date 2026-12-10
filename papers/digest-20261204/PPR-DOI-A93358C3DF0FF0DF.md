---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A93358C3DF0FF0DF
title: "Shifted in Training, Recovered at Inference: Recentering Thinking Models in Privileged On-Policy Self-Distillation"
authors: ["Ruijie Wang", "Bowen Fan", "Tarcisio Mendes de Farias", "Ana-Claudia Sima", "Michael Krauthammer"]
year: 2026
doi: "10.48550/arxiv.2612.04920"
doi_type: arxiv-repository-doi
arxiv: "2612.04920v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.04920"
latest_url: "https://arxiv.org/abs/2612.04920"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-04
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1"
datacite_json_sha256: "2a81062eae146ecd052f7a18957b35e40b897dea5093722ae477f305e1d745d5"
arxiv_abs_html_sha256: "7f949025493269d270f46caabdef46e83f2b12c5dc47792ccd0a5e9575135a2e"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Shifted in Training, Recovered at Inference: Recentering Thinking Models in Privileged On-Policy Self-Distillation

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

- `Digest: December 4`; ledger line 197; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Shifted in Training, Recovered at Inference: Recentering Thinking Models in Privileged On-Policy Self-Distillation** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): Across Qwen3 (1.7B, 4B, 8B) and OLMo 3 (7B) trained with privileged OPSD on OpenThoughts-Math-30K (2 training runs, 24 samples per question on 120 AIME/HMMT problems), OPSD students drop -4.7 to -0.8 percentage points below base at the 38,912-token full budget in five of six LoRA/full-parameter settings, and subtracting a layer-wise residual-stream offset measured on held-out prefixes recovers +1.2 to +7.0 points (reaching +0.2 to +2.3 points above base) while retaining 58% to 95% of OPSD's +1.9 to +11.3 point gain at the 8,192-token budget. On Qwen3 LoRA students, recentering cuts GPT-6.1 Sol-judged reference-solution mentions by 51.7 to 67.9 percentage points (56% to 75% relative, from 90.8%–92.5% to 22.9%–40.8%) and restores +4.4 to +6.8 verification words per answer (35% to 63% of lost verification), while on Qwen3-4B LoRA it outperforms random-direction subtraction at full budget (63.1% vs. 59.6%), exceeds Purified OPSD (62.8%, 15.3%) and Answer-only OPSD (62.7%, 24.8%) at both budgets, and beats AD-OPSD at full budget (61.9%) while trailing slightly at 8,192 tokens (26.5% vs. 27.0%). ([full text](https://arxiv.org/pdf/2612.04920v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Establishes a mechanistic, training-free inference intervention for post-trained reasoning models, showing that OPSD shifts student residual streams along a reproducible, input-independent direction in upper layers (cosine >= 0.960 across runs) whose removal reverses long-budget degradation without sacrificing most short-budget efficiency gains. Key boundaries are that evaluation is restricted to English competition mathematics with verifiable answers, recentering reduces rather than eliminates reference hallucination (still 22.9% to 40.8% mentions vs. 0.0% base) and suppressed verification, requires white-box residual-stream access to both student and base models, and fails with the one-pass estimate on OLMo 3 7B (requiring a layer-by-layer estimate on 32 prefixes). ([full text](https://arxiv.org/pdf/2612.04920v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- OPSD students degrade below base models at the 38,912-token full budget in five of six training configurations. — -4.7 to -0.8 points (5/6 settings) (p. 5): "In the full-budget panel, the OPSD students end −4.7 to −0.8 percentage points (points) from their base models in five of the six settings; the exception is Qwen3-4B trained with all parameters (+0.5 points)."
- OPSD improves 8,192-token short-budget accuracy across all six settings and recentering preserves most of that gain. — 58% to 95% of +1.9 to +11.3 points retained (p. 6): "Table 1 shows that the OPSD students are above their base models in all six settings with short budget, by +1.9 to +11.3 points (14% to 69% relative). Recentering retains 58% to 95% of this gain, so the recentered students stay +1.1 to +9.0 points"
- Recentering substantially reduces hallucinated mentions of and deference to unseen reference solutions on Qwen3 LoRA models. — -51.7 to -67.9 pp mentions; -46.7 to -60.9 pp deference (p. 6): "Recentering reduces OPSD students’ hallucination mentions by 51.7 to 67.9 percentage points (56% to 75% relatively) and reduces their deference by 46.7 to 60.9 points (66% to 78% relatively)."
- Recentering partially restores verification/reconsideration words suppressed by OPSD training. — +4.4 to +6.8 words (35% to 63% restored) (p. 7): "Recentering adds +4.4 to +6.8 verification words per answer (35% to 63% of the OPSD students’ lost)."

- Boundary (search pipeline): The one-pass offset breaks generation quality on OLMo 3 7B LoRA (producing defective text), requiring a slower layer-by-layer estimate whose hyper-parameter L_max was tuned differently across models (24 vs. 28 vs. 32). Reference hallucination is measured via an LLM judge (GPT-6.1 Sol, 94% agreement with one author on 100 samples) and reconsideration via a keyword list rather than causal reasoning audits, while training-based baselines (Purified OPSD, Answer-only OPSD, AD-OPSD) are only compared on Qwen3-4B LoRA and not combined with recentering.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.04920v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.04920
- Versioned PDF: https://arxiv.org/pdf/2612.04920v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-01.xml` (SHA-256 `d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.04920 (captured bytes SHA-256 `2a81062eae146ecd052f7a18957b35e40b897dea5093722ae477f305e1d745d5`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.04920.html` (SHA-256 `7f949025493269d270f46caabdef46e83f2b12c5dc47792ccd0a5e9575135a2e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 197

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
