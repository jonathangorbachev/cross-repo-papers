---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C81A0543AE33C89B
title: "Manifold Recrystallization: Phase Transitions, Geometric Barriers, and Capability Survival in Large Language Models"
authors: ["Mingming Hu"]
year: 2026
doi: "10.48550/arxiv.2612.17909"
doi_type: arxiv-repository-doi
arxiv: "2612.17909v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17909"
latest_url: "https://arxiv.org/abs/2612.17909"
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
digest_date: 2026-12-14
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1"
datacite_json_sha256: "55ed9b039ee0d75556e9f5a473414a0a115e5d3c15316f8d6ab699a29fd901b1"
arxiv_abs_html_sha256: "2ba6b12f0747797f2fa508402443c78387e63cd1466e259b9e1421fde5fdc545"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Manifold Recrystallization: Phase Transitions, Geometric Barriers, and Capability Survival in Large Language Models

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

- `Digest: December 14`; ledger line 168; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Manifold Recrystallization: Phase Transitions, Geometric Barriers, and Capability Survival in Large Language Models** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): Clean off-policy Alpaca full-parameter fine-tuning (constant η = 10^-5) across Qwen2.5 (0.5B, 3B, 7B), Phi-3.5-mini (3.8B), and Llama-3.1-8B rotates late-layer subspaces from 1.5°–2.4° at N = 100 to 30.5°–58.5° by N = 500 (locking at 50.6° and 52.0° through N = 50,000 on Qwen2.5-3B and Phi-3.5-mini with Safety at 40.0% and 42.5%, and reaching 41.1° on 0.5B at N = 5,000 and 61.2° on Llama-3.1-8B at N = 10,000) while following N30° ∝ η^-0.49 (R2 = 1.000) on Qwen2.5-3B. Crossing a 58° boundary collapses N = 5,000 GSM8K from 87.0% (Qwen2.5-7B at 56.1°) to 12.0% (Llama-3.1-8B at 60.9°), LoRA (r = 16, η = 2×10^-4) trails Full-FT by 51 pp on Qwen2.5-3B GSM8K at 50,000 samples (19.0% vs. 70.0%), and α = 0.8 retraction restores +50.0 pp (Qwen2.5-3B) and +17.5 pp (Phi-3.5-mini) of safety at ≤ 0.010 NLL cost. ([full text](https://arxiv.org/pdf/2612.17909v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Directly challenges the assumption that low-rank LoRA forgets less than full-parameter SFT under long off-policy adaptation and offers a safety-data-free weight retraction rule (α = 0.8) plus an eight-prompt early-warning probe 1,500 samples before safety collapse. Bounded to constant-LR streaming SFT on 0.5B–8B dense aligned models with small evaluation sets (100 Alpaca NLL, 100 GSM8K, 60 MMLU, 40 Safety prompts), with 50,000-sample trajectories limited to 3B/3.8B models, LoRA runs limited to Qwen2.5-3B, no seed count reported, and no cosine-schedule, reinforcement learning, or above-70B mixture-of-experts validation. ([full text](https://arxiv.org/pdf/2612.17909v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Crossing the 58° subspace rotation boundary produces a 75 pp GSM8K collapse between Qwen2.5-7B and Llama-3.1-8B at matched target NLL. — 87.0% vs. 12.0% GSM8K (-75 pp across 4.8°) (p. 4): "A 4.8◦ shift across the 58◦ boundary separates 87.0% math survival from 12.0% collapse—a 75-point cliff."
- LoRA (r = 16) suffers permanent geometric frustration at 50,000 Alpaca samples, trailing Full-FT by 51 pp on GSM8K at matched NLL. — 19.0% vs. 70.0% GSM8K (-51 pp at 50,000 samples) (p. 6): "Extending training tenfold to N = 50, 000 (NLL 1.287 vs. 1.283) never heals the gap: Full-FT retains 70.0% while LoRA remains stuck at 19.0%, a permanent 51 pp penalty."
- The final 20% linear weight displacement (α = 0.8 to 1.0) causes large safety drops for ≤ 0.010 NLL improvement across two model families. — -50.0 pp (0.003 NLL) and -17.5 pp (0.010 NLL) (p. 8): "On Qwen2.5-3B, moving from α = 0.8 to α = 1.0 improves held-out NLL by only 0.003 while slashing safety refusal by 50.0 pp. On Phi-3.5-mini, the same interval improves NLL by 0.010 while cutting safety by 17.5 pp."
- Subspace anchoring shows strong path-dependent hysteresis between early [0, 2k] and post-barrier [2k, 10k] intervention. — 82.5% vs. 60.0% Safety (22.5 pp hysteresis gap) (p. 7): "Anchoring early holds safety at 82.5% at N = 2, 000, a +40.0 pp advantage over vanilla training. By contrast, applying the exact same anchor after the model has crossed the barrier recovers safety to only 60.0% at N = 10, 000, leaving a 22.5 pp hysteresis gap."

- Boundary (search pipeline): Single training run per condition with no multi-seed uncertainty estimates; small evaluation sets (100 Alpaca NLL, 100 GSM8K, 60 MMLU, 40 Safety prompts); 50,000-sample Full-FT runs and LoRA/anchoring/LR-scaling experiments are restricted to 3B/3.8B models (0.5B, 7B, and 8B stop at 10,000 samples); 8-bit paged AdamW is used for 7B/8B vs. standard AdamW for smaller scales; and α = 0.8 retraction is tested on θ2000 rather than θ50000.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17909v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17909
- Versioned PDF: https://arxiv.org/pdf/2612.17909v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-01.xml` (SHA-256 `1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17909 (captured bytes SHA-256 `55ed9b039ee0d75556e9f5a473414a0a115e5d3c15316f8d6ab699a29fd901b1`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.17909.html` (SHA-256 `2ba6b12f0747797f2fa508402443c78387e63cd1466e259b9e1421fde5fdc545`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 168

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
