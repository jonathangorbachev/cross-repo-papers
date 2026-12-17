---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CD88ABBE14190D69
title: "Rethinking Reasoning Effort Training in Large Language Models: On-Policy Distillation or Reinforcement Learning?"
authors: ["Tianliang Lv", "Hao Li", "Xinran He", "Xinchao Xu", "Zhengkun Zhang", "Ju Huo"]
year: 2026
doi: "10.48550/arxiv.2611.32131"
doi_type: arxiv-repository-doi
arxiv: "2611.32131v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.32131"
latest_url: "https://arxiv.org/abs/2611.32131"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-17
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "cf6222c2c5f0fbc7c0942535987fafa01824b49015d6fbabcf8caafa241f40ea"
datacite_json_sha256: "a8a7105059b2bef5645773b6dd2e93ec5cfcf6a1405a184a0a45bb738d88e35b"
arxiv_abs_html_sha256: "622e58fa64ed136d94d1bd798ed767381af875ea5ef9fdbd4a6b1c07c1051954"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Rethinking Reasoning Effort Training in Large Language Models: On-Policy Distillation or Reinforcement Learning?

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

- `Digest: December 17`; ledger line 130; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Rethinking Reasoning Effort Training in Large Language Models: On-Policy Distillation or Reinforcement Learning?** · P1
- `Digest: December 17` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: December 17` finding cell (verbatim): Comparing RL and on-policy distillation (OPD) for reasoning-effort control, the authors find length-penalized RL cuts AIME25 thinking by 70% without accuracy loss for a single policy but collapses joint tiers, whereas multi-teacher OPD across 33 benchmarks trims low and medium thinking tokens by 58% and 43% below high while lifting high by 3.1 points over the reference policy. Adding a single token-level KL anchor on the high tier plus natural-language effort instructions recovers tier separation within one RL stage, though dense-target tier separation fails to transfer to unseen agentic turn-count tasks where sequence-level reward compression still transfers. ([abstract](https://arxiv.org/abs/2611.32131))
- `Digest: December 17` relevance and boundary cell (verbatim): Clarifies post-training credit assignment for controllable reasoning budgets and exposes an out-of-distribution failure mode of token-level distillation on multi-turn agentic tasks. Abstract-only: omits model identities and sizes, baseline reference scores on the 33 benchmarks, agentic task metrics, and KL-anchor sensitivity. ([abstract](https://arxiv.org/abs/2611.32131))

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

- Current record page: https://arxiv.org/abs/2611.32131
- Versioned PDF: https://arxiv.org/pdf/2611.32131v2
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-00.xml` (SHA-256 `cf6222c2c5f0fbc7c0942535987fafa01824b49015d6fbabcf8caafa241f40ea`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.32131 (captured bytes SHA-256 `a8a7105059b2bef5645773b6dd2e93ec5cfcf6a1405a184a0a45bb738d88e35b`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2611.32131.html` (SHA-256 `622e58fa64ed136d94d1bd798ed767381af875ea5ef9fdbd4a6b1c07c1051954`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 130

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
