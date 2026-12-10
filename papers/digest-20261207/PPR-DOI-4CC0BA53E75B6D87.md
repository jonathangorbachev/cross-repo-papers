---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4CC0BA53E75B6D87
title: "Critical Batch Size for LLM Policy Optimization"
authors: ["Rachit Bansal", "Clara Mohri", "Natalie Abreu", "David Alvarez-Melis", "Sham Kakade"]
year: 2026
doi: "10.48550/arxiv.2612.07110"
doi_type: arxiv-repository-doi
arxiv: "2612.07110v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07110"
latest_url: "https://arxiv.org/abs/2612.07110"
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
datacite_json_sha256: "c2b288da0a03b4077cc736c884ae7033a1c28adaaec7b117d4a723140cd8ed99"
arxiv_abs_html_sha256: "1bb32690f109d3e7cf870269044d66e600520d9c8afc125b97185733cfc93bef"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Critical Batch Size for LLM Policy Optimization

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

- `Digest: December 7`; ledger line 193; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Critical Batch Size for LLM Policy Optimization** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): Across over 250 on-policy GRPO configurations (~26K GPU hours) training Qwen2.5-Math-1.5B-Instruct on DAPO-Math and evaluating mean@1 on 933 AIME 1983–2024 problems, the authors find that scaling prompts sustains inverse steps-to-target scaling to much larger critical batch sizes for 50% accuracy—B* ≈ 3.6K prompts (N* ≈ 58K sequences) at K = 16 and B* ≈ 2.1K (N* ≈ 136K) at K = 64—than scaling rollouts per prompt, where K* ≈ 60 (N* ≈ 7.7K) at B = 128 and K* ≈ 21 (N* ≈ 22K) at B = 1024, reaching the target in 21 versus 62 steps at N = 16,384 sequences for (1024, 16) versus (128, 128). Optimal learning rate scales roughly with the square root of B up to the CBS (exponent 0.50 (±0.03) at K = 16) while remaining near-constant across K, fitted B* grows from approximately 2.1K at 35% to 8.2K at 62% target accuracy, upsampling 64 rollouts for advantage estimation or changing the KL coefficient from 10^-3 to 10^-2 minimally affects steps-to-target, and four-GPU wall-clock time bottoms out at 2.5 to 2.8 hours across B = 128 to 1024 (down from 19 hours at B = 4). ([full text](https://arxiv.org/pdf/2612.07110v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Directly guides post-training compute and parallelism allocation by showing on-policy GRPO scales efficiently to tens of thousands of sequences along the prompt axis—far beyond standard RL batch sizes—while rollout scaling saturates early with a flat optimal learning rate. Sharp boundary: measured on a single 1.5B math model, dataset, and unclipped on-policy GRPO setup without multi-seed variance estimates, and fixed-node wall-clock gains already saturate between B = 128 and B = 1024 due to vLLM generation batching limits. ([full text](https://arxiv.org/pdf/2612.07110v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Critical batch size when scaling prompts B at K = 16 and K = 64 — B* ≈ 3.6K (N* ≈ 58K) at K = 16; B* ≈ 2.1K (N* ≈ 136K) at K = 64 (p. 7): "The fitted critical batch sizes are B ∗ ≈ 3.6K prompts for K = 16 and B ∗ ≈ 2.1K prompts for K = 64, corresponding to N ∗ ≈ 58K and 136K sequences per step, respectively."
- Critical batch size when scaling rollouts K at B = 128 and B = 1024 — K* ≈ 60 (N* ≈ 7.7K) at B = 128; K* ≈ 21 (N* ≈ 22K) at B = 1024 (p. 7): "The fitted critical batch sizes are K ∗ ≈ 60 for B = 128 and K ∗ ≈ 21 for B = 1024, corresponding to N ∗ ≈ 7.7K and 22K sequences per step."
- Fitted critical prompt size growth across target accuracies (35% to 62%) — ~2.1K to 8.2K prompts (power-law exponent 2.3) (p. 9): "The measured critical prompt size grows from about 2.1K to 8.2K and we fit a power-law with exponent 2.3."
- Non-monotonic wall-clock time to 50% accuracy on a four-GPU node (K = 16) — 19 h (B=4) to 2.5–2.8 h (B=128–1024) (p. 10): "For the prompt sweep at K = 16, it decreases from approximately 19 hours at B = 4 to 2.5 hours at B = 128, remains between 2.5 and 2.8 hours through B = 1024, and increases at larger batches."

- Boundary (search pipeline): Single seed per (batch configuration, learning rate) cell with no across-seed error bars, restricted to fully on-policy GRPO (no off-policy mini-batching or PPO ratio clipping), evaluated only via single-sample mean@1 on AIME without out-of-domain or pass@k metrics, and pages 12–20 (remaining limitations and theoretical proofs) are omitted in the provided text.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.07110v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.07110
- Versioned PDF: https://arxiv.org/pdf/2612.07110v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-02.xml` (SHA-256 `6e219904dda2722509bb23ef280299e01b41485126a3d23ae4a8497a2ae100df`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.07110 (captured bytes SHA-256 `c2b288da0a03b4077cc736c884ae7033a1c28adaaec7b117d4a723140cd8ed99`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.07110.html` (SHA-256 `1bb32690f109d3e7cf870269044d66e600520d9c8afc125b97185733cfc93bef`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 193

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
