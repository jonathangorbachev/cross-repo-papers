---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0F076DAFAA5D0A63
title: "Shared Gaussianization: What Gaussian Regularizers Certify About Contrastive Learning, and What They Miss"
authors: ["Ruoyu Zhao", "Yuting Chen", "Jinheng Zhang", "Zhehao Zou", "Tong Che"]
year: 2026
doi: "10.48550/arxiv.2610.10299"
doi_type: arxiv-repository-doi
arxiv: "2610.10299v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10299"
latest_url: "https://arxiv.org/abs/2610.10299"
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
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c"
datacite_json_sha256: "5792a651d74d3f123a3460b97edfc80816801ea19da7102eb012b7566051d420"
arxiv_abs_html_sha256: "1f88fa7dba22657cf859ae632d24ae3e8bf3106d7c1b53c690113c494145f0b5"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Shared Gaussianization: What Gaussian Regularizers Certify About Contrastive Learning, and What They Miss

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

- `Digest: October 7–8`; ledger line 302; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Shared Gaussianization: What Gaussian Regularizers Certify About Contrastive Learning, and What They Miss** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: October 7–8` finding cell (verbatim): Shared Gaussianization shares population InfoNCE's minimizers and bounds its excess at a sharp square-root rate; in controlled d = 8, B = 256 models SG_0.2 reaches CKA 0.993 to InfoNCE versus 0.981 for LeJEPA and 0.811 for VICReg. Pure SG retains per-view style, and across 38 SG/SG_alpha encoders style survives exactly when the encoder's measured gain exceeds the alignment price. ([full text](https://arxiv.org/pdf/2610.10299v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): A direct theory of the LeJEPA/SIGReg regularizer that 9D's JEPA work depends on, with a measurable tuning rule, but the results are population-level and validated only on small controlled models. ([full text](https://arxiv.org/pdf/2610.10299v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- SG bounds the population InfoNCE excess at a square-root rate — square-root rate (p. 1): "under equal marginals it bounds the
√
InfoNCE excess by 4 · 33/4 𝛽 J plus an 𝑂 (J ) term."
- SG 0.2 and LeJEPA match InfoNCE on vMF (CKA) — 0.993 (p. 8): "With noisy positives and
no per-view style (vMF), SG0.2 and LeJEPA learn representations close to InfoNCE’s: CKA 0.993 and 0.981,
against 0.997 between InfoNCE seeds (Table 1)"
- Style survives exactly when an encoder's gain exceeds the price — 38 (p. 8): "Across 38 SG and SG𝛼 encoders,
every encoder with detected style has a gain above its
price (Fig. 3a)."
- Plug-in estimator has no aligned uniform minimizer — pair cosine (p. 6): "no aligned uniform law minimizes 𝔼 Ĵ𝑉 :
along the extremal family, 𝔼 Ĵ𝑉 has a unique minimizer,
with pair cosine"
- Optimization gap between InfoNCE and SG_0.2 — optimization gap (p. 1): "InfoNCE training also reaches a lower SG0.2 loss than SG0.2
training from scratch, which points to an optimization gap."
- Population-level guarantees — population statements (p. 9): "Our guarantees are population statements (equal marginals, infinitely many"

- Boundary (search pipeline): Says nothing about robot data, action-conditioned world models or downstream closed-loop benefit; all experiments are small controlled latent models, and the paper's own limits show the certificate's second term dominates in the loss range of trained encoders, so it does not establish that an SG-trained encoder is preferable in practice.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.10299v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.10299
- Versioned PDF: https://arxiv.org/pdf/2610.10299v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-16.xml` (SHA-256 `ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10299 (captured bytes SHA-256 `5792a651d74d3f123a3460b97edfc80816801ea19da7102eb012b7566051d420`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 302

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

