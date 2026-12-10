---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9E9D3146BFF8D7D4
title: "Delayed Robustness Is Not Grokking"
authors: ["Stijn van den Beemt", "Twan van Laarhoven", "Marco Loog"]
year: 2026
doi: "10.48550/arxiv.2611.41174"
doi_type: arxiv-repository-doi
arxiv: "2611.41174v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.41174"
latest_url: "https://arxiv.org/abs/2611.41174"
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
digest_date: 2026-12-03
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8"
datacite_json_sha256: "9f0a7e0baaa271e83203015792383de74b622f359fce589ea631e1c6aef83a11"
arxiv_abs_html_sha256: "7c13ba5e982893244cda8ab26762e4ce3fb8fcf5e852d03324b5a48c3f9a1c3a"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Delayed Robustness Is Not Grokking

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

- `Digest: November 30–December 3`; ledger line 496; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Delayed Robustness Is Not Grokking** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): On 4-layer ReLU MLPs (width 200) trained on 1000 MNIST samples (1 000 000 iterations for cross-entropy, 10^7 for MSE; ϵ = 0.06, 10-step PGD with step size 0.0156) and width-16 ResNet18 without batch normalization on 50 000 CIFAR10 samples (1 000 000 iterations), delayed robustness to PGD disappears under AutoAttack+ and ScaledPGD (with smax = 20) in CIFAR10 ResNet18 and drops sharply in MNIST MLPs. Intervening on the training pathologies eliminates delayed robustness in MNIST MLPs—via AMSGrad (δ = 10−8) or Adam (δ = 10−4) under MSE loss, or 64-bit precision under cross-entropy—while in unnormalized CIFAR10 ResNet18 AMSGrad suppresses the small noisy PGD gain under MSE and 64-bit cross-entropy only delays PGD onset, attributing the PGD phenomenon to weak attacks, gradient-scaling instability, dead neurons, and underflow/absorption softmax collapse rather than grokking. ([full text](https://arxiv.org/pdf/2611.41174v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Important methodological correction for overtraining dynamics, grokking, and adversarial robustness evaluations, showing that numerical precision limits (softmax collapse) and optimizer gradient-scaling instability can masquerade as phase-transition robustness under standard PGD. Sharp scope boundaries: experiments cover only 1000-sample MNIST MLPs and unnormalized CIFAR10 ResNet18 models with figure-only rather than tabulated accuracy metrics, residual robustness persists under AA+ and ScaledPGD in unstable MNIST MLPs without formal verification, and modern normalized architectures are only discussed by extrapolation. ([full text](https://arxiv.org/pdf/2611.41174v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Interventions against softmax collapse and Adam gradient scaling eliminate delayed robustness — no delayed robustness emerges (p. 1): "Using interventions to solve the softmax collapse and gradient scaling issues, we show that no delayed robustness emerges. We must therefore conclude that delayed robustness is not grokking."
- ScaledPGD bypasses softmax collapse and 64-bit precision eliminates delayed robustness in MNIST CE MLPs — far lower adversarial accuracy under ScaledPGD; completely absent in 64-bit (p. 4): "Using ScaledPGD, we obtain a far lower adversarial accuracy, just like using AA+ did in figure 1. When training with 64-bit precision, delayed robustness is completely absent and all metrics are stable."
- 64-bit precision stops most softmax collapse and eliminates delayed robustness in MNIST CE MLPs — no delayed robustness with 64-bit precision (p. 6): "By increasing the model’s precision to 64 bits, we stopped the majority of collapse and thereby also all the subsequent effects, which confirms that numerical errors were their cause. We again also saw no delayed robustness with 64 bit precision."
- Overtrained CIFAR10 ResNet18 models remain vulnerable to AA+ (MSE) and ScaledPGD (CE) — AA+ fully effective (MSE); fully vulnerable to ScaledPGD (CE) (p. 6): "In ResNets trained on CIFAR10 using mean squared error and Adam, AA+ was still fully effective. ResNets trained using cross-entropy loss showed delayed robustness to PGD, but were still fully vulnerable to ScaledPGD."

- Boundary (search pipeline): Adversarial accuracies, local complexity values, and dead-neuron percentages are reported exclusively through log-scaled plots without summary tables, preventing exact quantitative extraction across seeds; the hypothesized causal link from slingshots to dead neurons and modern normalized architectures are not directly tested.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.41174v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.41174
- Versioned PDF: https://arxiv.org/pdf/2611.41174v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-15.xml` (SHA-256 `e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.41174 (captured bytes SHA-256 `9f0a7e0baaa271e83203015792383de74b622f359fce589ea631e1c6aef83a11`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.41174.html` (SHA-256 `7c13ba5e982893244cda8ab26762e4ce3fb8fcf5e852d03324b5a48c3f9a1c3a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 496

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
