---
type: paper
provenance: external-literature
paper_id: PPR-DOI-409B76DCE3893CC1
title: "When and Why Muon Wins: A Complexity-Theoretic Separation from SGD"
authors: ["Hongyi Tao", "Dingzhi Yu", "Difan Zou", "Lijun Zhang"]
year: 2026
doi: "10.48550/arxiv.2611.41906"
doi_type: arxiv-repository-doi
arxiv: "2611.41906v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.41906"
latest_url: "https://arxiv.org/abs/2611.41906"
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
categories: ["cs.LG", "cs.AI", "cs.CL", "math.OC", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "c64c907a086b24473a31871e2d8e207d1139a6e95097ea54acceabc52b4a5cfd"
datacite_json_sha256: "25171159ac07fe180c161c86e6cf6b8160065d8024cae9d3599b7af916ba8e27"
arxiv_abs_html_sha256: "bab5011e73194ecb512fac38f1458919c60cc0687a32af03cb739df430a30b81"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# When and Why Muon Wins: A Complexity-Theoretic Separation from SGD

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

- `Digest: November 30–December 3`; ledger line 113; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **When and Why Muon Wins: A Complexity-Theoretic Separation from SGD** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Under operator-norm smoothness, nuclear-norm stationarity, and positive semidefinite gradient-noise covariance Σ^2 for 3 ≤ m ≤ n, the authors prove matching worst-case complexity bounds showing Muon removes explicit matrix-dimension factors to achieve a Θ(m) speedup over vanilla SGD and SGDM under isotropic noise (χ(Σ) = 1) and up to Θ(m^2) under spectrally concentrated noise (χ(Σ) ≍ m). Across ResNet-20 on CIFAR-10, nanoGPT-124M, LLaMA-130M and LLaMA-1.34B on C4, and Pythia-6.9B checkpoints, the paper reports nearly isotropic noise in CNN layers (χ̂ ≈ 1) with negligible Muon-vs-SGDM gap, versus strong spectral concentration in LLM attention and MLP blocks (χ̂ ≫ 1) where Muon reduces LLaMA-1.34B final validation loss from 6.22 to 3.22. ([full text](https://arxiv.org/pdf/2611.41906v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Offers a sharp theoretical explanation for why Muon accelerates LLM pretraining while providing little gain over SGDM on CNNs, identifying gradient-noise spectral concentration as the governing structural quantity. Bounded by worst-case operator-norm smoothness and exact msign assumptions without theoretical AdamW bounds, and in the visible excerpt (pages 1–13 and 93–97 only) the full empirical protocols, seeds, and budgets are omitted. ([full text](https://arxiv.org/pdf/2611.41906v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Muon worst-case complexity speedup over SGD and SGDM ranges from Θ(m) under isotropic noise to Θ(m^2) under spectrally concentrated noise. — Θ(m) to Θ(m^2) (p. 1): "Consequently, Muon achieves a provable
complexity speedup over SGD and SGDM ranging from Θ(m) under isotropic noise to
Θ(m2 ) under spectrally concentrated noise."
- CNN layers exhibit nearly isotropic gradient noise spectra and negligible final performance difference between Muon and SGDM. — χ̂ ≈ 1 (negligible gap) (p. 4): "CNN layers exhibit nearly isotropic noise spectra
(χb ≈ 1) and show negligible final performance difference between Muon and SGDM."
- LLM attention (QKV) and MLP expansion blocks show strong spectral concentration where Muon accelerates pretraining and lowers 1.34B validation loss. — 6.22 to 3.22 (p. 4): "Conversely, LLM attention (QKV) and MLP expansion blocks exhibit strong spectral
concentration (χb ≫ 1), where Muon substantially accelerates pretraining and reduces
final validation loss on the 1.34B model from 6.22 to 3.22."

- Boundary (search pipeline): Pages 14–92 (containing the SGD/SGDM proofs in Section 5, full experimental protocols in Section 6, and Appendices) are omitted in the provided text, leaving token budgets, seed counts, hyperparameter tuning details, exact χ̂ values, and whether AdamW was compared empirically unobserved; theoretical bounds assume exact msign updates rather than Newton–Schulz approximations and fixed (η, β) schedules.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.41906v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.41906
- Versioned PDF: https://arxiv.org/pdf/2611.41906v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-16.xml` (SHA-256 `c64c907a086b24473a31871e2d8e207d1139a6e95097ea54acceabc52b4a5cfd`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.41906 (captured bytes SHA-256 `25171159ac07fe180c161c86e6cf6b8160065d8024cae9d3599b7af916ba8e27`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.41906.html` (SHA-256 `bab5011e73194ecb512fac38f1458919c60cc0687a32af03cb739df430a30b81`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 113

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
