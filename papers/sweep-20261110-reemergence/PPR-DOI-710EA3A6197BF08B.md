---
type: paper
provenance: external-literature
paper_id: PPR-DOI-710EA3A6197BF08B
title: "Questioning Representational Optimism in Deep Learning: The Fractured Entangled Representation Hypothesis"
authors: ["Akarsh Kumar", "Jeff Clune", "Joel Lehman", "Kenneth O. Stanley"]
year: 2025
doi: "10.48550/arxiv.2505.11581"
doi_type: arxiv-repository-doi
arxiv: "2505.11581v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2505.11581"
latest_url: "https://arxiv.org/abs/2505.11581"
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
categories: ["cs.CV", "cs.LG", "cs.NE"]
primary_category: "cs.CV"
arxiv_comment: "43 pages, 25 figures"
review_depth: abstract-only-not-audited
sweep_source: "lit-search 20261105 records (abstract); premise of 2611.11862, imported with it 2026-11-11"
sweep_stance: "CAUSE IN GRADIENT DESCENT ON ANY LOSS (position paper)"
arxiv_api_bytes_sha256: "8148b30ce09a6bea3d728ae80cc347ae10fd9dd1a4cab7192074314574e9eae4"
datacite_json_sha256: "09df95663e3b475411320b47d4a1a89fbb4a1d188bce544113f3ed679ddf9c03"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-2026-11-11-reemergence-sweep-addendum
tags: [paper, external-literature, sweep-20261110-reemergence, metadata-only]
---

# Questioning Representational Optimism in Deep Learning: The Fractured Entangled Representation Hypothesis

> **Verification boundary:** identity, ordered listed authors, year, current version and categories were
> derived from official arXiv export-API bytes and checked against DataCite (title and creator count agree).
> The triage below was written on 2026-11-11 (first-party, 9D) from the arXiv abstract in those API bytes only;
> the paper text was **not** read. Numbers are the authors' as stated in the abstract. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (v2; published 2025-05-16, updated 2026-10-23). Comment: 43 pages, 25 figures
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Abstract-level triage (NOT verified against the paper text)

Source: lit-search 20261105 records (abstract); premise of 2611.11862, imported with it 2026-11-11. Stance tag: **CAUSE IN GRADIENT DESCENT ON ANY LOSS (position paper)**.

- Position paper: SGD-trained networks and networks evolved by an open-ended search produce the same single output image, and each hidden neuron's function can be drawn as an image.
- Same output, different internals: the SGD networks show fractured entangled representation (FER); the evolved networks largely lack it and approach a unified factored representation (UFR).
- Authors' conjecture, not shown: in large models FER may degrade generalisation, creativity and continual learning.
- Scope (abstract): single-image generation; no LLM experiments are stated.

## Bearing on first-party work

- Same function with different internal construction is what AB1 found across seeds (function reproducible, decomposition not).
- Candidate mechanism for regrowth after ablation: a fractured implementation holds several partial copies, so removing one leaves others to rebuild the behaviour. Not evidence about RL or misalignment.
- Premise of 2611.11862 (UFO, source #8 in AQ note §5).
- Context: the user's re-emergence / surrogate-loss thesis and its synthesis, [AQ user note §4d](file:///Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/interp_direct/fixlist_20261031/AQ/USER_NOTE_20261111.md).

## Contribution

Not independently extracted. No author abstract is reproduced and no reported result is restated as verified.

## Exact source locations

- Current record page: https://arxiv.org/abs/2505.11581
- Versioned PDF: https://arxiv.org/pdf/2505.11581v2
- Official export API bytes: `.cache/sweep-reemergence-20261110/arxiv_ufo_fer.xml` (SHA-256 `8148b30ce09a6bea3d728ae80cc347ae10fd9dd1a4cab7192074314574e9eae4`)
- DataCite record: https://api.datacite.org/dois/10.48550/arxiv.2505.11581 (captured bytes SHA-256 `09df95663e3b475411320b47d4a1a89fbb4a1d188bce544113f3ed679ddf9c03`)

## Extraction audit

- [x] Identity derived from official API bytes and checked against DataCite
- [x] Current version and withdrawal status recorded
- [x] Metadata captures hashed
- [ ] Paper text read or quotes verified
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
