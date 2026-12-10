---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AE2AF67917541FF3
title: "Consistency Is Not Correctness: Measuring Surface-Form Sensitivity and Misgeneralization in Language Models"
authors: ["Krzysztof Krenc"]
year: 2026
doi: "10.48550/arxiv.2612.11105"
doi_type: arxiv-repository-doi
arxiv: "2612.11105v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11105"
latest_url: "https://arxiv.org/abs/2612.11105"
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
digest_date: 2026-12-08
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "660d83e7ffab341042f15a93eb70e200d01478bdc674722b4eac5f8f87fbbadf"
datacite_json_sha256: "6abb35cad3cfee24287343305627738e5179d948d6ec199b498b832bd2a31950"
arxiv_abs_html_sha256: "c4832074761d521b60a6f2f11233989575d70a20bfb97663af561b954fd1ce3f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Consistency Is Not Correctness: Measuring Surface-Form Sensitivity and Misgeneralization in Language Models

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

- `Digest: December 8`; ledger line 373; section: Broader very interesting machine learning; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Consistency Is Not Correctness: Measuring Surface-Form Sensitivity and Misgeneralization in Language Models** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Evaluating eight models across 10,843 equivalence groups spanning 39 factual and logical transformation categories with Semantic Sensitivity and Contradiction Rate diagnostics reveals a factual-logical divide and a consistent-misgeneralization mode termed depth anchoring. Before fine-tuning, GPT-4o performs at chance on unseen logical depth 4 (54%), and fine-tuning fixes trained depths while pushing sensitivity and contradiction rates near zero at unseen depths by repeating the last-trained depth's answer regardless of correctness. ([abstract](https://arxiv.org/abs/2612.11105))
- `Digest: December 8` relevance and boundary cell (verbatim): Directly relevant to post-training generalization and reliability evaluation, proving that low paraphrase variance and fine-tuning consistency can certify brittle rule misgeneralization rather than true reasoning. Abstract-only: omits the remaining seven model names, fine-tuning hyperparameters and data scales, post-fine-tuning accuracy figures, and whether RL or mixed-depth curricula mitigate depth anchoring. ([abstract](https://arxiv.org/abs/2612.11105))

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

- Current record page: https://arxiv.org/abs/2612.11105
- Versioned PDF: https://arxiv.org/pdf/2612.11105v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-08.xml` (SHA-256 `660d83e7ffab341042f15a93eb70e200d01478bdc674722b4eac5f8f87fbbadf`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11105 (captured bytes SHA-256 `6abb35cad3cfee24287343305627738e5179d948d6ec199b498b832bd2a31950`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.11105.html` (SHA-256 `c4832074761d521b60a6f2f11233989575d70a20bfb97663af561b954fd1ce3f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 373

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
