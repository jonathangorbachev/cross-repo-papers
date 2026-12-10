---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A46FAAA68C02BFA7
title: "What Do Foundation Models Know About Physics?"
authors: ["Meng Wang", "Mingyang Bao", "Xiangtai Li", "Shengqiong Wu", "Hao Fei"]
year: 2026
doi: "10.48550/arxiv.2612.08881"
doi_type: arxiv-repository-doi
arxiv: "2612.08881v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.08881"
latest_url: "https://arxiv.org/abs/2612.08881"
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
digest_date: 2026-12-08
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "c327a3e263ef3c0b103af086393cdd680834948a97714b896d33e9d1cda5cc58"
datacite_json_sha256: "0940d5ed8f61bf1ee2404d71c573e7d550651f2efbf15ef72c3fae21b2b9769d"
arxiv_abs_html_sha256: "2be588a23c30ffd5c0cbfb8eeb7ed285aae6def65fe01c7dd57c1b7d729c2ef5"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# What Do Foundation Models Know About Physics?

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

- `Digest: December 8`; ledger line 251; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **What Do Foundation Models Know About Physics?** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Probing visual, tactile, and audio foundation models alongside input controls and causal interventions on fixed predictors reveals that discriminative and latent-predictive models outperform pixel generators on object properties and position, while viewing-axis velocity is much harder and non-penetration stays near chance. Final-frame cues drive many readouts, fixed readouts break under temporal, viewpoint, and shape shifts despite remaining refittable, and causal prediction dependence—including through a frozen V-JEPA predictor—diverges from mere decodability. ([abstract](https://arxiv.org/abs/2612.08881))
- `Digest: December 8` relevance and boundary cell (verbatim): High-value model-physics and interpretability study across modalities showing final-frame shortcuts, non-penetration blind spots, and divergence between linear decodability and causal predictor use. Abstract-only: omits specific model architectures, dataset sizes, probe accuracies, intervention effect sizes, and per-modality results. ([abstract](https://arxiv.org/abs/2612.08881))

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

- Current record page: https://arxiv.org/abs/2612.08881
- Versioned PDF: https://arxiv.org/pdf/2612.08881v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-04.xml` (SHA-256 `c327a3e263ef3c0b103af086393cdd680834948a97714b896d33e9d1cda5cc58`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.08881 (captured bytes SHA-256 `0940d5ed8f61bf1ee2404d71c573e7d550651f2efbf15ef72c3fae21b2b9769d`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.08881.html` (SHA-256 `2be588a23c30ffd5c0cbfb8eeb7ed285aae6def65fe01c7dd57c1b7d729c2ef5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 251

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
