---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8FA5BCF80551D5B5
title: "SynCo: Data Synthesis Co-Training for Self-Evolving LLMs via Multi-Agent Reinforcement Learning"
authors: ["Wei Yang", "Shawn Li", "Yuehan Qin", "Yawei Wang", "Mingxi Wang", "Shixuan Li", "Tiankai Yang", "Jiate Li", "Jesse Thomason", "Xuezhe Ma", "Yue Zhao"]
year: 2026
doi: "10.48550/arxiv.2610.11345"
doi_type: arxiv-repository-doi
arxiv: "2610.11345v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11345"
latest_url: "https://arxiv.org/abs/2610.11345"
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
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7"
datacite_json_sha256: "9aab9bcc783ee767b6e01d34300fc561ca44dbe60bbdf0d73ae6a5de091bee08"
arxiv_abs_html_sha256: "6d6053f49a0e9326dac7f7ea07f2f150a32e33916b80dd85af0fd5513078d925"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# SynCo: Data Synthesis Co-Training for Self-Evolving LLMs via Multi-Agent Reinforcement Learning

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

- `Digest: October 7–8`; ledger line 419; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **SynCo: Data Synthesis Co-Training for Self-Evolving LLMs via Multi-Agent Reinforcement Learning** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Abstract-only: SynCo is an agentic data-synthesis co-training framework that jointly optimizes a Synthesizer that constructs training tasks from the Reasoner's evolving capability state and a Reasoner that learns from the resulting experience, with each synthesized task inducing multiple rollouts whose outcomes provide complementary rewards (correctness for the Reasoner; task quality, answer reliability and outcome-grounded teachability for the Synthesizer). Across eight mathematical reasoning benchmarks the authors report SynCo substantially outperforms a broad range of existing synthetic-data methods and controlled baselines, deriving most of its gains from previously unsolved problems. ([abstract](https://arxiv.org/abs/2610.11345))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Relevant to curriculum-operator and next-datapoint selection (a synthesizer conditioned on the learner's current capability state) and to coevolving training distributions. Abstract-only: no scores, problem counts or compute matching are given, and whether task synthesis rather than extra rollouts drives the gain is not established. ([abstract](https://arxiv.org/abs/2610.11345))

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

- Current record page: https://arxiv.org/abs/2610.11345
- Versioned PDF: https://arxiv.org/pdf/2610.11345v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-19.xml` (SHA-256 `6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11345 (captured bytes SHA-256 `9aab9bcc783ee767b6e01d34300fc561ca44dbe60bbdf0d73ae6a5de091bee08`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 419

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

