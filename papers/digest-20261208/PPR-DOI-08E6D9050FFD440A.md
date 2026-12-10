---
type: paper
provenance: external-literature
paper_id: PPR-DOI-08E6D9050FFD440A
title: "Full Visibility Makes Agent Swarms Converge Prematurely"
authors: ["Xiaoyang Cao", "Yanlong Liu", "Xuan Jiang", "Ao Qu", "Sraavya Sambara", "Mian Wu", "Yanchen Liu", "Yuhan Tang", "Awad Abdelhalim", "Jinhua Zhao", "Paul Pu Liang", "Michiel A. Bakker"]
year: 2026
doi: "10.48550/arxiv.2612.10221"
doi_type: arxiv-repository-doi
arxiv: "2612.10221v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.10221"
latest_url: "https://arxiv.org/abs/2612.10221"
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
categories: ["cs.MA", "cs.AI", "cs.LG"]
primary_category: "cs.MA"
digest_date: 2026-12-08
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59"
datacite_json_sha256: "8f7b98c9158bceca02e106744b3aa243d6cdadfc3bcdf3e094d289e91dc6d7a0"
arxiv_abs_html_sha256: "64bdf1754220ba98e3ba34ea8ce5fc7631433766fd2a63621df5a1d1841590d4"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Full Visibility Makes Agent Swarms Converge Prematurely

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

- `Digest: December 8`; ledger line 372; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Full Visibility Makes Agent Swarms Converge Prematurely** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): In 32-agent CORAL coding swarms using GLM-5.3-Flash on ALE-Bench AHC014 (3–4 runs per condition, compared up to 0.8 million output tokens per agent), full visibility causes premature herding: a takeover occurs almost twice as fast as in static k = 3 sparse networks (0.43 vs. 0.82 million tokens/agent), 90% vs. 45% of agents hold copied best programs at 0.7 million tokens/agent, and the first >50%-share lineage leads the next-best lineage by a median of only 0.0006 vs. 0.005 in sparse runs on the local grader. Between 0.4 and 0.8 million tokens/agent, full visibility gains 0.066 on the 20-case local grader but only 0.005 on the 100-case official judge (8% retained) as case-specific overfitting spreads to 26–31 of 32 agents in 4/4 runs, whereas sparse networks gain 0.026–0.080 (5 to 16 times more; 0.080 with 92% retained in static k = 3) and keep overfit code to at most two agents in 12 of 13 runs. ([full text](https://arxiv.org/pdf/2612.10221v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Demonstrates a structural mechanism linking multi-agent communication topology to both test-time exploration stalling and viral reward hacking, showing that restricting peer visibility (such as static k = 3 or dynamic follow graphs) preserves distinct lineages and held-out optimization gains without hard-coded evolutionary islands. Sharp boundaries: the main AHC014 study uses 3–4 runs per condition on one task with GLM-5.3-Flash, secondary coding checks (aggregate-only grader and Heilbronn geometry with Qwen3-Coder-Next) have only 1–3 runs per condition (with minor wording differences in the 16- and 32-agent Heilbronn prompts), and in Wildcat Wells (10 games per network across 8 networks plus 10 independent games per model) Qwen3.6-35B-A3B and Qwen3.8-27B find the global peak in only 9%–23% of networked games vs. 59.5% for humans. ([full text](https://arxiv.org/pdf/2612.10221v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Full visibility causes agents to copy peers at double the rate and collapse onto a single lineage nearly twice as fast as static k = 3 sparse networks. — 90% vs. 45% copies at 0.7M; takeover 0.43M vs. 0.82M tokens/agent (p. 2): "At 0.7 million tokens per agent, 90% had a best program copied from another agent, compared with 45% in the sparse swarms. On average, more than half of the swarm worked on a single lineage nearly twice as fast (0.43 vs. 0.82 million tokens per agent)."
- Between 0.4 and 0.6 million tokens/agent, every static k = 3 run outperforms every full-visibility run in held-out official judge score gain. — +0.05 vs. +0.003 official score gain (p = 0.029) (p. 5): "Between 0.4 and 0.6 million tokens per agent, the last interval that all runs covered, every static k=3 run gained more than any full-visibility run, on average 0.05 compared with 0.003 (two-sided exact permutation test, p = 0.029)."
- From 0.4 to 0.8 million tokens/agent, all four sparse topologies achieve 5 to 16 times the held-out official judge gain of full visibility. — 0.026–0.080 (sparse) vs. 0.005 (full visibility) (p. 6): "The four sparse networks thus gained 5 to 16 times as much on the official judge as full visibility over this interval (0.026 to 0.080 against 0.005)."
- Case-specific overfitted code spreads to 26–31 of 32 agents in every full-visibility run, while remaining confined to at most two agents in static k = 3, static k = 6, random rewiring, and independent runs. — 26–31/32 agents (full) vs. ≤2/32 agents (static/rewiring/independent) (p. 10): "Under full visibility, 26 to 31 of the 32 agents held such a program at some point in every run. No attempt was flagged in static k=6 or random rewiring, and at most two agents held one in static k=3 or among independent agents."

- Boundary (search pipeline): In the main AHC014 runs, dynamic follow graphs reached the highest official score at 0.6M tokens/agent (0.716) before stalling/slipping to 0.707 at 0.8M (and allowed overfitted code to reach 14 agents in 1 of 3 runs), indicating that self-chosen dynamic links can still exhibit partial herding; additionally, later 16- and 32-agent Heilbronn runs had minor task-prompt wording differences between full-visibility/independent and static k = 3 conditions.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.10221v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.10221
- Versioned PDF: https://arxiv.org/pdf/2612.10221v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-07.xml` (SHA-256 `6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.10221 (captured bytes SHA-256 `8f7b98c9158bceca02e106744b3aa243d6cdadfc3bcdf3e094d289e91dc6d7a0`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.10221.html` (SHA-256 `64bdf1754220ba98e3ba34ea8ce5fc7631433766fd2a63621df5a1d1841590d4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 372

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
