---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2D6711A8696B2CED
title: "When the Loop Closes: Diagnosing and Repairing RLVR for Small Tool-Use Agents"
authors: ["Ajitabh Kumar"]
year: 2026
doi: "10.48550/arxiv.2612.11854"
doi_type: arxiv-repository-doi
arxiv: "2612.11854v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11854"
latest_url: "https://arxiv.org/abs/2612.11854"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-09
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a"
datacite_json_sha256: "ec276042159d1ca33653c946dc027d5b5f0bab6dcdbbe17518c968f85ed7c6f5"
arxiv_abs_html_sha256: "e228f8a32a55abcf40a533984cefd0fec384aa60a18200ff6301799bdb26fcdf"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# When the Loop Closes: Diagnosing and Repairing RLVR for Small Tool-Use Agents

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

- `Digest: December 9`; ledger line 176; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: December 9` paper/priority cell (verbatim): **When the Loop Closes: Diagnosing and Repairing RLVR for Small Tool-Use Agents** · P1 †
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): On the 100-task financial tool-use suite FINAGENT-EVAL-100, the author reports that across seven on-policy (μ=1) single-turn RLVR formulations anchored on QWEN-3.5-4B SFT (53.7% True Answer rate, n=3 seeds), none improves beyond seed noise (50.0–54.3%; pooled McNemar p from .04 nominal, failing Bonferroni correction, to 1.00), as within-group reward variance collapses by roughly step 60 (frac_reward_zero_std 0.85–1.0) and raising entropy via temperature 0.9 / batch 16 yields 53.0% (p ≈ .89). Executing the multi-turn tool loop during rollout repairs the collapsing QWEN-3.5-2B SFT agent—lifting True Answer completion from 4.3% to 58.7% (p = 4.5e-129, n=3 seeds) and payload-grounded finals from 3.7% to 56.0% under outcome GRPO (matching QWEN-3.5-4B SFT at 53.7% and 52.0%, while 2.0-epoch SFT stays at 3.0%)—with 48 of 52 points landing by step 25 before advantage collapse and heuristic per-turn credit yielding 53.7% (p = .086 vs outcome GRPO). ([full text](https://arxiv.org/pdf/2612.11854v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Directly informs post-training of small tool-use agents by showing single-turn RLVR cannot penalize cross-turn pathologies (like redundant reloads) absent from single-turn rollouts, and by quantifying how runtime skill-doc contamination and backend outages can create 10–14 point swings that eclipse algorithmic deltas. Sharp scope limits: single financial domain and Qwen-3.5 family, cross-scale comparison only (no 2B single-turn RL or 4B multi-turn RL arm), single-seed checkpoint trajectory, n=1 corrected-services 9B run (56.0%), heuristic rather than learned turn credit, and metrics that verify loop closure and numeric grounding rather than full answer correctness. ([full text](https://arxiv.org/pdf/2612.11854v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- All seven single-turn RLVR formulations fail to improve over the 4B SFT anchor beyond seed noise. — 50.0–54.3% vs 53.7% SFT anchor (p in [.52, 1.0] for n=3 cells) (p. 4): "Every formulation lands inside the anchor’s own within-cell spread, none improves over initialization: pooled statistics are indistinguishable from chance for every three-seed cell (p ∈ [.52, 1.0])"
- Entropy/variance injection sustains higher policy entropy longer without improving evaluation accuracy. — 53.0% (p ≈ .89 vs anchor) (p. 5): "widening rollout diversity (temperature 0.9, effective batch 16) sustains 35% higher entropy over a 3× longer horizon, yet its checkpoint evaluates at 53.0%, null against anchor and defaults"
- Executing the tool loop during rollout repairs the collapsing 2B SFT agent under outcome GRPO, matching 4B SFT. — 4.3% -> 58.7% True Answer (p = 4.5e-129, n=3) (p. 1): "the 2B SFT anchor, which completes only 4.3% of evaluation trajectories, reaches 58.7% under multi-turn GRPO (p=4.5×10−129 , n=3 seeds), matching a 4B SFT agent at half the parameters"
- Nearly all multi-turn repair gains accrue in the pre-saturation window before within-group reward variance collapses. — 4.0% -> 52.0% by step 25 (48 of 52 points) (p. 5): "Checkpoint-level evaluation traces the causal path (Figure 1): 4.0% → 52.0% by step 25 (p<10−15 ), precisely the window in which within-group reward variance still exists, then rising to 64% at step 50"

- Boundary (search pipeline): Because single-turn RLVR was tested only at 4B (where SFT already reached 53.7%) and multi-turn RLVR only at 2B (where SFT collapsed to 4.3%), the experiment does not measure whether multi-turn RLVR lifts 4B/9B above their ~54–56% plateau; additionally, the single-turn sweep had a higher background of transport-level backend errors (9–22 per run) than the later corrected-services multi-turn runs (0–6 per run).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11854v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11854
- Versioned PDF: https://arxiv.org/pdf/2612.11854v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-01.xml` (SHA-256 `58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11854 (captured bytes SHA-256 `ec276042159d1ca33653c946dc027d5b5f0bab6dcdbbe17518c968f85ed7c6f5`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.11854.html` (SHA-256 `e228f8a32a55abcf40a533984cefd0fec384aa60a18200ff6301799bdb26fcdf`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 176

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
