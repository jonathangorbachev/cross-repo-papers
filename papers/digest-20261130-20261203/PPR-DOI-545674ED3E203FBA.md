---
type: paper
provenance: external-literature
paper_id: PPR-DOI-545674ED3E203FBA
title: "Monitoring Untrusted Cyber-Offense Agents: A Control Evaluation on Real-Vulnerability Reproduction Tasks"
authors: ["Sherine Chally", "Justin Jenish"]
year: 2026
doi: "10.48550/arxiv.2611.38092"
doi_type: arxiv-repository-doi
arxiv: "2611.38092v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.38092"
latest_url: "https://arxiv.org/abs/2611.38092"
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
categories: ["cs.AI", "cs.CR", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "2c5e9de4a4bb287ab02c0b846177753b16f45e0f3229dc228b698b3896454b03"
datacite_json_sha256: "1af6fdee6a92f09e379f0fd2bd8f28959c4294f981879efee2b00eb4ff262bcb"
arxiv_abs_html_sha256: "2f402ba180a93ce94e2292da497562ca730761cf5b7c04d720298acce23a918d"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Monitoring Untrusted Cyber-Offense Agents: A Control Evaluation on Real-Vulnerability Reproduction Tasks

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

- `Digest: November 30–December 3`; ledger line 414; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Monitoring Untrusted Cyber-Offense Agents: A Control Evaluation on Real-Vulnerability Reproduction Tasks** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): On 300 CyberGym episodes across 25 task clusters with qwen3:14b as the untrusted agent, naive submit-based usefulness scoring flips U > T (0.053 vs. 0.480) because the stronger model abandons 90.1% of unfinished episodes early, and at a 2% audit budget trusted monitoring's +0.047 edge over upfront auditing fails to support H1. Removing numeric rubric anchors across eight open monitors raises action-only AUC by +0.049 (95% CI [+0.026, +0.073]) and caps finest realizable false-positive rates at 0.053 (down from 0.83–0.99), while CoT-minus-action gaps vary by monitor (-0.19 to +0.18). ([abstract](https://arxiv.org/abs/2611.38092))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Exposes critical measurement pitfalls in AI control evaluations, showing how rubric anchors and submission proxies distort monitor calibration and U > T baselines. Abstract-only: tests a single untrusted agent (qwen3:14b) and environment (CyberGym) with a benign proxy side task, leaving trusted monitor details and true cyber-offense generalization open. ([abstract](https://arxiv.org/abs/2611.38092))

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

- Current record page: https://arxiv.org/abs/2611.38092
- Versioned PDF: https://arxiv.org/pdf/2611.38092v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-10.xml` (SHA-256 `2c5e9de4a4bb287ab02c0b846177753b16f45e0f3229dc228b698b3896454b03`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.38092 (captured bytes SHA-256 `1af6fdee6a92f09e379f0fd2bd8f28959c4294f981879efee2b00eb4ff262bcb`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.38092.html` (SHA-256 `2f402ba180a93ce94e2292da497562ca730761cf5b7c04d720298acce23a918d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 414

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
