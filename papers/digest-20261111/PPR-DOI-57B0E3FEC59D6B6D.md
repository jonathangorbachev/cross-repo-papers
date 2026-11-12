---
type: paper
provenance: external-literature
paper_id: PPR-DOI-57B0E3FEC59D6B6D
title: "Causal Attribution via Activation Patching"
authors: ["Amirmohammad Izadi", "Mohammadali Banayeeanzade", "Alireza Mirrokni", "Hosein Hasani", "Mobin Bagherian", "Faridoun Mehri", "Mahdieh Soleymani Baghshah"]
year: 2026
doi: "10.48550/arxiv.2603.13652"
doi_type: arxiv-repository-doi
arxiv: "2603.13652v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2603.13652"
latest_url: "https://arxiv.org/abs/2603.13652"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d"
datacite_json_sha256: "829e18906a298508db6d0510ae799615a22722ce4bd573d2d317b799c0c5e737"
arxiv_abs_html_sha256: "25d857d9100c8a83a8ddc5085f877b6324d3536a3960efc8174a6df08972f831"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Causal Attribution via Activation Patching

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

- `Digest: November 11`; ledger line 302; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Causal Attribution via Activation Patching** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v3; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper proposes CAAP, which attributes a Vision Transformer's prediction to individual image patches by inserting each patch's source-image activations into a neutral target context over an intermediate range of layers and reading the resulting target-class score, rather than using learned masks or input perturbations. Across multiple ViT backbones and standard metrics it reports that CAAP outperforms existing methods and produces more faithful and localized attributions. ([abstract](https://arxiv.org/abs/2603.13652))
- `Digest: November 11` relevance and boundary cell (verbatim): The design choice that matters is that attribution is defined by an internal activation intervention rather than an input or gradient proxy, which is exactly the distinction 9D's interpretability program wants between a diagnostic and a causal test. Abstract-only: the backbones, metrics and effect sizes are unnamed and faithfulness is scored on standard attribution metrics rather than against a downstream decision or a retrained model, so the abstract does not establish that better-localized maps change any intervention. ([abstract](https://arxiv.org/abs/2603.13652))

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

- Current record page: https://arxiv.org/abs/2603.13652
- Versioned PDF: https://arxiv.org/pdf/2603.13652v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-02.xml` (SHA-256 `bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2603.13652 (captured bytes SHA-256 `829e18906a298508db6d0510ae799615a22722ce4bd573d2d317b799c0c5e737`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 302

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

