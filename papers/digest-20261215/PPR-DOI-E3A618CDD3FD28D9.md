---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E3A618CDD3FD28D9
title: "LoCUS: Causally Localizing Concepts in the Weights of Vision Encoders"
authors: ["Francesco Gentile", "Francesco Tonini", "Massimiliano Mancini", "Lorenzo Vaquero", "Elisa Ricci"]
year: 2026
doi: "10.48550/arxiv.2612.22145"
doi_type: arxiv-repository-doi
arxiv: "2612.22145v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22145"
latest_url: "https://arxiv.org/abs/2612.22145"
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
digest_date: 2026-12-15
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804"
datacite_json_sha256: "5d2752f61a27da552b6df4a84490283ca370806def3d949a6c789bcc54387385"
arxiv_abs_html_sha256: "347c5b918f63e2b0e30919a2123a49b7aa64a281dead1818e2afda82e680d786"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# LoCUS: Causally Localizing Concepts in the Weights of Vision Encoders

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

- `Digest: December 15`; ledger line 214; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **LoCUS: Causally Localizing Concepts in the Weights of Vision Encoders** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): From unpaired images with and without a target concept, LoCUS localizes concepts under superposition in frozen vision encoders by learning a sparse set of low-rank slices of existing weight matrices whose removal suppresses the concept while preserving unrelated representations. On toy models it recovers ground-truth components with median cosine similarity above 0.96, on a ViT it selects only LoRA-injected matrices among more than 500 candidates, and across CLIP, SigLIP, and DINOv2 removing localized components improves Waterbirds worst-group accuracy by up to 34.9 points while more than doubling unsafe-to-safe retrieval on ViSU. ([abstract](https://arxiv.org/abs/2612.22145))
- `Digest: December 15` relevance and boundary cell (verbatim): Relevant to mechanistic interpretability under superposition and targeted safety or robustness editing directly in frozen encoder weights. Abstract-only: omits per-encoder baselines, general-capability retention metrics, rank and sparsity budgets, and exact ViSU retrieval scores. ([abstract](https://arxiv.org/abs/2612.22145))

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

- Current record page: https://arxiv.org/abs/2612.22145
- Versioned PDF: https://arxiv.org/pdf/2612.22145v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-07.xml` (SHA-256 `5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.22145 (captured bytes SHA-256 `5d2752f61a27da552b6df4a84490283ca370806def3d949a6c789bcc54387385`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.22145.html` (SHA-256 `347c5b918f63e2b0e30919a2123a49b7aa64a281dead1818e2afda82e680d786`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 214

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
