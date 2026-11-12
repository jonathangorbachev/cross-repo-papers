---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8ADC6442AEDED832
title: "Action-BED: Task-Driven Bayesian Experimental Design with Singly Intractable Objectives"
authors: ["Tom Rossa", "Angus Phillips", "Tom Rainforth"]
year: 2026
doi: "10.48550/arxiv.2606.23662"
doi_type: arxiv-repository-doi
arxiv: "2606.23662v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.23662"
latest_url: "https://arxiv.org/abs/2606.23662"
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
categories: ["stat.ML", "cs.LG"]
primary_category: "stat.ML"
digest_date: 2026-11-09
digest_section: "Energy-based datamodels and curriculum operators"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "27f339e87da7e60d07c18f7040da098a155b524c4852a619b89dfce9d9be3846"
datacite_json_sha256: "3ae1160b4461d23b23db40ac0a949b354d6730c7c47c48b2dfd9e0357b05d9eb"
arxiv_abs_html_sha256: "cdfbc1b21018a29f0c9dc6cbd4f8313a7add44b91e7e32db2c6b2ec522603fc9"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Action-BED: Task-Driven Bayesian Experimental Design with Singly Intractable Objectives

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

- `Digest: November 9`; ledger line 373; section: Energy-based datamodels and curriculum operators; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Action-BED: Task-Driven Bayesian Experimental Design with Singly Intractable Objectives** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): Recasting Bayesian experimental design in terms of an expected future loss on downstream actions, the paper shows that all such objectives can be rearranged into singly intractable forms and jointly optimized over the design policy and a downstream action policy with stochastic gradients. The resulting ACTION-BED formulation needs no explicit posterior or marginal likelihood estimate, requiring only sampling from the joint model and evaluating the downstream loss, and the authors report it learns design policies more effectively, efficiently and simply than existing methods while easing task customization. ([abstract](https://arxiv.org/abs/2606.23662))
- `Digest: November 9` relevance and boundary cell (verbatim): Supplies a task-driven design objective in which the value of an experiment is its expected effect on downstream action loss, the same objective-mismatch question 9D faces when it scores data by predicted learner benefit. Abstract-only: the framework selects designs under a known joint model rather than training examples under an unknown learner, so it does not establish that such a policy improves a real learner or that the surrogate loss matches closed-loop return. ([abstract](https://arxiv.org/abs/2606.23662))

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

- Current record page: https://arxiv.org/abs/2606.23662
- Versioned PDF: https://arxiv.org/pdf/2606.23662v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-06.xml` (SHA-256 `27f339e87da7e60d07c18f7040da098a155b524c4852a619b89dfce9d9be3846`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.23662 (captured bytes SHA-256 `3ae1160b4461d23b23db40ac0a949b354d6730c7c47c48b2dfd9e0357b05d9eb`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 373

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

