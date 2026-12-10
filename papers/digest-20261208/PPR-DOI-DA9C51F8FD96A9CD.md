---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DA9C51F8FD96A9CD
title: "GRPO Beyond English: A Large-Scale Study of GRPO in Non-English and Multilingual Settings"
authors: ["Konstantin Dobler", "Federico Scozzafava", "Jonathan Janke", "Mohamed Ali", "Simon Lehnerer"]
year: 2026
doi: "10.48550/arxiv.2608.13698"
doi_type: arxiv-repository-doi
arxiv: "2608.13698v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.13698"
latest_url: "https://arxiv.org/abs/2608.13698"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-08
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "0dbdeab5eb881d7a8a03f19d12a88f1aa064b34799ac262426ba33373164fd1d"
datacite_json_sha256: "97ff2b9cfc9b4ed1fbb48013577967934a30a044d1623234633dada542540400"
arxiv_abs_html_sha256: "1657ccd4a4a5760b01a2cd5c8e42f680a9a4fd0d795c62b7ca52f38e62534a96"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# GRPO Beyond English: A Large-Scale Study of GRPO in Non-English and Multilingual Settings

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

- `Digest: December 8`; ledger line 227; section: Post-training; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **GRPO Beyond English: A Large-Scale Study of GRPO in Non-English and Multilingual Settings** · P3
- `Digest: December 8` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Conducts a large-scale empirical study of multilingual and non-English Reinforcement Learning with Verifiable Rewards (RLVR) with GRPO across diverse base models, training languages, and reasoning language rewards. Finds that native-language reasoning training often leaves only a small gap to English reasoning and yields strong crosslingual transfer, though model- and language-dependent dynamics can induce severe regressions on out-of-domain capabilities in other languages. ([abstract](https://arxiv.org/abs/2608.13698))
- `Digest: December 8` relevance and boundary cell (verbatim): Relevant to post-training RLVR generalization across languages and diagnosing crosslingual interference regressions. Abstract-only: omits all model identities, language and benchmark lists, training budgets, and quantitative effect sizes for transfer gains or regressions. ([abstract](https://arxiv.org/abs/2608.13698))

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

- Current record page: https://arxiv.org/abs/2608.13698
- Versioned PDF: https://arxiv.org/pdf/2608.13698v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-01.xml` (SHA-256 `0dbdeab5eb881d7a8a03f19d12a88f1aa064b34799ac262426ba33373164fd1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.13698 (captured bytes SHA-256 `97ff2b9cfc9b4ed1fbb48013577967934a30a044d1623234633dada542540400`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2608.13698.html` (SHA-256 `1657ccd4a4a5760b01a2cd5c8e42f680a9a4fd0d795c62b7ca52f38e62534a96`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 227

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
