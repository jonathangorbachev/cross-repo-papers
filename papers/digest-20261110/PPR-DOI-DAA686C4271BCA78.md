---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DAA686C4271BCA78
title: "Task Vector Geometry Underlies Dual Modes of Task Inference in Transformers"
authors: ["Hao Yan", "Haolin Yang", "Yiqiao Zhong"]
year: 2026
doi: "10.48550/arxiv.2605.03780"
doi_type: arxiv-repository-doi
arxiv: "2605.03780v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.03780"
latest_url: "https://arxiv.org/abs/2605.03780"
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
categories: ["cs.LG", "cs.CL", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "267902b2127040df2b60c04a4519feafe7d846ddbd5a29f16b385e7dc7dcb5a4"
datacite_json_sha256: "48322a834f14dfec8a8f9ac1a97155268ff0382bfdcada440b186033da778560"
arxiv_abs_html_sha256: "afb09710ecc5535e2475575844d27224aff0808725b32045d80231f908015f50"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Task Vector Geometry Underlies Dual Modes of Task Inference in Transformers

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

- `Digest: November 10`; ledger line 358; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Task Vector Geometry Underlies Dual Modes of Task Inference in Transformers** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Training small transformers from scratch on synthetic latent-task sequence distributions, the paper shows that two inference modes coexist in one model: in-distribution behaviour is governed by Bayesian task retrieval implemented as convex combinations of learned task vectors, while out-of-distribution behaviour arises through extrapolative task learning whose representations occupy a subspace nearly orthogonal to the task-vector subspace. It argues that task-vector geometry, the training distribution and generalization behaviour are thereby linked. ([abstract](https://arxiv.org/abs/2605.03780))
- `Digest: November 10` relevance and boundary cell (verbatim): Gives the task-vector picture a testable geometry, which subspace carries retrieval and which carries extrapolation, and that separation is what a steerability or intervention claim about task directions needs. Abstract-only: the synthetic task family, model size and the measured degree of orthogonality are not reported, so it does not establish that the same split holds in pretrained models or in agent policies. ([abstract](https://arxiv.org/abs/2605.03780))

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

- Current record page: https://arxiv.org/abs/2605.03780
- Versioned PDF: https://arxiv.org/pdf/2605.03780v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-03.xml` (SHA-256 `267902b2127040df2b60c04a4519feafe7d846ddbd5a29f16b385e7dc7dcb5a4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.03780 (captured bytes SHA-256 `48322a834f14dfec8a8f9ac1a97155268ff0382bfdcada440b186033da778560`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 358

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

