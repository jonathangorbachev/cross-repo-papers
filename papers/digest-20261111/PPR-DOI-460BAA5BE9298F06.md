---
type: paper
provenance: external-literature
paper_id: PPR-DOI-460BAA5BE9298F06
title: "Distill to Think, Foresee to Act: Cognitive-Physical Reinforcement Learning for Autonomous Driving"
authors: ["Yang Wu", "Qiang Meng", "Zhaojiang Liu", "Youquan Liu", "Jian Yang", "Jin Xie"]
year: 2026
doi: "10.48550/arxiv.2605.21139"
doi_type: arxiv-repository-doi
arxiv: "2605.21139v5"
arxiv_version: v5
url: "https://doi.org/10.48550/arxiv.2605.21139"
latest_url: "https://arxiv.org/abs/2605.21139"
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
categories: ["cs.CV", "cs.LG"]
primary_category: "cs.CV"
digest_date: 2026-11-11
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v5
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3"
datacite_json_sha256: "2e5214d5dbd14b157ad3bd7aec3ce638042d2f423c092e25620117db8ec41652"
arxiv_abs_html_sha256: "f785f51d7196b0f0ae10b913f77d9664be90bbbb8206e32e4c7822fb8dc17a22"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Distill to Think, Foresee to Act: Cognitive-Physical Reinforcement Learning for Autonomous Driving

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

- `Digest: November 11`; ledger line 222; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Distill to Think, Foresee to Act: Cognitive-Physical Reinforcement Learning for Autonomous Driving** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v5; abstract; Wed listing; prior search
- `Digest: November 11` finding cell (verbatim): The paper describes CoPhy, which distills vision-language-model knowledge into a BEV encoder and then discards the VLM, builds an auto-regressive BEV world model that predicts future semantic maps conditioned on candidate actions, and optimizes the driving policy with GRPO under a physical reward from BEV rollouts and a cognitive reward from a language-aligned scorer. It reports state-of-the-art results on NAVSIM v1 and v2 and safer driving with user-defined language instructions. ([abstract](https://arxiv.org/abs/2605.21139))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a post-training recipe 9D's training-methods interest should compare against: distillation into a compact encoder, an action-conditioned world model as the reward source, and GRPO on a dual reward, with the teacher removed at deployment. Abstract-only: no numbers accompany the benchmark claim, the reward weights and compute budget are unstated, and v1 and v2 are reported together, so the abstract cannot establish the size of the gain or that the physical reward produces it. ([abstract](https://arxiv.org/abs/2605.21139))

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

- Current record page: https://arxiv.org/abs/2605.21139
- Versioned PDF: https://arxiv.org/pdf/2605.21139v5
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-04.xml` (SHA-256 `262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.21139 (captured bytes SHA-256 `2e5214d5dbd14b157ad3bd7aec3ce638042d2f423c092e25620117db8ec41652`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 222

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

