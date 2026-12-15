---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AAE1A69597ADE652
title: "Neural Networks Trained with Gradient Descent Provably Learn Brittle Classifiers on Natural Image Datasets"
authors: ["Eitan Rabinovich", "Yair Weiss"]
year: 2026
doi: "10.48550/arxiv.2612.22210"
doi_type: arxiv-repository-doi
arxiv: "2612.22210v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22210"
latest_url: "https://arxiv.org/abs/2612.22210"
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
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804"
datacite_json_sha256: "aaa54b78b7c3b6d9e16d77a1aa05860433bd669d6b957ec129abae29d1871c32"
arxiv_abs_html_sha256: "dfa2573e74f65bf8c1e72c9c5b49f8cda4cbac6d6dbe60acf0086d4e98599409"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Neural Networks Trained with Gradient Descent Provably Learn Brittle Classifiers on Natural Image Datasets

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

- `Digest: December 15`; ledger line 286; section: Model dynamics and physics; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Neural Networks Trained with Gradient Descent Provably Learn Brittle Classifiers on Natural Image Datasets** · P3
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): The authors prove that when training datasets lie on a low-dimensional linear subspace, randomly initialized gradient-based learning on any architecture whose first layer is linear produces brittle classifiers whose outputs can be changed significantly by small off-subspace perturbations, with an analogous result for CNNs and visual transformers of any depth when input patches lie in a subspace. Experiments on real image data and pretrained classifiers (e.g., CLIP and ViT16) show the theory also predicts behavior of common neural architectures when data only approximately lies in a subspace. ([abstract](https://arxiv.org/abs/2612.22210))
- `Digest: December 15` relevance and boundary cell (verbatim): Connects gradient-descent training dynamics to adversarial brittleness and safety failures in standard vision architectures. Abstract-only: states no perturbation budgets, attack success rates, estimated subspace dimensions, or quantitative empirical measurements on CLIP and ViT16. ([abstract](https://arxiv.org/abs/2612.22210))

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

- Current record page: https://arxiv.org/abs/2612.22210
- Versioned PDF: https://arxiv.org/pdf/2612.22210v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-07.xml` (SHA-256 `5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.22210 (captured bytes SHA-256 `aaa54b78b7c3b6d9e16d77a1aa05860433bd669d6b957ec129abae29d1871c32`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.22210.html` (SHA-256 `dfa2573e74f65bf8c1e72c9c5b49f8cda4cbac6d6dbe60acf0086d4e98599409`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 286

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
