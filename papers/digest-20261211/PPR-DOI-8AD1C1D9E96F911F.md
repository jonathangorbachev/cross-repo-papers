---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8AD1C1D9E96F911F
title: "When the Gain Is in the Ruler: Criteria, Sampling, and Models: Quantifying Measurement Sensitivity in Post-Training and Agent Evaluation"
authors: ["Jiawei Xin", "Minjie Chen"]
year: 2026
doi: "10.48550/arxiv.2612.16742"
doi_type: arxiv-repository-doi
arxiv: "2612.16742v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.16742"
latest_url: "https://arxiv.org/abs/2612.16742"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-11
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6"
datacite_json_sha256: "8180ee2ac0af47256ce643c37c9bddcf1c5275cff2e72fa4c4b10e68c0fb37c7"
arxiv_abs_html_sha256: "e0b2381c59878446307d8f058736cb5bc553a140d3a8ce4871a6d84460c1c06f"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# When the Gain Is in the Ruler: Criteria, Sampling, and Models: Quantifying Measurement Sensitivity in Post-Training and Agent Evaluation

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

- `Digest: December 11`; ledger line 200; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **When the Gain Is in the Ruler: Criteria, Sampling, and Models: Quantifying Measurement Sensitivity in Post-Training and Agent Evaluation** · P1
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): Across a production multi-document audit agent and post-training stack, evaluation-criterion shifts dwarf training-method differences: relaxing scoring strictness from L0 to L3 on 213 tool-calling items raises base hits from 127 to 168 (+32.3%) versus a 0–4 item spread across runs, strict-to-loose parsing across 15 document-audit checkpoints (8,157 records) yields a median +28.25 pp shift (max +52.91 pp, moving one checkpoint from 13th to 1st), and IFBench median criterion spreads (9.25 pp and 9.80 pp) are 2.7× and 4.4× composite checkpoint spreads (3.45 pp and 2.22 pp). They further report per-call attribution reversals across 13 projects, single-run GRPO linear-trend sensitivity (t = +2.91 over 200 steps vs. t = +0.15 over 340 steps), 46.8% flips across 760 paired votes from rubric revision, disagreement ordering of criterion (39.4%) ≫ sampling (13.1%) > model family (12.1%) on 396 matched items, controlled 4B LoRA SFT adapters differing only in supervision rubric showing 74.8% held-out disagreement versus 4.6% for a seed change (p = 4.0 × 10−28), and 1.10×–1.73× majority-prior amplification relative to held-out priors across 0.8B–9B models (decreasing monotonically with scale). ([full text](https://arxiv.org/pdf/2612.16742v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Highly relevant to post-training, RL evaluation, and agent benchmarking in unanchored settings (expert_signatures = 0), showing that parser strictness and rubric drift outweigh model-family differences and that supervision rubrics write directly into SFT weights with amplified class priors. Bounded by enterprise confidentiality (raw corpus, domain clauses, and 400 overturned item IDs withheld), single-turn tool selection per node rather than multi-turn ReAct agents, single-run GRPO trend observation, non-random API moderation missingness (3.38%–4.50%), and truncation of Sections 5 through 11 (and early references) in the available full text. ([full text](https://arxiv.org/pdf/2612.16742v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Relaxing strictness from L0 to L3 raises base tool-calling hits from 127 to 168 (+32.3%) against a 0–4 item method spread — 127 → 168 (+41 hits, +32.3%) (p. 2): "from L0 to L3 raises base-model hits from 127 to 168 (+41 hits, +32.3%), whereas the spread across"
- Updating only the rubric version flips 46.8% of 760 paired votes — 46.8% (p. 2): "and prompt template fixed while updating only the rubric version flips 46.8% of 760 paired votes"
- On 396 matched items, disagreement follows criterion (39.4%) >> sampling (13.1%) > model family (12.1%) — 39.4% vs 13.1% vs 12.1% (p. 2): "follows criterion (39.4%) ≫ sampling (13.1%) > model family (12.1%) (exact McNemar b = 126,"
- Controlled LoRA SFT differing in supervision rubric version yields 74.8% held-out disagreement vs 4.6% for seed change — 74.8% vs 4.6% (p = 4.0 × 10−28) (p. 1): "items, compared with 4.6% for a random-seed change (exact McNemar p = 4.0 × 10−28 , c = 0). Models"

- Boundary (search pipeline): In the provided document excerpt, pages 12–31 (Sections 5–10 covering attribution, GRPO trajectory, rubric-shift/judge details, controlled SFT experiments, and limitations) are omitted, so those mechanisms are verified only from the Abstract, Table 1, Section 2.4, and Appendix A. Additionally, Setting B external-API runs suffered 3.38%–4.50% non-random content-moderation missingness concentrated on longer inputs (median input_tokens higher by 7,094–8,674 tokens).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.16742v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.16742
- Versioned PDF: https://arxiv.org/pdf/2612.16742v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-02.xml` (SHA-256 `cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.16742 (captured bytes SHA-256 `8180ee2ac0af47256ce643c37c9bddcf1c5275cff2e72fa4c4b10e68c0fb37c7`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.16742.html` (SHA-256 `e0b2381c59878446307d8f058736cb5bc553a140d3a8ce4871a6d84460c1c06f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 200

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
