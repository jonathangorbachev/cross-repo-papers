---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6326E33C6A98D8FC
title: "MoE-DAgger: Transition-Aware Router-Entropy Gating for Selective Human Correction in Phase-Structured Manipulation"
authors: ["Sungjun Heo", "Sungjun Yang", "Heedon Jeong", "Junhyoung Ha", "Jeong hwan Jeon"]
year: 2026
doi: "10.48550/arxiv.2611.10825"
doi_type: arxiv-repository-doi
arxiv: "2611.10825v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10825"
latest_url: "https://arxiv.org/abs/2611.10825"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed"
datacite_json_sha256: "485306880787d2175f04050d25b3e9ef3136b168d4d326bb1ee3bffd5e691015"
arxiv_abs_html_sha256: "5aab287c54d66b548bcdf47367ff66c988dc193c58b9ec3513bb21130cad9446"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# MoE-DAgger: Transition-Aware Router-Entropy Gating for Selective Human Correction in Phase-Structured Manipulation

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

- `Digest: November 10`; ledger line 309; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **MoE-DAgger: Transition-Aware Router-Entropy Gating for Selective Human Correction in Phase-Structured Manipulation** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): On two real Franka pushing tasks, the phase-aware gate reached 84.0% and 78.0% task success under matched active human-control time (112.55 s and 127.55 s), 22 and 26 percentage points above the same entropy signal without phase topology, with no observed collisions in 50 rollouts per task. On the shared 50-trace audit it placed 83.3% and 80.0% of first proposals inside failure-mode critical windows at B = 15 and 25, against 70.0% and 72.0% for ACT temporal disagreement and 63.3% and 60.0% for ensemble disagreement. ([full text](https://arxiv.org/pdf/2611.10825v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This is a concrete acquisition-policy comparator: it prices a query rule in active human-control seconds and scores first-proposal timing against frozen failure windows, which is the decision robot-data curation should be judged on. One robot, one pushing family, one acquisition set per method-task cell and two training seeds mean the 22- and 26-point gaps are not acquisition-set replication. ([full text](https://arxiv.org/pdf/2611.10825v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Under matched active human-control budgets, MoE-DAgger reached higher task success than the phase-unaware entropy gate on both tasks, with no observed collisions. — 84.0% Green and 78.0% Red, 22 and 26 percentage points above phase-unaware filtered entropy, 0 collisions in 50 rollouts per task. (p. 1): "MoE-DAgger achieves
84.0% task success on Green and 78.0% on Red, exceeding
phase-unaware filtered entropy by 22 percentage points on
Green and 26 points on Red, with no observed collisions in 50
rollouts per task."
- On the shared intervention-free trace archive, MoE-DAgger's first proposals fell inside failure-mode critical windows more often than the phase-unaware action-disagreement baselines. — 83.3% and 80.0% at B=15 and 25, versus 70.0% and 72.0% for temporal action-chunk disagreement. (p. 1): "On 50 shared intervention-free traces per task,
83.3% and 80.0% of its first proposals fall on failed rollouts
within predefined failure windows when 15 and 25 traces
are selected, compared with 70.0% and 72.0% for temporal
action-chunk disagreement"
- Removing only the adjacent veto in an active ablation cut task success, so suppressing queries at benign handoffs is the mechanism the paper credits. — No-veto 68.0% and 60.0% versus full gate 84.0% and 78.0%; the full-minus-no-veto gain is +16/+18 points but its intervals include zero ([-0.8, 31.8]/[-0.1, 34.6]). (p. 8): "Task success improves by 16/18 percentage points, although the intervals for these differences include zero
([−0.8, 31.8]/[−0.1, 34.6])"
- In shadow replay the complete rule reduced proposal edges and proposal incidence and almost eliminated overlap with adjacent handoffs. — Edges fell to 36 (Green) and 34 (Red); proposals on 32/50 and 27/50 rollouts; handoff overlap 0/147 and 3/143. (p. 7): "edge counts to 36/34, proposal incidence to 32/27 of 50"

- Boundary (search pipeline): It does not establish that the gate generalizes to other robots, tasks, learned or nonlinear phase graphs, or multitask skill reuse. The critical windows are retrospective, so a credited proposal is not evidence that the intervention would recover the rollout, and collision coverage rests on 3 Green and 4 Red failures. One aggregation round and one acquired dataset per condition leave convergence and acquisition-set variability untested.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.10825v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.10825
- Versioned PDF: https://arxiv.org/pdf/2611.10825v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-21.xml` (SHA-256 `36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10825 (captured bytes SHA-256 `485306880787d2175f04050d25b3e9ef3136b168d4d326bb1ee3bffd5e691015`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 309

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

