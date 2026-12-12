---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F3A2ECCD332118C0
title: "Sparse Feature Policy Unlearning Mitigates State Hallucination in Vision-Language-Action Models"
authors: ["Jiho Lee", "Jeongeun Park", "Heayoun Choi", "Taekyung Kim", "Eunwoo Kim"]
year: 2026
doi: "10.48550/arxiv.2610.09496"
doi_type: arxiv-repository-doi
arxiv: "2610.09496v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09496"
latest_url: "https://arxiv.org/abs/2610.09496"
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
categories: ["cs.RO", "cs.AI", "cs.LG"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ac1af7c563111da866add2651f1c7177d97f8e43111bd1417c071676787fa8c3"
datacite_json_sha256: "3edd08fd831e042ba8c2321acbde324127967ccef012cd827b87a1be6272cb3a"
arxiv_abs_html_sha256: "640f29122bda7b8c20cea69e762b7194cc0c72f0405fdc2f5073033187cfcc8e"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Sparse Feature Policy Unlearning Mitigates State Hallucination in Vision-Language-Action Models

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

- `Digest: October 7–8`; ledger line 328; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7–8` paper/priority cell (verbatim): **Sparse Feature Policy Unlearning Mitigates State Hallucination in Vision-Language-Action Models** · P1 †
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: October 7–8` finding cell (verbatim): SOUL selects hallucination- and success-associated sparse features (Top-k SAE, latent dimension 4096) in OpenVLA and π0.5 and unlearns the former with LoRA, reducing average hallucination from 55.0% to 33.5% and raising clean success from 27.5% to 52.2% while preserving 89% of previously successful behaviors. ([full text](https://arxiv.org/pdf/2610.09496v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Turns interpretable sparse-feature analysis into an intervention that changes closed-loop VLA behaviour, but feature discovery and evaluation share the same pick-and-place tasks and the main table reports no seed variance or held-out split. ([full text](https://arxiv.org/pdf/2610.09496v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- SOUL lowers average hallucination and raises clean success — 55.0%→33.5%; 27.5%→52.2% (p. 6): "hallucination rate from 55.0% to 33.5%, while
increasing clean success from 27.5% to 52.2%."
- Headline averages across the paper's settings — 21.7%p; 22.1%p; preserves 89% (p. 2): "21.7%p reduction in hallucination rate
and a 22.1%p improvement in task success while preserving
89% of behaviors that were successful before unlearning."
- Real-robot (Franka) effect of SOUL — +20%p; -22%p (p. 7): "SOUL increases clean success by an average
of 20%p while reducing hallucination failure by 22%p across
both settings."
- Preservation of previously successful / non-hallucinated behaviour — 89% preservation (p. 7): "an average preservation
rate of 89% across originally successful task executions
and non-hallucinated events."
- SAE configuration used for feature discovery — latent 4096; k = 100; kaux = 512 (p. 5): "latent dimension to 4096, the number of active features to
k = 100 and kaux = 512."

- Boundary (search pipeline): Does not establish an unbiased estimate: feature selection and evaluation share the same pick-and-place tasks with no reported held-out split, the main table carries no seed variance, and the claims are scoped to a bespoke state-hallucination definition on two architectures.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.09496v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.09496
- Versioned PDF: https://arxiv.org/pdf/2610.09496v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-14.xml` (SHA-256 `ac1af7c563111da866add2651f1c7177d97f8e43111bd1417c071676787fa8c3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09496 (captured bytes SHA-256 `3edd08fd831e042ba8c2321acbde324127967ccef012cd827b87a1be6272cb3a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 328

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

