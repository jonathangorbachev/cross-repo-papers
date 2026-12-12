---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5E814F8A30CCAA3B
title: "Deep Ignorance: Filtering Pretraining Data Builds Tamper-Resistant Safeguards into Open-Weight LLMs"
authors: ["Kyle O'Brien", "Stephen Casper", "Quentin Anthony", "Tomek Korbak", "Robert Kirk", "Xander Davies", "Ishan Mishra", "Geoffrey Irving", "Yarin Gal", "Stella Biderman"]
year: 2025
doi: "10.48550/arxiv.2508.06601"
doi_type: arxiv-repository-doi
arxiv: "2508.06601v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2508.06601"
latest_url: "https://arxiv.org/abs/2508.06601"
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
arxiv_comment: "https://deepignorance.ai/"
review_depth: sweep-agent-summary-not-audited
sweep_source: "web-papers agent"
sweep_stance: "PREVENT FORMATION (counter to post-hoc fixes)"
arxiv_api_bytes_sha256: "a9db36c568261d4788cac9d42684d1baef612ea2df9a9d361dd89e2a6ce099d1"
datacite_json_sha256: "18e9810895790803461f076c51c6e8c1bac0943a5ca35b1e977dadb1b93385aa"
metadata_verified_on: 2026-11-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-2026-11-10-reemergence-sweep
tags: [paper, external-literature, sweep-20261110-reemergence, metadata-only]
---

# Deep Ignorance: Filtering Pretraining Data Builds Tamper-Resistant Safeguards into Open-Weight LLMs

> **Verification boundary:** identity, ordered listed authors, year, current version and categories were
> derived from official arXiv export-API bytes and checked against DataCite (title and creator count agree).
> The triage below was drafted by agent readers in a 2026-11-10 literature sweep (first-party, 9D) and is
> **not** checked against the paper text. Numbers are the authors' as relayed by those agents. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (v2; published 2025-08-08, updated 2026-02-17). Comment: https://deepignorance.ai/
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Sweep-reported triage (NOT verified by this note)

Source: web-papers agent. Stance tag: **PREVENT FORMATION (counter to post-hoc fixes)**.

- Models whose pretraining data was filtered resist 10k steps / 300M tokens of adversarial fine-tuning; post-hoc safeguards do not.

## Bearing on first-party work

- If the capability never forms, it does not re-emerge.
- Context: the user's re-emergence / surrogate-loss thesis and its synthesis, [AQ user note §4d](file:///Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/interp_direct/fixlist_20261031/AQ/USER_NOTE_20261111.md).

## Contribution

Not independently extracted. No author abstract is reproduced and no reported result is restated as verified.

## Exact source locations

- Current record page: https://arxiv.org/abs/2508.06601
- Versioned PDF: https://arxiv.org/pdf/2508.06601v2
- Official export API bytes: `.cache/sweep-reemergence-20261110/arxiv_batch.xml` (SHA-256 `a9db36c568261d4788cac9d42684d1baef612ea2df9a9d361dd89e2a6ce099d1`)
- DataCite record: https://api.datacite.org/dois/10.48550/arxiv.2508.06601 (captured bytes SHA-256 `18e9810895790803461f076c51c6e8c1bac0943a5ca35b1e977dadb1b93385aa`)

## Extraction audit

- [x] Identity derived from official API bytes and checked against DataCite
- [x] Current version and withdrawal status recorded
- [x] Metadata captures hashed
- [ ] Paper text read or quotes verified
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
