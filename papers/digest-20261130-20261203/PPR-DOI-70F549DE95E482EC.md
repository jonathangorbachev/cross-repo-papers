---
type: paper
provenance: external-literature
paper_id: PPR-DOI-70F549DE95E482EC
title: "Learning When to Act or Refuse: Guarding Agentic Reasoning Models for Safe Multi-Step Tool Use"
authors: ["Aradhye Agarwal", "Gurdit Siyan", "Yash Pandya", "Joykirat Singh", "Akshay Nambi", "Ahmed Awadallah"]
year: 2026
doi: "10.48550/arxiv.2603.03205"
doi_type: arxiv-repository-doi
arxiv: "2603.03205v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2603.03205"
latest_url: "https://arxiv.org/abs/2603.03205"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "efb9113d975924bdb58a4cb4c0639393d868226779a36a62bd9bccf8a00ff709"
datacite_json_sha256: "78d90d727e157a191219b344920e60adf4c11bc7f26053198e0c0a0f0551ef4a"
arxiv_abs_html_sha256: "154ccfcc93f2bc99544bf3d5968c56f0c032e138caf9d75da45385cf88ee1d84"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Learning When to Act or Refuse: Guarding Agentic Reasoning Models for Safe Multi-Step Tool Use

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

- `Digest: November 30–December 3`; ledger line 397; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Learning When to Act or Refuse: Guarding Agentic Reasoning Models for Safe Multi-Step Tool Use** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Introduces MOSAIC, a post-training RL framework using pairwise LLM-judge trajectory comparisons to structure agentic inference as a plan-check-act/refuse loop with explicit safety reasoning and refusal actions. Across four open-weight models (Qwen2.5-7B, Qwen3-4B-Thinking, Phi-4, Qwen3-30B-A3B-Thinking) on out-of-distribution evals, MOSAIC halves Qwen2.5-7B's harmful-task score, raises injected-instruction refusal by up to 25 points, cuts privacy leakage by 16-19%, and nearly doubles Qwen3-4B-Thinking benign completion at ~4x fewer tokens per turn, while mainly recovering benign utility at some safety cost on conservative Phi-4. ([abstract](https://arxiv.org/abs/2603.03205))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Directly targets post-training agentic safety by supervising intermediate tool-use decisions via relative trajectory judgments without hand-coded safety labels. Abstract-only: omits specific benchmark names, judge identity and calibration, training compute/seeds, and exact safety/utility scores for Qwen3-30B-A3B-Thinking and Phi-4. ([abstract](https://arxiv.org/abs/2603.03205))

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

- Current record page: https://arxiv.org/abs/2603.03205
- Versioned PDF: https://arxiv.org/pdf/2603.03205v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-01.xml` (SHA-256 `efb9113d975924bdb58a4cb4c0639393d868226779a36a62bd9bccf8a00ff709`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2603.03205 (captured bytes SHA-256 `78d90d727e157a191219b344920e60adf4c11bc7f26053198e0c0a0f0551ef4a`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2603.03205.html` (SHA-256 `154ccfcc93f2bc99544bf3d5968c56f0c032e138caf9d75da45385cf88ee1d84`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 397

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
