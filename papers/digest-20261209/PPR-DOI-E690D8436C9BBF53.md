---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E690D8436C9BBF53
title: "LiTe: A Linear Probe Is Enough to Stop Latent Reasoning"
authors: ["Jinho Ju", "Minhyeok Lee"]
year: 2026
doi: "10.48550/arxiv.2612.12575"
doi_type: arxiv-repository-doi
arxiv: "2612.12575v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.12575"
latest_url: "https://arxiv.org/abs/2612.12575"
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
digest_date: 2026-12-09
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc"
datacite_json_sha256: "8ddb4395350a96b24dbfb8438bd0c36b957eb5377f0eba44e78d1dc85d255e02"
arxiv_abs_html_sha256: "8ed1a823914da0f11bacc040c82d128d3b4522b81401e1404609761d2eccbf21"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# LiTe: A Linear Probe Is Enough to Stop Latent Reasoning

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

- `Digest: December 9`; ledger line 192; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **LiTe: A Linear Probe Is Enough to Stop Latent Reasoning** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Across 20 frozen latent-CoT models spanning five backbones (K = 6 or 8) and four training methods, the authors report that LiTe—a shared d+1-parameter logistic-regression gate trained on reference-solution step counts—reduces latent steps by 30% on average (from 7.20 to 5.01, up to 73% on Gemma-4-E2B Coconut) and end-to-end latency by 16% while lowering four-dataset accuracy by 0.31 points (from 47.64 to 47.33), saving 36% to 48% of steps on five easier test sets where a fixed step count saves 19%. Compared at matched mean step counts against backbone-retraining baselines on Llama-3.2-1B and GPT-2, LWTS-RL, ReMi on Llama-3.2-1B, and ReMi on GPT-2 are reported to be 15.5, 10.3, and 14.2 points less accurate than LiTe, while LiTe trains in 5 to 8 minutes on one RTX 4090 rather than 21.2 to 42.9 GPU-hours for ReMi or about 60 A100-hours for LWTS-RL. ([full text](https://arxiv.org/pdf/2612.12575v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Demonstrates for inference efficiency and mechanistic probing that continuous latent thoughts in frozen reasoning models linearly encode solution progress (pooled AUC 0.85 on GSM8K across all 20 models), enabling adaptive compute without the 18 to 28 point full-K collapse seen when jointly retraining backbones with exit heads. Scoped to arithmetic word problems with backbones up to 3B and K <= 8, step-counted reference solutions, single-seed training for the 16 newly trained models, and early-saturating models—saving 0% on three trained SIM-CoT (CODI) models whose answers are not yet ready at step N +1. ([full text](https://arxiv.org/pdf/2612.12575v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Average step savings and accuracy retention across 20 frozen models on the four main test sets — 30% step reduction (7.20 to 5.01); -0.31 accuracy points (47.64 to 47.33) (p. 5): "On average over the 20 models, it reduces latent steps from 7.20 to 5.01 (30%), while accuracy drops by 0.31 points, from 47.64 to 47.33."
- Comparison of LiTe on frozen LWTS-SFT against LWTS-RL on Llama-3.2-1B — 54.14% at 4.89 steps (8 min on RTX 4090) vs LWTS-RL ~60 A100-hours (p. 6): "LiTe applied to the frozen LWTS-SFT model uses 4.89 of 6 steps without losing accuracy (54.14 vs. 54.00). Its gate trains in 8 minutes on one RTX 4090, whereas LWTS-RL requires about 60 A100-hours of reinforcement learning."
- Matched-step accuracy advantage of LiTe over LWTS-RL and ReMi on Llama-3.2-1B and GPT-2 — +15.5, +10.3, and +14.2 points over LWTS-RL, ReMi (Llama-3.2-1B), and ReMi (GPT-2) (p. 13): "LWTS-RL, ReMi on Llama-3.2-1B and ReMi on GPT-2 run with LiTe’s steps are 15.5 [13.5, 17.5], 10.3 [8.3, 12.2] and 14.2 [12.1, 16.3] points less accurate than LiTe."
- Linear gate separation of finished vs unfinished reference solutions on GSM8K across all 20 models — 0.85 mean AUC (range 0.68 to 0.91) (p. 15): "Measured by the AUC between the two groups and pooled over k, this separation is 0.85 on average and lies between 0.68 and 0.91 for each of the 20 models."

- Boundary (search pipeline): Restricts evaluation to arithmetic word problems whose reference solutions split cleanly into countable equation steps, and leaves unmeasured whether multi-seed model training variance changes which latent-CoT architectures fail to saturate before step K.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.12575v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.12575
- Versioned PDF: https://arxiv.org/pdf/2612.12575v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-02.xml` (SHA-256 `d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.12575 (captured bytes SHA-256 `8ddb4395350a96b24dbfb8438bd0c36b957eb5377f0eba44e78d1dc85d255e02`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.12575.html` (SHA-256 `8ed1a823914da0f11bacc040c82d128d3b4522b81401e1404609761d2eccbf21`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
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
