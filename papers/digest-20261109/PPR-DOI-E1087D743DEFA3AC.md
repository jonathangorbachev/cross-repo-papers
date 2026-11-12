---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E1087D743DEFA3AC
title: "NotaryMark: Multi-Bit Watermarking for Black-Box DatasetUsage Auditing in Text-to-Image Diffusion Models"
authors: ["Xinyi Yu", "Linkang Du", "Zhou Su", "Min Chen", "Yuntao Wang", "Zhikun Zhang"]
year: 2026
doi: "10.48550/arxiv.2611.08985"
doi_type: arxiv-repository-doi
arxiv: "2611.08985v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.08985"
latest_url: "https://arxiv.org/abs/2611.08985"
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
categories: ["cs.CR"]
primary_category: "cs.CR"
digest_date: 2026-11-09
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341"
datacite_json_sha256: "ac28a883e4eb67d8a25ce8cd791ed41bed124031bd781cf52d8501def992651a"
arxiv_abs_html_sha256: "f2a2f27b97d5ad2c6ab5a7146a4c6d54c1a6706678909f542f8906c99f085bd1"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# NotaryMark: Multi-Bit Watermarking for Black-Box DatasetUsage Auditing in Text-to-Image Diffusion Models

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

- `Digest: November 9`; ledger line 322; section: Robot datapoint value and model-relative learnability; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **NotaryMark: Multi-Bit Watermarking for Black-Box DatasetUsage Auditing in Text-to-Image Diffusion Models** · P3
- `Digest: November 9` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): NotaryMark embeds a multi-bit watermark aligned with the latent denoising of diffusion models so that it survives sampling, and is evaluated on three datasets and three diffusion models at capacities from 8 to 1024 bits. It reports average bit accuracy of 0.85-0.90 at capacities below 32 bits and 0.67-0.80 above 32 bits, against around 0.42-0.60 for existing multi-bit methods, with a voting scheme that improves accuracy at a budget of 30 queries. ([abstract](https://arxiv.org/abs/2611.08985))
- `Digest: November 9` relevance and boundary cell (verbatim): Dataset-use auditing is one route to attributing a model's behaviour to training data, which is the evidence a 9D attribution claim needs when retraining is impossible. Abstract-only: bit accuracy is a watermark-decoding rate, not evidence about which examples shaped a behaviour, and the abstract gives no false-positive rate on clean models, so a positive mark cannot be read as proof of unauthorized use. ([abstract](https://arxiv.org/abs/2611.08985))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.08985
- Versioned PDF: https://arxiv.org/pdf/2611.08985v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-15.xml` (SHA-256 `12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08985 (captured bytes SHA-256 `ac28a883e4eb67d8a25ce8cd791ed41bed124031bd781cf52d8501def992651a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 322

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

