---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B7E0BBC73DE40D98
title: "What Predicts Forgetting in LoRA Fine-Tuning Across Optimizers"
authors: ["Zhiyong Jin"]
year: 2026
doi: "10.48550/arxiv.2612.02912"
doi_type: arxiv-repository-doi
arxiv: "2612.02912v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.02912"
latest_url: "https://arxiv.org/abs/2612.02912"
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
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "48d3c8fcd756f8d4ce7d000fb96584d1e94f3b849eea94363fc1fdf7bd5145e5"
datacite_json_sha256: "67bdd1ce33dcebce071400c89278980218c26e7495665e6efcf91fb962bb7ac0"
arxiv_abs_html_sha256: "631f418c299e5b2de82099ba4fd5ebe09941fb3dc6f9aa24561c98e28cfb6fc2"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# What Predicts Forgetting in LoRA Fine-Tuning Across Optimizers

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

- `Digest: November 30–December 3`; ledger line 227; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **What Predicts Forgetting in LoRA Fine-Tuning Across Optimizers** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Fine-tuning Llama-3.2 1B and 3B with LoRA (rank 8) on GSM8K and MetaMathQA across five optimizers, Jin finds that weight distance (∥∆W∥F) and new-task forward KL predict held-out optimizers poorly in leave-one-optimizer-out isotonic regression (LOMO R2 <= 0.11 across all four settings, vs >= 0.56 in-sample; at equal KL, MoFO, AdEMAMix, and subspace-restricted AdamW forget 20–80% more WikiText loss than AdamW), whereas the general-text K-FAC Fisher form tr(∆W⊤ G ∆W Σ) transfers across every setting (LOMO R2 0.55–0.79; >= 0.37 across all single-optimizer removals). Its gradient-free input factor ∥∆W∥Σ matches K-FAC for attention (q, v) adapters (LOMO R2 0.67–0.77) but drops to 0.22 when adapting all linear layers, and causally removing the 90%-energy principal subspace of general-text inputs (427 of 2,048 directions) on 1B MetaMath reduces WikiText forgetting ninefold (0.112 to 0.012) at unchanged GSM8K accuracy (18.0 vs 18.5) and KL (1.88 vs 1.93) while random and least-energy controls of the same dimension fail to reduce forgetting (0.117 and 0.138). ([full text](https://arxiv.org/pdf/2612.02912v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Crucial for post-training and continual learning: shows that new-task KL divergence—widely used as a proxy or regularizer to limit forgetting—can stay fixed while forgetting drops ninefold, and establishes general-text K-FAC curvature as the geometric quantity that transfers across optimizers. Scoped to LoRA (r = 8) supervised fine-tuning on Llama-3.2 1B and 3B grade-school math, with single-seed sweeps at 3B and on all-linear adapters, trajectory-pooled LOMO evaluation, and forgetting measured primarily as WikiText/C4 LM loss rather than non-chance downstream tasks. ([full text](https://arxiv.org/pdf/2612.02912v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Weight distance and new-task forward KL fail out-of-sample prediction across optimizers in every setting. — LOMO R2 <= 0.11 (max 0.39 in any reduced pool) (p. 6): "∥∆W ∥F and KL have LOMO R2 of at most 0.11 in every setting and seed, and in no pool obtained by removing one optimizer does either exceed 0.39."
- The K-FAC Fisher form transfers across held-out optimizers in all four model, dataset, and adapter-placement settings. — LOMO R2 0.55–0.79 (min 0.37 across all reduced pools) (p. 6): "K-FAC is the only predictor that transfers in every setting: its LOMO R2 is 0.55–0.79, and at least 0.37 in every reduced pool of every seed (the minimum occurs on one seed of 1B MetaMath; in every other setting the minimum is 0.45 or higher)."
- Removing the 90%-energy principal general-text input subspace cuts WikiText forgetting ninefold without hurting GSM8K accuracy. — WikiText forgetting 0.112 → 0.012 (90%) and 0.004 (95%); GSM8K 18.0 vs. 18.5 (p. 6): "Removing it reduces WikiText forgetting from 0.112 to 0.012 (90%) and 0.004 (95%), with a similar reduction on C4 even though P is computed on WikiText. At 90%, GSM8K accuracy is unchanged within seed variation (18.0 vs. 18.5)"
- The principal-subspace projection dissociates forgetting from new-task KL divergence. — KL 1.88 vs. 1.93 while forgetting drops ninefold (p. 10): "It leaves the new-task KL unchanged (1.88 vs. 1.93) and reduces forgetting ninefold, so a fixed KL budget does not bound forgetting."

- Boundary (search pipeline): LOMO R2 pools sequential checkpoints within runs (sampled every 50 steps) rather than independent run endpoints and restricts evaluation to the fitted predictor range without extrapolation; all-linear intervention is single-seed and does not test additionally constraining output-gradient sensitivity G; downstream capability preservation is largely untested on non-chance benchmarks.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.02912v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.02912
- Versioned PDF: https://arxiv.org/pdf/2612.02912v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-20.xml` (SHA-256 `48d3c8fcd756f8d4ce7d000fb96584d1e94f3b849eea94363fc1fdf7bd5145e5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.02912 (captured bytes SHA-256 `67bdd1ce33dcebce071400c89278980218c26e7495665e6efcf91fb962bb7ac0`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.02912.html` (SHA-256 `631f418c299e5b2de82099ba4fd5ebe09941fb3dc6f9aa24561c98e28cfb6fc2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 227

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
