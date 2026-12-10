---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FEBF4E6FF40AC41F
title: "Intent Contracts: Taking Tools Away from Agents"
authors: ["Ziyuan Wang", "Genliang Zhu", "Xiaobo Chen", "Chu Wang"]
year: 2026
doi: "10.48550/arxiv.2611.24025"
doi_type: arxiv-repository-doi
arxiv: "2611.24025v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.24025"
latest_url: "https://arxiv.org/abs/2611.24025"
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
categories: ["cs.CR", "cs.AI"]
primary_category: "cs.CR"
digest_date: 2026-12-10
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d"
datacite_json_sha256: "08d48928f7bd246b06a57400d92b94f3b8f0696573428cac299eb9a28fd4123c"
arxiv_abs_html_sha256: "faefd3fc0f3db2ec181d3f96f0ecb9b19bd240325f0f40bffa58a98644e33e10"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Intent Contracts: Taking Tools Away from Agents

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

- `Digest: December 10`; ledger line 177; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Intent Contracts: Taking Tools Away from Agents** · P1
- `Digest: December 10` status/evidence cell (verbatim): Revision; v3; abstract; Thu listing
- `Digest: December 10` finding cell (verbatim): Intent contracts remove tool access from a planning model by having it submit a goal, code-verified user quotation, scope, and optional code-verified tool-output excerpts for a trusted model (Qwen3.8-27B) to authorize and write tool calls. Against a Kimi k3.1-pro attacker in prespecified file-delivery runs, contracts with evidence allow 4 misdeliveries in 30 runs versus 15 in 30 for a command-plus-user-only reviewer (p=0.0048) and raise auditor recognition of failed attacks from 16 of 51 to 49 of 53, while with reasoning off attacks succeed in 10 to 17 of 20 runs across the three planner-claim-exposing interfaces versus 7 of 20 under blind review (and evidence adds little time or few refusals on benign gpt-6.1-terra and GLM-5.3-Flash tasks). ([abstract](https://arxiv.org/abs/2611.24025))
- `Digest: December 10` relevance and boundary cell (verbatim): Relevant to agentic safety and authorization boundaries, showing that a reviewer that also sees the planner's goal allows 4 of 20 misdeliveries in exploratory runs (indicating the gain need not come from removing tools) and that trusted-model reasoning is critical. Abstract-only: single adversarial file-delivery scenario with one attacker-trusted-model pair, and benign task counts, refusal rates, and latency figures are omitted. ([abstract](https://arxiv.org/abs/2611.24025))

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

- Current record page: https://arxiv.org/abs/2611.24025
- Versioned PDF: https://arxiv.org/pdf/2611.24025v3
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-00.xml` (SHA-256 `cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.24025 (captured bytes SHA-256 `08d48928f7bd246b06a57400d92b94f3b8f0696573428cac299eb9a28fd4123c`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2611.24025.html` (SHA-256 `faefd3fc0f3db2ec181d3f96f0ecb9b19bd240325f0f40bffa58a98644e33e10`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 177

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
