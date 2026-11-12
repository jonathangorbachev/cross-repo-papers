---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E87477CEAEE941AA
title: "Don't Just Trust Your Memory: Evidence-Linked Memory Reduces Memory-Induced Degradation in LLM Agents"
authors: ["Yukyeong Lee", "Yumin Choi", "Jinheon Baek", "Sung Ju Hwang"]
year: 2026
doi: "10.48550/arxiv.2611.14320"
doi_type: arxiv-repository-doi
arxiv: "2611.14320v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14320"
latest_url: "https://arxiv.org/abs/2611.14320"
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
categories: ["cs.AI", "cs.MA"]
primary_category: "cs.AI"
digest_date: 2026-11-11
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4"
datacite_json_sha256: "8759c31ba4b9796a7aa51a82e37fc14bb9216372d79c56c73755ddedfcdce054"
arxiv_abs_html_sha256: "f4be7848ac6f7dd0b1ff7532e8658def0478452184605f93cd07085b0a5d7d3f"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Don't Just Trust Your Memory: Evidence-Linked Memory Reduces Memory-Induced Degradation in LLM Agents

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

- `Digest: November 11`; ledger line 180; section: CELL and 9D memory architecture; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Don't Just Trust Your Memory: Evidence-Linked Memory Reduces Memory-Induced Degradation in LLM Agents** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): Across eight suites, WikiTrace averages 90.2 versus 79.5 for No Memory and 87.0 for the same insights without source access, and lowers Regression from 6.5% to 4.5% against a 9.7% rerun baseline, while a GLM-5.3-flash replication averages 92.7 versus 90.9 for Insights Only. Across the eight DeepSeek suites the same method costs 1.17 times Insights Only per task. ([full text](https://arxiv.org/pdf/2611.14320v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The paired Gain and Regression split against a rerun baseline is a reusable evaluation for any 9D memory that must not break already-solved tasks. It measures task outcomes only on simulated suites and never checks that a revised insight became correct, so it cannot say why memory helped. ([full text](https://arxiv.org/pdf/2611.14320v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- WikiTrace is best on all eight suites, averaging 90.2 against 79.5 for No Memory, and beats the same-insights baseline by 3.2 points on average. — Table 1 average over eight suites, three trials per suite: 90.2 versus 79.5 (No Memory) and 87.0 (Insights Only). (p. 6): "Table 1 shows that WikiTrace achieves the highest performance on all eight suites, averaging 90.2 compared with 79.5 for No Memory. It also exceeds Insights Only by 3.2 points on average, demonstrating the benefit of source evidence and the descent prompt beyond the same insights alone."
- Access to source evidence lowers memory-induced degradation: Regression falls from 6.5% to 4.5%, below the 9.7% of the rerun baseline. — Figure 5, eight-suite average with 95% bootstrap intervals over tasks. (p. 6): "WikiTrace achieves a Regression of 4.5%, compared with 6.5% for Insights Only and 9.7% for the rerun baseline."
- Degradation is mostly caused by following a memory item, and the largest single cause is an item that is simply wrong. — LLM-judged counts on tasks solved in all three no-memory trials: 52% trace to a followed item, 20% to a wrong item. (p. 3): "In 52% of these cases, the failure traces to a memory item the agent followed (A to D). Most often the item itself was wrong (A, 20%)."
- The gain replicates on a second backbone: with GLM-5.3-flash the average is 92.7, 1.8 points over Insights Only and 21.5 over No Memory, on PlanCraft and ScienceWorld. — Table 2, three trials, medium reasoning effort. (p. 8): "WikiTrace averages 92.7, exceeding Insights Only by 1.8 percentage points and No Memory by 21.5."
- The agent descends into source evidence more often on harder tasks, where its advantage is largest. — Runs on the three text-world benchmarks: descent in 22% of Easy-task runs versus 44% of Hard-task runs. (p. 6): "WikiTrace descends more often on harder tasks, in 22% of runs on Easy tasks and 44% on Hard ones."
- The improvement carries a modest test-time cost: 1.17 times Insights Only per task for 3.2 average points. — Cost comparison averaged over eight suites, with baselines given larger build budgets. (p. 8): "At test time, WikiTrace costs 1.17 times as much per task as Insights Only, averaged across suites, while improving average performance by 3.2 points."

- Boundary (search pipeline): Does not establish that source links make lessons correct, since a link lets the agent check an insight but not verify it, nor that the gains survive a memory too large to place in the prompt. All results are on simulated text worlds and tool APIs with one harness and two backbones, so nothing is established for robot memory or for weight-based learning.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.14320v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.14320
- Versioned PDF: https://arxiv.org/pdf/2611.14320v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-31.xml` (SHA-256 `e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14320 (captured bytes SHA-256 `8759c31ba4b9796a7aa51a82e37fc14bb9216372d79c56c73755ddedfcdce054`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 180

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

