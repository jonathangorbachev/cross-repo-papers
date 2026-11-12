---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D01EEECFE4A6DAED
title: "EASE-KV: Diagnosing the Gap Between Memory Availability and Effective Use"
authors: ["Di Lu", "Zechen Li", "Xuanyu Yue", "Jiabo Fan", "Hao Xue", "Flora D. Salim"]
year: 2026
doi: "10.48550/arxiv.2611.11299"
doi_type: arxiv-repository-doi
arxiv: "2611.11299v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11299"
latest_url: "https://arxiv.org/abs/2611.11299"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-11-10
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e"
datacite_json_sha256: "3dbb31b93f48f160b45113ce61c658b90fc66aab73c9cdaed41ff31cb673a473"
arxiv_abs_html_sha256: "3694779164b6743a57088bd95b8db667de0fb20dfba92ce6d901b67d9b5ce924"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# EASE-KV: Diagnosing the Gap Between Memory Availability and Effective Use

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

- `Digest: November 10`; ledger line 166; section: CELL and 9D memory architecture; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **EASE-KV: Diagnosing the Gap Between Memory Availability and Effective Use** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): Causal cross-fact encoding beats matched block-diagonal encoding on the controlled compositional task by 25.0 points for Qwen 7B (79.5% vs 54.5%) and by 10.0 points for Llama 8B (64.0 to 74.0) and Gemma 12B (69.0 to 79.0), while the tested inference-time bridges stay 21-22 points below session-level encoding. With stored KV states fixed, diagnostic evidence-guided allocation lifts LongMemEval from 31.2% to 38.4% and hand-specified recency recovers 19.5 of a 20.9-point temporal gap, but binary correctness gives informative reward contrast for only 53.0% of query groups against 73.6% under shaped reward. ([full text](https://arxiv.org/pdf/2611.11299v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This separates three failure modes a 9D memory design would otherwise conflate, and the 7.2-point fixed-state allocation gain is a cheap read-side intervention a CELL decoder could test without retraining. It does not establish a deployable policy: the oracle allocations use evidence labels and the learned policies land within 1.5 points of the strong reference. ([full text](https://arxiv.org/pdf/2611.11299v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Causal cross-fact visibility, not memory content, drives the large compositional gain — independent 46.5%, block-diagonal 54.5%, causal 79.5% on the controlled task; matched block-diagonal to causal difference 25.0 points (p. 6): "Figure 2(a) reports 46.5%, 54.5%, and 79.5% accuracy for these three conditions, respectively."
- The encoding effect replicates on two other model families at a smaller magnitude — Qwen 7B +25.0 points, Llama 8B +10.0 points (64.0 to 74.0), Gemma 12B +10.0 points (69.0 to 79.0), matched block-diagonal to causal (p. 6): "Causal encoding improves accuracy by 25.0 percentage points for Qwen and by 10.0 points for both Llama and Gemma."
- Evidence-guided allocation improves LongMemEval accuracy with the stored states unchanged, but leaves a residual gap to text — 31.2% unsteered to 38.4% diagnostic allocation (+7.2 points) against 51.6% text reference; 20.4-point initial gap, 13.2-point residual, Qwen2.5-7B (p. 6): "On LongMemEval, diagnostic evidence-guided allocation raises latent accuracy from 31.2% to 38.4% with unchanged candidates, KV states, and backbone."
- Binary correctness leaves many query groups with no within-group reward contrast — 53.0% of sampled query groups informative under binary correctness vs 73.6% under the evaluated shaped-reward setting (p. 8): "The reported reward-resolution comparison shows that shaping increases informative groups from 53.0% to 73.6%; a separate audit associates 27.9% of shaping pseudo-gradient updates with informative contrast."
- Temporal conflict shows the allocation interface can express a recency preference, but the learned policy does not match the hand-specified control — hand-specified recency 76.4%, timestamped text 77.8%, unsteered latent 56.9%, learned policy 70.8%; recency recovers 19.5 of the 20.9-point gap (p. 7): "In temporal conflict, hand-specified recency reaches 76.4%, compared with 77.8% for timestamped text and 56.9% for the latent reference; the learned allocation policy reaches 70.8%."

- Boundary (search pipeline): Does not establish a deployable allocation policy: the evidence-guided and recency allocations are diagnostic oracles, and learned policies do not beat the strong reference (75.5 and 73.5 against 75.0). Does not establish that the encoding effect generalizes past the constructed compositional task and LongMemEval, or that the 25.0-point Qwen gap transfers at magnitude (10.0 points on Llama and Gemma). Does not establish that the three interfaces are exhaustive or that their effects compose in a joint system.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.11299v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.11299
- Versioned PDF: https://arxiv.org/pdf/2611.11299v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-22.xml` (SHA-256 `4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11299 (captured bytes SHA-256 `3dbb31b93f48f160b45113ce61c658b90fc66aab73c9cdaed41ff31cb673a473`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 166

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

