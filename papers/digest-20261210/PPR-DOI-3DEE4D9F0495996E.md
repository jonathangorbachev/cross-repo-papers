---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3DEE4D9F0495996E
title: "Auditing Reward Hackability in Code RL Training Environments"
authors: ["Shreshth Rajan"]
year: 2026
doi: "10.48550/arxiv.2606.16062"
doi_type: arxiv-repository-doi
arxiv: "2606.16062v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2606.16062"
latest_url: "https://arxiv.org/abs/2606.16062"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-10
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v4
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d"
datacite_json_sha256: "06e150ba8611aa2ad02cd91049ab290e6cf4d63fee4a10e480fd9e9407008229"
arxiv_abs_html_sha256: "0e680b8fbdb5d4e4dcd52265589efc7ba7fc7aefe584144ee145026ec52c5109"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Auditing Reward Hackability in Code RL Training Environments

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

- `Digest: December 10`; ledger line 176; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Auditing Reward Hackability in Code RL Training Environments** · P1
- `Digest: December 10` status/evidence cell (verbatim): Revision; v4; abstract; Thu listing; prior digest
- `Digest: December 10` finding cell (verbatim): Audits code RL test suites against gold patches, finding 22.4% of 49 SWE-bench Verified tasks (57.8% against a stronger attacker) accept divergent patches, 19.4% of 873 agent trajectories differ on issue-described cases (6.9% judged wrong fixes; 5.4% in R2E-Gym), one-shot attacks hack 23 of 100 SWE-bench Pro V2 and 9 of 112 DeepSWE tasks, and an agentic red team passes 0 of 61 Terminal-Bench-Science tasks. Shows 61.9% of LLM-written repair tests fail on the gold patch and an LLM judge is wrong on 38% of execution-checkable verdicts, while gated repair yields verified tests for 290 of 324 wrong fixes in that agent's data and all 9 in 384 rewarded Open-SWE-Traces rollouts (2.3%). ([abstract](https://arxiv.org/abs/2606.16062))
- `Digest: December 10` relevance and boundary cell (verbatim): Critical for post-training code RL and reward integrity, quantifying test-suite exploitability across SWE-bench, DeepSWE, and R2E-Gym while showing execution-based checks outperform LLM judges. Abstract-only: lacks attacker turn/compute budgets, SWE-bench Verified coverage beyond the 49 audited tasks, and downstream RL policy performance after test-suite repair. ([abstract](https://arxiv.org/abs/2606.16062))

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

- Current record page: https://arxiv.org/abs/2606.16062
- Versioned PDF: https://arxiv.org/pdf/2606.16062v4
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-00.xml` (SHA-256 `cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.16062 (captured bytes SHA-256 `06e150ba8611aa2ad02cd91049ab290e6cf4d63fee4a10e480fd9e9407008229`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2606.16062.html` (SHA-256 `0e680b8fbdb5d4e4dcd52265589efc7ba7fc7aefe584144ee145026ec52c5109`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 176

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
