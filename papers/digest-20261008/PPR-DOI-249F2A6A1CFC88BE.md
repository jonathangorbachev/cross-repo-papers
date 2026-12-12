---
type: paper
provenance: external-literature
paper_id: PPR-DOI-249F2A6A1CFC88BE
title: "Why Forget-Only Unlearning Needs Memorization"
authors: ["Luka Radić", "Vikrant Singhal", "Amartya Sanyal"]
year: 2026
doi: "10.48550/arxiv.2610.10519"
doi_type: arxiv-repository-doi
arxiv: "2610.10519v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10519"
latest_url: "https://arxiv.org/abs/2610.10519"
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
categories: ["cs.LG", "cs.IT", "stat.ML"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c"
datacite_json_sha256: "1521bd787e27d3fb8f71283d5fdcbe5aec56779cb5aae12e6d884ba3a9959227"
arxiv_abs_html_sha256: "ea611c69045a59bd4b4258ab7a32b4943d98d9660ea6b64150b38c9b2079d6d9"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Why Forget-Only Unlearning Needs Memorization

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

- `Digest: October 7–8`; ledger line 412; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Why Forget-Only Unlearning Needs Memorization** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): The authors study forget-only unlearning, where the deletion algorithm receives only the trained model and the examples to forget with no retained data or extra training information, and derive lower bounds on how accurately unlearning can match retraining, instantiated for several standard learning algorithms. They further derive lower bounds on what an algorithm must memorize to handle arbitrary deletion requests, showing that for simple threshold learners the required information can be as large as the entire dataset even though ordinary training keeps only one boundary point. ([abstract](https://arxiv.org/abs/2610.10519))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: this is adjacent theory about how much information about a training example a model retains, informing the 9D data-attribution and leave-one-out-retraining comparison program. Abstract-only: it is a lower-bound theory with no experiments, so it cannot establish how a datapoint's value behaves for any practical LLM or robot learner. ([abstract](https://arxiv.org/abs/2610.10519))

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

- Current record page: https://arxiv.org/abs/2610.10519
- Versioned PDF: https://arxiv.org/pdf/2610.10519v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-16.xml` (SHA-256 `ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10519 (captured bytes SHA-256 `1521bd787e27d3fb8f71283d5fdcbe5aec56779cb5aae12e6d884ba3a9959227`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 412

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

