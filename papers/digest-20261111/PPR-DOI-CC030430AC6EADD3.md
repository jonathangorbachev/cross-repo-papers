---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CC030430AC6EADD3
title: "BARS: Budget-Aware Sequential Sampling with Refusal for Majority Identification under Unknown Distributions"
authors: ["Shenxi Liu", "Yiwei Li", "Mingyang Zhao", "Yuhang Tian", "Kan Li"]
year: 2026
doi: "10.48550/arxiv.2611.14171"
doi_type: arxiv-repository-doi
arxiv: "2611.14171v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14171"
latest_url: "https://arxiv.org/abs/2611.14171"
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
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4"
datacite_json_sha256: "067aa8613407ec356d31af68d5a9e0f66d6c1dd1046e6becfd0fc82ea15d3de9"
arxiv_abs_html_sha256: "9a47044073c4be73e611cce5c0e6df7b5943b16593f9f35c181f837c8f803c9d"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# BARS: Budget-Aware Sequential Sampling with Refusal for Majority Identification under Unknown Distributions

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

- `Digest: November 11`; ledger line 271; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **BARS: Budget-Aware Sequential Sampling with Refusal for Majority Identification under Unknown Distributions** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Formalises majority identification under an unknown distribution with a budget and a target error rate and proposes BARS, a sequential rule that certifies the top-two gap and returns an early stop, a budgeted majority vote, or a refusal when feasibility cannot be established. On GSM8K the practical mode draws 22.3% fewer samples than fixed-8 sampling over the same pool, refused questions included, at the cost of declining 18.8% of the questions, and on MATH it raises the accuracy of its output answers to 82.5% while refusing half of the difficult questions the model itself is unable to solve. ([abstract](https://arxiv.org/abs/2611.14171))
- `Digest: November 11` relevance and boundary cell (verbatim): The refusal is explicitly a statement about the rule and its budget rather than about the question, the distinction 9D's abstention work needs when a value estimate lacks enough evidence. Abstract-only: the certified mode is priced only on synthetic instances drawn from known distributions, and the GSM8K comparison is against one fixed sampling count, so cost parity with adaptive baselines is untested. ([abstract](https://arxiv.org/abs/2611.14171))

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

- Current record page: https://arxiv.org/abs/2611.14171
- Versioned PDF: https://arxiv.org/pdf/2611.14171v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-31.xml` (SHA-256 `e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14171 (captured bytes SHA-256 `067aa8613407ec356d31af68d5a9e0f66d6c1dd1046e6becfd0fc82ea15d3de9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 271

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

