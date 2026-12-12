---
type: paper
provenance: external-literature
paper_id: PPR-DOI-02C85B4F490A6D0C
title: "Output Supervision Can Obfuscate the Chain of Thought"
authors: ["Jacob Drori", "Luke Marks", "Bryce Woodworth", "Alex Cloud", "Alexander Matt Turner"]
year: 2025
doi: "10.48550/arxiv.2511.11584"
doi_type: arxiv-repository-doi
arxiv: "2511.11584v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2511.11584"
latest_url: "https://arxiv.org/abs/2511.11584"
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
categories: ["cs.LG", "cs.AI", "cs.CR"]
primary_category: "cs.LG"
arxiv_comment: null
review_depth: sweep-agent-summary-not-audited
sweep_source: "blogs agent (Alignment Forum post quotes)"
sweep_stance: "NARROW (a'): ESTIMATOR CREDIT ASSIGNMENT"
arxiv_api_bytes_sha256: "298c3e47e8f732583c510b6d18d210a82cb4740ea16674d6e1d3baca65fac17a"
datacite_json_sha256: "ed531559691574cf1e37f0efab8052ddc4108ec308f7572141a047b38d458998"
metadata_verified_on: 2026-11-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-2026-11-10-reemergence-sweep
tags: [paper, external-literature, sweep-20261110-reemergence, metadata-only]
---

# Output Supervision Can Obfuscate the Chain of Thought

> **Verification boundary:** identity, ordered listed authors, year, current version and categories were
> derived from official arXiv export-API bytes and checked against DataCite (title and creator count agree).
> The triage below was drafted by agent readers in a 2026-11-10 literature sweep (first-party, 9D) and is
> **not** checked against the paper text. Numbers are the authors' as relayed by those agents. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (v1; published 2025-10-11, updated 2025-10-11).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Sweep-reported triage (NOT verified by this note)

Source: blogs agent (Alignment Forum post quotes). Stance tag: **NARROW (a'): ESTIMATOR CREDIT ASSIGNMENT**.

- Feedback spillover: 'penalizing some property of a reasoning model's output can suppress that property in its CoT.'
- Conditional spillover: 'safe-looking CoTs may increase the likelihood of safe-looking outputs.'
- Mitigation (reward targeting): 'removing the term which reinforces CoTs that lead to safe-looking outputs'; also generating CoT and output with distinct models.

## Bearing on first-party work

- Locates CoT obfuscation in one term of the policy-gradient estimator; the defensible RL-specific version of the surrogate thesis.
- Context: the user's re-emergence / surrogate-loss thesis and its synthesis, [AQ user note §4d](file:///Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/interp_direct/fixlist_20261031/AQ/USER_NOTE_20261111.md).

## Contribution

Not independently extracted. No author abstract is reproduced and no reported result is restated as verified.

## Exact source locations

- Current record page: https://arxiv.org/abs/2511.11584
- Versioned PDF: https://arxiv.org/pdf/2511.11584v1
- Official export API bytes: `.cache/sweep-reemergence-20261110/arxiv_2511.11584.xml` (SHA-256 `298c3e47e8f732583c510b6d18d210a82cb4740ea16674d6e1d3baca65fac17a`)
- DataCite record: https://api.datacite.org/dois/10.48550/arxiv.2511.11584 (captured bytes SHA-256 `ed531559691574cf1e37f0efab8052ddc4108ec308f7572141a047b38d458998`)

## Extraction audit

- [x] Identity derived from official API bytes and checked against DataCite
- [x] Current version and withdrawal status recorded
- [x] Metadata captures hashed
- [ ] Paper text read or quotes verified
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
