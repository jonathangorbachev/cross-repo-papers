---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F8A2AB4E0199E9AE
title: "BLOCK-EM: Preventing Emergent Misalignment via Latent Blocking"
authors: ["Muhammed Ustaomeroglu", "Guannan Qu"]
year: 2026
doi: "10.48550/arxiv.2602.00767"
doi_type: arxiv-repository-doi
arxiv: "2602.00767v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2602.00767"
latest_url: "https://arxiv.org/abs/2602.00767"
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
arxiv_comment: "Accepted to ICML 2026"
review_depth: sweep-agent-summary-not-audited
sweep_source: "web-papers agent"
sweep_stance: "RE (direct capture-block-regrow)"
arxiv_api_bytes_sha256: "a9db36c568261d4788cac9d42684d1baef612ea2df9a9d361dd89e2a6ce099d1"
datacite_json_sha256: "ee4e453c4b59ab5e5c0a2a38a331f100691a918e5941c1a8c47fcdb1f8729da4"
metadata_verified_on: 2026-11-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-2026-11-10-reemergence-sweep
tags: [paper, external-literature, sweep-20261110-reemergence, metadata-only]
---

# BLOCK-EM: Preventing Emergent Misalignment via Latent Blocking

> **Verification boundary:** identity, ordered listed authors, year, current version and categories were
> derived from official arXiv export-API bytes and checked against DataCite (title and creator count agree).
> The triage below was drafted by agent readers in a 2026-11-10 literature sweep (first-party, 9D) and is
> **not** checked against the paper text. Numbers are the authors' as relayed by those agents. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (v2; published 2026-01-31, updated 2026-05-12). Comment: Accepted to ICML 2026
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Sweep-reported triage (NOT verified by this note)

Source: web-papers agent. Stance tag: **RE (direct capture-block-regrow)**.

- Blocking a few latents during fine-tuning cuts emergent misalignment by up to 95%.
- Under longer fine-tuning the misalignment re-emerges, even with the downstream layers frozen.

## Bearing on first-party work

- The closest published instance of the capture -> block -> regrow loop in the user's thesis.
- Context: the user's re-emergence / surrogate-loss thesis and its synthesis, [AQ user note §4d](file:///Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/interp_direct/fixlist_20261031/AQ/USER_NOTE_20261111.md).

## Contribution

Not independently extracted. No author abstract is reproduced and no reported result is restated as verified.

## Exact source locations

- Current record page: https://arxiv.org/abs/2602.00767
- Versioned PDF: https://arxiv.org/pdf/2602.00767v2
- Official export API bytes: `.cache/sweep-reemergence-20261110/arxiv_batch.xml` (SHA-256 `a9db36c568261d4788cac9d42684d1baef612ea2df9a9d361dd89e2a6ce099d1`)
- DataCite record: https://api.datacite.org/dois/10.48550/arxiv.2602.00767 (captured bytes SHA-256 `ee4e453c4b59ab5e5c0a2a38a331f100691a918e5941c1a8c47fcdb1f8729da4`)

## Extraction audit

- [x] Identity derived from official API bytes and checked against DataCite
- [x] Current version and withdrawal status recorded
- [x] Metadata captures hashed
- [ ] Paper text read or quotes verified
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
