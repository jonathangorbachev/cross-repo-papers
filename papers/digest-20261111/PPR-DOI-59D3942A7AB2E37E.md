---
type: paper
provenance: external-literature
paper_id: PPR-DOI-59D3942A7AB2E37E
title: "Dependable Long-Horizon LLM Agents: A Trajectory-Centered Empirical Study of Where Errors Enter and Which Controls Reach Them"
authors: ["Shaohuang Wang", "Jinghao Wen", "Xulei Zhang", "Xun Jiao"]
year: 2026
doi: "10.48550/arxiv.2611.13254"
doi_type: arxiv-repository-doi
arxiv: "2611.13254v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13254"
latest_url: "https://arxiv.org/abs/2611.13254"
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
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092"
datacite_json_sha256: "a21757a914df833b9e74c7c0586e83ef7d1cf14cdcad46d16f7f1275c465e356"
arxiv_abs_html_sha256: "fd47221f8f4ae27e163e7fdfa676efedc898c9adc5a2d80253fd4a9fc26653de"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Dependable Long-Horizon LLM Agents: A Trajectory-Centered Empirical Study of Where Errors Enter and Which Controls Reach Them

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

- `Digest: November 11`; ledger line 369; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Dependable Long-Horizon LLM Agents: A Trajectory-Centered Empirical Study of Where Errors Enter and Which Controls Reach Them** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): Across 95 failed runs of six multi-agent systems, 72% (68 runs) already contain contradicting evidence before the failure and no agent acts on it in 88% of those, while on the 88 Who&When runs faults enter at a median 0.18 of the run. An independent judge reading unused evidence would have reached 74% of episodes, 70 of 95, against 1% for checkpoint/restore, and 26 of 58 hand-crafted Who&When runs (45%) end in a provider content-filter crash, 25 of them with a fallback answer no agent produced. ([full text](https://arxiv.org/pdf/2611.13254v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The measurement is an annotation of 95 released failures, not a controlled intervention, so it cannot say that a named control would have prevented a failure; that needs re-running agents with the control installed, which the authors did not do. It gives 9D an audit template for evidence use in long-horizon traces, not evidence that a judge or a checkpoint improves a particular learner's decisions. ([full text](https://arxiv.org/pdf/2611.13254v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Fault origins cluster early in Who&When runs and travel a long way before the visible symptom — median origin at 0.18 of run length; median 5.5 steps to symptom (mean 17.9, maximum 126), 0.67 of the run, on 88 Who&When runs (p. 8): "On Who&When, the origin lies at a median of 0.18 of the run length, and the median distance to the symptom is 5.5 steps (mean 17.9, maximum 126), or 0.67 of the run."
- The protocol's origin is earlier than the corpus's human-labelled decisive step in 37 of 88 Who&When runs — 40 of 88 coincide, 52 (59%) within one step, 37 earlier by a median of 3 steps, 11 later (p. 8): "In 40 of 88 runs (45%) the two coincide and in 52 (59%) they are within one step; in 37 runs our origin is earlier, by a median of 3 steps, and in 11 it is later."
- Contradicting evidence was already in the trajectory before most failures, and agents rarely acted on it — 68 of 95 runs (72%); evidence already present at the fault in 32; acted on in 7 (p. 9): "In 68 runs (72%) the trajectory contains, before the symptom, an observation or message that contradicts the erroneous belief or action; in 32 of them the evidence was already present when the fault entered. Agents acted on it in only 7 runs."
- Deviation detection was mostly self-detection by the erring agent, with tools and other agents far behind — 29 of 95 runs (31%): erring agent or orchestrator 17, tool or verifier 9, another agent 3 (p. 9): "Some agent, tool, or verifier flagged a deviation in 29 runs (31%): the erring agent or its orchestrator itself in 17 (for example a progress ledger noting a loop), a tool or verifier in 9, and another agent in 3."
- Restoring the agent's own state would have sufficed in about a third of the episodes because most faults sat in a plan, brief or stop rule that a restore would replay — restore sufficient in 35 of 95 runs; 56 runs had the fault in the plan, task brief or stop rule (p. 10): "Restoring the agent’s own state to just before the origin would have sufficed in 35 runs. In 56 runs the fault lay in the plan, the task brief, or a stop rule, so a restore would replay it; the remaining runs had contaminated shared state that a local restore does not reach."
- Harness fallback answers in the hand-crafted Who&When split are mostly attributed by the corpus to an agent other than the orchestrator — 25 fallback runs: 4 attributed to the orchestrator, 21 to another agent (p. 12): "For the 25 fallback runs the corpus attributes the failure to the orchestrator in 4 cases and to another agent (mostly the web surfer) in 21."

- Boundary (search pipeline): Establishes how 95 released failures of six multi-agent systems look under one annotation protocol, not the incidence of these faults in deployment or in other systems. Control-coverage shares are trace-level judgments, so the paper does not establish that installing a named control prevents failures.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13254v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13254
- Versioned PDF: https://arxiv.org/pdf/2611.13254v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-28.xml` (SHA-256 `311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13254 (captured bytes SHA-256 `a21757a914df833b9e74c7c0586e83ef7d1cf14cdcad46d16f7f1275c465e356`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 369

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

