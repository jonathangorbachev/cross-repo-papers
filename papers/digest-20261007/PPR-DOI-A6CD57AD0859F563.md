---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A6CD57AD0859F563
title: "Adaptive Latent Capacity for World Models"
authors: ["Idan Achituve", "Lior Dikstein", "Idit Diamant", "Arnon Netzer", "Hai Victor Habi"]
year: 2026
doi: "10.48550/arxiv.2609.32921"
doi_type: arxiv-repository-doi
arxiv: "2609.32921v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.32921"
latest_url: "https://arxiv.org/abs/2609.32921"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: October 7
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "5ab77234e4e6c886faa6e4fb1fd2d7f9de2434cc22b9d48e9eabe73cb666acd4"
datacite_json_sha256: "e1fe5a7ad573accf8d3f37456ad662ab9cfa20978e0e9b3105da6871427558ba"
arxiv_abs_html_sha256: "d03d45725aadfe69ddd3a5817a1000ec884d48013aaf7e9a72f45326ab386a7e"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Adaptive Latent Capacity for World Models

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

- `Digest: October 7`; ledger line 343; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Adaptive Latent Capacity for World Models** · P1 †
- `Digest: October 7` status/evidence cell (verbatim): Revision; v2; abstract
- `Digest: October 7` finding cell (verbatim): Introduces ALeWM, a JEPA-based world model that learns a sequence-conditioned distribution over latent prefix lengths and trains the predictor to estimate the full next embedding from a sampled input prefix, with MixSIGReg regularizing masked embeddings against a prior-weighted mixture with Gaussian active prefixes. It reports that ALeWM achieves higher mean success rates than tuned fixed-width LeWM with lower planning capacity on average, in a controlled dynamical system and in goal-conditioned visual control. ([abstract](https://arxiv.org/abs/2609.32921))
- `Digest: October 7` relevance and boundary cell (verbatim): Directly on the JEPA and latent-world-model line that the 9D HFN program builds on: organizing latent coordinates by predictive importance is a concrete alternative to standard anti-collapse objectives, with theory on where prediction-relevant information should sit. Abstract-only: no success-rate values, benchmark names, or matching details for the fixed-width baseline appear, so the reported advantage cannot be sized. ([abstract](https://arxiv.org/abs/2609.32921))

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

- Current record page: https://arxiv.org/abs/2609.32921
- Versioned PDF: https://arxiv.org/pdf/2609.32921v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-01.xml` (SHA-256 `5ab77234e4e6c886faa6e4fb1fd2d7f9de2434cc22b9d48e9eabe73cb666acd4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.32921 (captured bytes SHA-256 `e1fe5a7ad573accf8d3f37456ad662ab9cfa20978e0e9b3105da6871427558ba`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 343

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

