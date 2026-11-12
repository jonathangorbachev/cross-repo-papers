---
type: paper
provenance: external-literature
paper_id: PPR-DOI-ED61AE12953014AE
title: "CLADE: Category-Level Answering from Deficient Evidence in Retrieval-Augmented Language Models"
authors: ["S M Rayeed", "Charles V. Stewart", "Yao Ma"]
year: 2026
doi: "10.48550/arxiv.2611.14355"
doi_type: arxiv-repository-doi
arxiv: "2611.14355v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14355"
latest_url: "https://arxiv.org/abs/2611.14355"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4"
datacite_json_sha256: "cca8a5219464a8bea3f91423ead8c4ee916c8253c177592bb44b21dd7f96f6f7"
arxiv_abs_html_sha256: "46d4ba17dd8cb27bd718558841f6810dac447a3d1633ae650c8e61d4da6c7f0b"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# CLADE: Category-Level Answering from Deficient Evidence in Retrieval-Augmented Language Models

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

- `Digest: November 11`; ledger line 272; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **CLADE: Category-Level Answering from Deficient Evidence in Retrieval-Augmented Language Models** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Shows that when retrieval returns passages that are accurate but coarser than the question requires, language models answer instead of abstaining: on biomedical questions from PrimeKG family-only passages reduce abstention by 13.8 points against uninformative passages and the resulting guesses are wrong about half the time, and a counterfactual test replacing an exact disease name with its broader family lowers abstention by 17.4 points against deleting the sentence. Given the correct family an ontology list contains the true answer in 98.5% of cases, but string matching finds that family on the page only 19.8% of the time and end-to-end recovery rises from 10.0% to 26.8% when the model chooses the family. ([abstract](https://arxiv.org/abs/2611.14355))
- `Digest: November 11` relevance and boundary cell (verbatim): The distinction between insufficient and resolvably coarse evidence specifies when an estimate should abstain, which 9D needs before treating absence of support as one failure mode. Abstract-only: the effects are abstention-rate shifts on two domains with no intervention on internal state, and the paper reports that confidence filtering, scaling to a larger model and explicit abstain instructions do not fix the behaviour. ([abstract](https://arxiv.org/abs/2611.14355))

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

- Current record page: https://arxiv.org/abs/2611.14355
- Versioned PDF: https://arxiv.org/pdf/2611.14355v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-31.xml` (SHA-256 `e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14355 (captured bytes SHA-256 `cca8a5219464a8bea3f91423ead8c4ee916c8253c177592bb44b21dd7f96f6f7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 272

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

