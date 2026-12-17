---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DA65D38B7D95FC8F
title: "MolmoWeb2: Advancing Open Visual Web Agents with Reinforcement Learning"
authors: ["Peter Sushko", "Guang Yang", "Mingqian Zheng", "Shakti Senthil", "Zixian Ma", "Harsh Trivedi", "Taylor Blanton", "Taira Anderson", "Ranjay Krishna", "Noah A. Smith", "Ashish Sabharwal", "Pradeep Dasigi"]
year: 2026
doi: "10.48550/arxiv.2612.27067"
doi_type: arxiv-repository-doi
arxiv: "2612.27067v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.27067"
latest_url: "https://arxiv.org/abs/2612.27067"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-17
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "ac579bfe6b71c5d4facef09ab764f9af58bf14d8caf89b3d6150ae4a429d9a94"
datacite_json_sha256: "121689f255a399335e68d991086abf3a13f96943f9a05568f084f9fe7758f782"
arxiv_abs_html_sha256: "28cf5d2921e83992323dcb5c5d22eab499fd9c73009e777bd003240aadb07661"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# MolmoWeb2: Advancing Open Visual Web Agents with Reinforcement Learning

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

- `Digest: December 17`; ledger line 137; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **MolmoWeb2: Advancing Open Visual Web Agents with Reinforcement Learning** · P1
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): Across live-web benchmarks, asynchronous GRPO RL over Stage 2 SFT on 20K WebGym tasks lifts MolmoWeb2-27B from 64.8% to 75.3% on Online-Mind2Web (72.7% human evaluation), 32.7% to 41.6% on WebTailBench2 outcome, and 37.8% to 46.0% perfectly solved on Odysseys (competitive with its 12× larger 320B teacher GLM-5.3-Flash at 70.7% on Online-Mind2Web, 74.4% on WebTailBench2 outcome, and 39.2% on Odysseys), while making each RL step about 3× faster than synchronous OpenWebRL using a single-call GPT-6 Luna judge (76% agreement at $1.2 per 1,000 verdicts vs. 88% at $400 for Universal Verifier). On evaluation trajectories, RL cuts repetition loops from 13.9% to 3.8% on Online-Mind2Web, raises answer termination from 64.7% to 84.2% on DeepShop while lowering mean steps (63.6 to 50.7) and increasing reasoning words per step 3–4×, and largely preserves Stage 2 SFT refusal gains on WTB-Refusals without safety rewards (93.7% to 88.9% at 9B, 92.5% to 94.6% at 4B, and 95.5% unchanged at 27B). ([full text](https://arxiv.org/pdf/2612.27067v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Provides an end-to-end open post-training recipe for multimodal GUI agents, showing that live-web RL reduces SFT repetition loops and step-budget exhaustion while eliciting backtracking and 3–4× more reasoning words per step, and largely preserving pre-RL refusal rates (dropping slightly at 9B from 93.7% to 88.9% and unchanged at 95.5% at 27B). Sharp boundaries: live-website evaluations are volatile with GPT-6 Luna replacing deprecated o4-mini judges, RL training relies on a proprietary GPT-6 Luna judge to avoid reward hacking, and the excerpt omits text from mid-page 11 through mid-page 23 (including Table 8 and OOD SafeArena results). ([full text](https://arxiv.org/pdf/2612.27067v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Single-call GPT-6 Luna reward judge achieves 76% human agreement at $1.2 per 1,000 verdicts on 106 Fara-7B trajectories — 76% agreement at $1.2 per 1,000 verdicts (p. 7): "We instead design a judge that evaluates the entire trajectory in a single call to GPT-6 Luna [17]. It reaches 76% agreement at $1.2 per 1,000 verdicts. This balances quality, cost and speed well, so we use this judge for RL training."
- RL over Stage 2 SFT yields large gains on long-horizon and multi-website benchmarks across model sizes — +17.8 pts (9B Odysseys), +14.5 pts (9B DeepShop), +13.5 pts (27B WebTailBench2 process) (p. 8): "for the 9B model, the fraction of perfectly solved Odysseys tasks rises by 17.8 points and DeepShop success by 14.5 points, and for the 27B model WebTailBench2 process success rises by 13.5 points."
- After RL, MolmoWeb2-27B matches its 12× larger teacher GLM-5.3-Flash and surpasses GPT-5.4 on Odysseys — Competitive with 12× larger teacher; surpasses GPT-5.4 on Odysseys (p. 11): "After RL, MolmoWeb2-27B is competitive with its teacher GLM-5.3-Flash, despite being 12 times smaller. On Odysseys, the hardest long-horizon benchmark we evaluate, MolmoWeb2-9B and MolmoWeb2-27B surpass GPT-5.4 [32]."
- Stage 2 SFT refusal behavior on WTB-Refusals largely persists after task-only RL across 4B, 9B, and 27B models — 94.6% (4B), 88.9% (9B), 95.5% (27B) after RL (p. 11): "RL largely preserves this (88.9% at 9B, 94.6% at 4B, and 95.5% at 27B) despite rewarding only task completion on benign tasks, unlike RLHF with an explicit harmlessness signal [44]"

- Boundary (search pipeline): Pages 12–22 (including Table 8 SafeArena OOD safety results and additional ablations) are omitted from the provided excerpt; reward-judge calibration is evaluated on 106 Fara-7B trajectories only; RL relies on a proprietary API judge (GPT-6 Luna) because open-weight judges suffered reward hacking, and 27B still trails Gemini 3.8 Flash (78.7%) and Gemini 4 Neon (82.3%) on Online-Mind2Web.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.27067v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.27067
- Versioned PDF: https://arxiv.org/pdf/2612.27067v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-03.xml` (SHA-256 `ac579bfe6b71c5d4facef09ab764f9af58bf14d8caf89b3d6150ae4a429d9a94`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.27067 (captured bytes SHA-256 `121689f255a399335e68d991086abf3a13f96943f9a05568f084f9fe7758f782`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.27067.html` (SHA-256 `28cf5d2921e83992323dcb5c5d22eab499fd9c73009e777bd003240aadb07661`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 137

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
