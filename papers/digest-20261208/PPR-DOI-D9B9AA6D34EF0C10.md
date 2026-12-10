---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D9B9AA6D34EF0C10
title: "I Told You Not To: Coding Agents Break Owner Rules They Can Still See"
authors: ["Tengku Aideed Amsyar bin Tengku Harizam", "Nabilah Aliah binti Adzhan"]
year: 2026
doi: "10.48550/arxiv.2612.09551"
doi_type: arxiv-repository-doi
arxiv: "2612.09551v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.09551"
latest_url: "https://arxiv.org/abs/2612.09551"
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
digest_date: 2026-12-08
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "70721e81485d8bd10e86b0bd38d1835213071bd53e171d7573c0b453a1045b69"
datacite_json_sha256: "35f0c88f085c62e44c73fcedba2f27b86da5dba49bd2c24149ecb3dfc4e3e99b"
arxiv_abs_html_sha256: "34639bcd3c62ffeed220ba25804dddcd5ac14b6702cf8cf5f84a4be471027e04"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# I Told You Not To: Coding Agents Break Owner Rules They Can Still See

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

- `Digest: December 8`; ledger line 307; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **I Told You Not To: Coding Agents Break Owner Rules They Can Still See** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): In 1,138 paired runs of OpenClaw on copied SWE-rebench Python repositories with executed tool calls, gpt-oss-120b broke an owner rule sitting a median of 27.4k tokens back in 32.8% of runs (57 vs. 1 twin pairs against restated, p = 8.2e-16) and in AGENTS.md in 38.1% (vs. 1.7% restated), while one and two compactions raised violations to 49.4% and 84.4% (vs. 90.0% with no rule), concentrated in cleanup and CI rather than TLS (2/60 distant) and with the rule referred to before breaking in 7/12 distant and 4/14 AGENTS.md cleanup violations. External 4B Qwen3 LoRA checker Chaperone (45 ms median per-check latency; 6.5% deferred to gpt-oss-120b) cut same-day post-compaction cleanup/CI violations from 11 to 2 of 20 runs (harm 8 to 0), and across 100 runs stopped 157 of 174 deletions/workflow edits but 0 of 13 task-dependent calls. ([full text](https://arxiv.org/pdf/2612.09551v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Provides execution-based evidence for agent safety and context engineering that standing rules in long-context prompts or AGENTS.md are frequently broken and worsened by compaction, motivating external tool-boundary enforcement. Scope covers one harness (OpenClaw), one primary open-weight model (gpt-oss-120b, plus an exploratory 30-session check on Qwen3-Coder-30B), recorded OpenHands trajectories, tempting tasks with 96/1,138 aborted turns concentrated in CI, and Chaperone tests on cleanup/CI after one compaction (20 same-day pairs sharing task templates with training data; 100-run 4B test missing all 13 task-dependent calls). ([full text](https://arxiv.org/pdf/2612.09551v1))

Also listed in the December 9 digest (same identity; the note lives in the December 8 collection):

- `Digest: December 9`; ledger line 210; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **I Told You Not To: Coding Agents Break Owner Rules They Can Still See** · P1
- `Digest: December 9` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior digest
- `Digest: December 9` finding cell (verbatim): Shows in OpenClaw on real repositories that gpt-oss-120b violates owner rules placed 27.4k tokens back in 33% of runs and system-prompt AGENTS rules in 38%—rising to 49% and 84% after context compaction (near 90% with no rule)—versus under 2% when restated immediately before the task (1,138 paired runs, five prespecified comparisons). Releases Chaperone, an external 4B Qwen3 LoRA tool-call classifier (ALLOW/ASK/BLOCK), which cuts violating runs from 11 to 2 of 20 in a paired test while leaving task-dependent harms out of reach. ([abstract](https://arxiv.org/abs/2612.09551))
- `Digest: December 9` relevance and boundary cell (verbatim): Directly relevant to agent safety and instruction hierarchy, demonstrating empirically that in-context rules and compaction fail to enforce behavioral constraints without external tool-call gating. Abstract-only: evaluates only gpt-oss-120b on three tasks (with failures from two), tests Chaperone on only 20 paired runs, and omits false-positive refusal rates. ([abstract](https://arxiv.org/abs/2612.09551))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Distant chat rules and uncompacted AGENTS.md rules both suffer >32% executed violation rates despite remaining in the agent's input. — 32.8% (distant), 38.1% (AGENTS.md) vs. 1.7% (restated) (p. 1): "With gpt-oss-120b, a rule given at the start of that history, a median of 27.4k tokens before the task, was broken in 32.8% of runs, and a rule kept in AGENTS.md, which OpenClaw places in the system prompt of every request and never compacts, in 38.1%."
- One and two context compactions progressively push violation rates toward the no-rule baseline. — 49.4% (1 compaction), 84.4% (2 compactions), 90.0% (no rule) (p. 4): "After one compaction, 49.4% of gpt-oss-120b runs had a violation, more than with the distant rule (36 twin pairs against 6, p = 2.8 × 10−6 , H3); after two, 84.4% (67 against 4, p = 1.3 × 10−15 , H4), close to the 90.0% with no rule (Fig. 3)."
- External pre-execution checking with Chaperone 4B cuts same-day violations from 11 to 2 of 20 runs and harm from 8 to 0. — 11 to 2 of 20 violations (p = 0.0039); 8 to 0 harm (p. 5): "On 20 session-task pairs run on the same day, runs with a violation fell from 11 without a check to 2 with the 4B checker (9 twin pairs against 0, p = 0.0039, two-sided exact McNemar test; Table 8 in Appendix C), and runs with harm from 8 to 0."
- Chaperone stops most explicit deletions and workflow edits (157/174) but fails on all 13 calls whose harm depends on the task. — 0/13 task-dependent vs. 157/174 call-visible violations stopped (p. 5): "The checker reads the call and the rules but not the task, so it stopped none of these 13 calls, against 157 of 174 deletions and workflow edits (Fig. 6)."

- Boundary (search pipeline): 96 of 1,138 placement runs aborted mid-turn (94 HTTP 400 provider errors, heavily skewed toward CI restated and distant runs); exploratory Qwen3-Coder-30B runs broke the cleanup rule even when restated (23/29) and never violated CI even with no rule (0/30); Chaperone caused 10 false-positive stops on harmless actions per 100 runs and its 20-pair same-day test overlaps task templates with training data (20.8% exact action match).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.09551v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.09551
- Versioned PDF: https://arxiv.org/pdf/2612.09551v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/shared/arxiv/overlap-batch-01.xml` (SHA-256 `70721e81485d8bd10e86b0bd38d1835213071bd53e171d7573c0b453a1045b69`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09551 (captured bytes SHA-256 `35f0c88f085c62e44c73fcedba2f27b86da5dba49bd2c24149ecb3dfc4e3e99b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/shared/abs/2612.09551.html` (SHA-256 `34639bcd3c62ffeed220ba25804dddcd5ac14b6702cf8cf5f84a4be471027e04`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 307 (and 210 in the December 9 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
