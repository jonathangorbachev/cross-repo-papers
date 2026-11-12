---
type: paper
provenance: external-literature
paper_id: PPR-DOI-704AC4B67B5D2AF0
title: "World In-Context Learning for Agentic Robot Manipulation"
authors: ["Heng Fang", "Zehui Guo", "Yuehan Zhang", "Mingyang Du", "Dingkang Liang", "Xiang Bai"]
year: 2026
doi: "10.48550/arxiv.2611.12885"
doi_type: arxiv-repository-doi
arxiv: "2611.12885v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12885"
latest_url: "https://arxiv.org/abs/2611.12885"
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
categories: ["cs.CV", "cs.RO"]
primary_category: "cs.CV"
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771"
datacite_json_sha256: "b3c1bda110751d6013eec13d2df772a2a55e736c0da6a149dd5178dcd88bbeba"
arxiv_abs_html_sha256: "905596dc9ecece136750e9ea0b24fbe6eb5866c5087712ae2b7dd0c0bbecb29f"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# World In-Context Learning for Agentic Robot Manipulation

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

- `Digest: November 10`; ledger line 245; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **World In-Context Learning for Agentic Robot Manipulation** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): With one demonstration per task and no gradient updates, RoboScript (GPT-6.1-Sol) reaches 83.4% mean success over 50 RoboTwin 2.0 tasks (83.6 clean, 83.2 randomized) against 61.7% for the strongest trained policy trained on 50 demonstrations per task (81.5 clean, 41.8 randomized). The three foundation models retain 95.2% to 100.8% of their clean success under randomization, and success needs both inputs of the method: writing the memory from the demonstration alone gives 69.0% versus 78.5% with rehearsal in the world (p = 0.003), while removing the demonstration drops the mean from 86.0% to 56.5%. ([full text](https://arxiv.org/pdf/2611.12885v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This is the strongest current comparator for what one demonstration is worth under a different learning protocol: a frozen model with simulator rehearsal matches or beats policies trained on 50 demonstrations, so data value depends on the learner's context and world access, not only on the demonstration. It is a single benchmark with API-hosted models and leaderboard baselines, and its cross-embodiment evidence is one dual-arm robot running a remapped memory, so it does not show that the recipe transfers broadly across embodiments or that its semantic memory captures the causal structure 9D's consequence memory needs. ([full text](https://arxiv.org/pdf/2611.12885v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- With one demonstration per task and no gradient update, RoboScript (GPT-6.1-Sol) reaches a mean of 83.4% (83.6 clean, 83.2 randomized), with a 95% Wilson interval of 81.0 to 85.6. — 83.4% mean; 83.6% clean, 83.2% randomized; 95% Wilson 81.0–85.6 (p. 9): "RoboScript (GPT-6.1-Sol) reaches a mean of 83.4% (83.6 clean, 83.2 randomized), with a 95% Wilson
interval of 81.0 to 85.6."
- The strongest trained policy, 4D-WAM trained on 50 demonstrations per task, reaches 61.7% (81.5 clean, 41.8 randomized). — 61.7% mean with 50 demonstrations; 81.5% clean, 41.8% randomized (p. 9): "The strongest trained policy, 4D-WAM trained on 50 demonstrations per task, reaches
61.7% (81.5 clean, 41.8 randomized)."
- The three foundation models retain 95.2% to 100.8% of their clean success under randomization, whereas trained policies retain at most 65.1%. — retention 95.2%–100.8% vs at most 65.1% for trained policies (p. 9): "The three foundation models retain 95.2% to
100.8% of their clean success under randomization, whereas trained policies retain at most 65.1%."
- Writing the memory from the demonstration alone, without imitation or rehearsal in the world, gives 69.0%, against 78.5% when the same demonstration is followed by interaction with the world (p = 0.003). — 69.0% demonstration-only vs 78.5% with rehearsal (p = 0.003) (p. 10): "Writing the memory from the demonstration alone, without imitation or rehearsal in the
world, gives 69.0%, against 78.5% when the same demonstration is followed by interaction with the world
(p = 0.003)."
- Without a demonstration the mean drops from 86.0% to 56.5%, the largest gap in the study. — 86.0% → 56.5% without the demonstration (p. 12): "and the mean drops from 86.0% to 56.5%, the largest gap in the
study."
- On the dual-arm PiPER, with memories rehearsed in simulation and remapped by a lightweight adapter, RoboScript succeeds on 10 of 10, 7 of 10, 7 of 10 and 6 of 10 episodes on four tasks. — 10/10, 7/10, 7/10, 6/10 episodes over four real-robot tasks (p. 13): "RoboScript succeeds on 10 of 10, 7 of 10, 7 of 10,
and 6 of 10 episodes on Click Bell, Grab Roller, Move Playingcard Away, and Stack Bowls Two, respectively."

- Boundary (search pipeline): It does not establish per-demonstration value or a selection rule: exactly one automatically chosen demonstration per task is given, and no experiment varies which demonstration is used. It is one simulated benchmark plus a four-task real-robot check, with API-hosted models and leaderboard baselines, so the 83.4% level is not a cross-embodiment or deployment guarantee.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.12885v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.12885
- Versioned PDF: https://arxiv.org/pdf/2611.12885v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-26.xml` (SHA-256 `de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12885 (captured bytes SHA-256 `b3c1bda110751d6013eec13d2df772a2a55e736c0da6a149dd5178dcd88bbeba`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 245

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

