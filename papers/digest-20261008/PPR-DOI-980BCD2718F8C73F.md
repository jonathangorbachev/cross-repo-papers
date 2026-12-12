---
type: paper
provenance: external-literature
paper_id: PPR-DOI-980BCD2718F8C73F
title: "Equal Path Cost, Unequal Output Effects: Understanding Perturbation Propagation in Diffusion Models"
authors: ["Wei Guo", "Yaowen Zhang", "Xingtong Ge", "Jun Zhang"]
year: 2026
doi: "10.48550/arxiv.2610.11380"
doi_type: arxiv-repository-doi
arxiv: "2610.11380v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11380"
latest_url: "https://arxiv.org/abs/2610.11380"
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
digest_date: October 7–8
digest_section: "Pseudospectra, nonnormality, and hidden amplification"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7"
datacite_json_sha256: "33ef07b449fc6f6ff285fcc0da220efedc4a4abd5a900ecf84cb1b0cdc9585d3"
arxiv_abs_html_sha256: "166a4122ed7667282e89a7791fc5eb76132e116fa2bf49e1d76a120cb8d973cb"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Equal Path Cost, Unequal Output Effects: Understanding Perturbation Propagation in Diffusion Models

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

- `Digest: October 7–8`; ledger line 505; section: Pseudospectra, nonnormality, and hidden amplification; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Equal Path Cost, Unequal Output Effects: Understanding Perturbation Propagation in Diffusion Models** · P3
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Abstract-only: the authors develop a framework for perturbation propagation in diffusion sampling, quantifying perturbation strength by the Kullback-Leibler divergence between perturbed and reference trajectory distributions (termed path cost), which is shown to bound but not determine changes in the output distribution. They derive a response identity linking local-perturbation accumulation to a selected feature mean, explaining why changes in the output distribution can remain undetected by its first-order response, and in controlled equal-path-cost interventions report distinct output-sensitivity patterns across sampling stages and spatial frequencies, applied to diagnosing cache-based acceleration errors. ([abstract](https://arxiv.org/abs/2610.11380))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Peripheral to 9D; its sensitivity/amplification framing (a path-cost proxy that bounds but does not determine outputs) is adjacent to nonnormality themes but is developed for diffusion sampling, not neural dynamics. Abstract-only: no quantitative gains or benchmark comparisons are stated, so no operational or 9D mechanism is established. ([abstract](https://arxiv.org/abs/2610.11380))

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

- Current record page: https://arxiv.org/abs/2610.11380
- Versioned PDF: https://arxiv.org/pdf/2610.11380v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-19.xml` (SHA-256 `6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11380 (captured bytes SHA-256 `33ef07b449fc6f6ff285fcc0da220efedc4a4abd5a900ecf84cb1b0cdc9585d3`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 505

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

