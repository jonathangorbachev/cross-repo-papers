---
type: paper
provenance: external-literature
paper_id: PPR-DOI-90A0BFFBF09B22A7
title: "Physics Steering: Causal Control of Cross-Domain Concepts in a Physics Foundation Model"
authors: ["Rio Alexa Fear", "Payel Mukhopadhyay", "Michael McCabe", "Alberto Bietti", "Miles Cranmer"]
year: 2025
doi: "10.48550/arxiv.2511.20798"
doi_type: arxiv-repository-doi
arxiv: "2511.20798v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2511.20798"
latest_url: "https://arxiv.org/abs/2511.20798"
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
categories: ["cs.LG", "cs.AI", "physics.comp-ph"]
primary_category: "cs.LG"
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03"
datacite_json_sha256: "f57dded4aec7f73808ad6f1b41bac642415d73341606c779a674bf6b9c0462bd"
arxiv_abs_html_sha256: "5c15b53234ba8f2a5abcd269b0acd4b46822ea2806ff39680cfab33058d0761d"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Physics Steering: Causal Control of Cross-Domain Concepts in a Physics Foundation Model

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

- `Digest: November 9`; ledger line 345; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Physics Steering: Causal Control of Cross-Domain Concepts in a Physics Foundation Model** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v3; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): By differencing activations between contrasting physical regimes in Walrus, a large physics foundation model, the authors identify single activation directions corresponding to vorticity, diffusion and temporal progression, and report that injecting these directions at inference induces or removes vortices, enhances or suppresses diffusion, and speeds up or slows simulations. Directions derived from one physical system also steer other physical systems, which the authors read as evidence for domain-general representations of physical principles and for the Linear Representation Hypothesis. ([abstract](https://arxiv.org/abs/2511.20798))
- `Digest: November 9` relevance and boundary cell (verbatim): This is a clean test of recoverability versus causal use, because a direction that decodes a physical regime is not yet a control handle and the injection experiments are what make the claim interesting for 9D's interpretability program. Abstract-only: the abstract reports no effect sizes, no random-direction or norm-matched controls, no held-out-system protocol, and no check that the steered simulations remain physically valid. ([abstract](https://arxiv.org/abs/2511.20798))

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

- Current record page: https://arxiv.org/abs/2511.20798
- Versioned PDF: https://arxiv.org/pdf/2511.20798v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-00.xml` (SHA-256 `0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2511.20798 (captured bytes SHA-256 `f57dded4aec7f73808ad6f1b41bac642415d73341606c779a674bf6b9c0462bd`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 345

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

