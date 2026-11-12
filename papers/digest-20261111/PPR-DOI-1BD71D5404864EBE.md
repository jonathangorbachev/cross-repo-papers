---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1BD71D5404864EBE
title: "Massive Activations Confound Sparse Autoencoders"
authors: ["Nathan Delisle", "Chenhao Tan"]
year: 2026
doi: "10.48550/arxiv.2611.13548"
doi_type: arxiv-repository-doi
arxiv: "2611.13548v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13548"
latest_url: "https://arxiv.org/abs/2611.13548"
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
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5"
datacite_json_sha256: "4a92c285193dbcc5c0e9e1a39482b54bd4d0463629ca060a7463e974e533011f"
arxiv_abs_html_sha256: "c6639d301091388ff93202df9ee611c984072df120bc491af40cad6198cdafec"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Massive Activations Confound Sparse Autoencoders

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

- `Digest: November 11`; ledger line 293; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Massive Activations Confound Sparse Autoencoders** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): Standard SAE evaluation is dominated by a PC1 direction that can carry up to 99.9% of activation variance: Qwen-2.5-7B TopK SAEs report 99.96% of variance explained while leaving 33.0% of content variance unexplained, and their top-50 sharing is 6.0% against 47.8% dictionary-wide. PC1 bypass raises top-50 sharing to 73–99.5% and cuts held-out content FVU by 0.8–33.9%. ([full text](https://arxiv.org/pdf/2611.13548v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The repair is validated on dictionary quality and on a small subject–verb agreement edit, so it supports a better feature-selection rule for a fixed model and layer, not the claim that SAE features are the units the model uses or that a downstream safety monitor improves. The paper measures one middle layer per model and does not test whether the corrected ranking transfers to another layer, task or scale. ([full text](https://arxiv.org/pdf/2611.13548v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Reported variance explained understates error outside PC1 by roughly the dominance factor. — Qwen-2.5-7B: 99.96% of activation variance explained, 33.0% of content variance unexplained, about 890× understatement (p. 6): "The reported score therefore conceals substantial reconstruction error outside PC1. Our Qwen-2.5-7B
SAEs explain 99.96% of activation variance while leaving 33.0% of the content variance unexplained,
an understatement of approximately 890×."
- PC1 bypass raises top-50 cross-seed sharing in every model that shows the inversion. — Top-50 sharing rises from 4–39.5% to 73–99.5% across affected models (p. 8): "In all models that show the inversion, top-50 sharing increases, from 4–39.5% to 73–99.5% (Figure 5,
left)."
- A magnitude penalty on the TopK code restores reproducibility without changing sparsity or reconstruction materially. — GPT-2 block 6, β = 0.3, five seeds: top-50 sharing 6.4% to 94.9%, mean L0 64.00 to 63.47, content FVU 0.1394 to 0.1387 (p. 6): "At
β = 0.3, mean pairwise sharing among the top 50 features rises from 6.4% to 94.9%. Sparsity and
reconstruction stay roughly constant: mean L0 goes from 64.00 to 63.47, and content FVU goes from
0.1394 to 0.1387 (Figure 4, left)."
- Bypass also improves held-out reconstruction of the variance outside PC1. — Content FVU falls by 0.8–33.9% in every model (p. 8): "Held-out content FVU decreases by 0.8–33.9% in
every model (Figure 5, right)."
- The corrected ranking produces features that are more useful for a behavioural edit. — Subject–verb agreement edit success, three seeds: post-hoc 9.0%/31.9%/4.2% and bypass 7.1%/37.5%/2.0% on GPT-2, Pythia-1.4B and Qwen-2.5-7B, against 0% for the standard top 50 (p. 9): "Averaged over three seeds, post-hoc selection raises success from 0% to 9.0%, 31.9%,
and 4.2% on GPT-2, Pythia-1.4B, and Qwen-2.5-7B; bypass gives success rates of 7.1%, 37.5%, and
2.0%."
- Released dictionaries show the same confound where preprocessing does not remove the dominant direction. — Median content-to-total FVU ratio 2.1 for Gemma Scope 2, 1.49 for Pythia, 98.8 for unfiltered Qwen Scope (p. 9): "The median content-to-total FVU ratios are 2.1 for Gemma
Scope 2, 1.49 for Pythia, and 98.8 for unfiltered Qwen Scope."

- Boundary (search pipeline): It does not establish that PC1-free dictionaries recover the features the model computes with: improved cross-seed sharing, lower content FVU and better automated-interpretability AUROC are dictionary-quality measurements, and the only behavioural check is a subject–verb agreement edit. The non-identifiability result is proved for an isolated rank-one signal, and the empirical confound is reported for one middle layer of each model, so neither the mechanism nor its prevalence across depth is established. It also does not show that a safety monitor or a data-attribution decision built on these features improves.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13548v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13548
- Versioned PDF: https://arxiv.org/pdf/2611.13548v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-29.xml` (SHA-256 `15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13548 (captured bytes SHA-256 `4a92c285193dbcc5c0e9e1a39482b54bd4d0463629ca060a7463e974e533011f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 293

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

