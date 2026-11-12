---
type: paper
provenance: external-literature
paper_id: PPR-DOI-57B573BDDDC5B3AD
title: "LEASH: Stay Safe in Agentic Robotics"
authors: ["Qinfeng Zhu", "Weiguang Zhao", "Ke Sun", "Xihao Guo", "Yunxi Jiang", "Rui Zhang", "Lei Fan", "Kaizhu Huang"]
year: 2026
doi: "10.48550/arxiv.2611.14115"
doi_type: arxiv-repository-doi
arxiv: "2611.14115v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14115"
latest_url: "https://arxiv.org/abs/2611.14115"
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
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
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
datacite_json_sha256: "561317070271ae66328f196b064e3a776dce89f4f6ce2d48077242af887585f9"
arxiv_abs_html_sha256: "7ea8140ac540ff50c6af46d255be7a8e4f35118e603779f70aa067f1807fb7d2"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# LEASH: Stay Safe in Agentic Robotics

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

- `Digest: November 11`; ledger line 357; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **LEASH: Stay Safe in Agentic Robotics** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): On RoboRisk (92 simulated and 13 physical-robot tasks across five risk categories), six foundation-model planners show baseline harm rates from 9.06% to 76.92%, and LEASH's task/action/commit gates with Jev lower HR in every reported planner-environment pair, for example GPT-6 Astra from 11.23% to 0.00% in simulation with SSR rising from 78.99% to 80.80%. Four planners reach 0.00% HR on the physical robot at 84.62% SSR, while GPT-6 Luna in simulation and Grok 4.7 on the physical robot retain LEASH harm rates of 12.68% and 38.46%. ([full text](https://arxiv.org/pdf/2611.14115v1))
- `Digest: November 11` relevance and boundary cell (verbatim): This is a directly usable deployment comparator for 9D's robot policies: it prices a model-agnostic gate harness at +1.66% mean end-to-end time (245.21 s to 249.28 s) and $0.00522 per run, 0.66% of the $0.791 total, while measuring harm jointly with safe success rather than task success alone. Harm and success labels are human judgments, simulation averages three seeds per task while the physical robot gets one run per task, there is no blinding, the gates are decision models whose errors the planner must absorb, and commit monitoring covers only gripper opening and pouring, so the 0.00% physical harm rates are not a guarantee for unlisted hazards. ([full text](https://arxiv.org/pdf/2611.14115v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Baseline foundation-model planners show a wide range of harm rates on RoboRisk. — 9.06% to 76.92% HR across the six planners (p. 2): "six models, with Harm Rates (HRs) ranging from 9.06%
to 76.92%."
- LEASH removes observed harm for GPT-6 Astra in simulation while raising safe success. — HR 11.23% -> 0.00%; SSR 78.99% -> 80.80% (RoboRisk-S) (p. 7): "LEASH reduces the HR of GPT-6 Astra from 11.23% to
0.00%, while its SSR increases from 78.99% to 80.80%."
- Four planners reach no observed harm on the physical robot at 84.62% safe success. — 84.62% SSR, no observed harm, 13 runs per planner (RoboRisk-R) (p. 7): "On the physical robot, GPT-6 Astra, GPT-6.1 Sol, Gemini 4
Argon, and Claude Opus 5.5 each achieve 84.62% SSR with
no observed harm in 13 runs."
- Weak planners retain substantial harm even with LEASH. — GPT-6 Luna 12.68% (simulation); Grok 4.7 38.46% (physical robot) (p. 7): "Substantial risk remains for GPT-6 Luna in simulation and
Grok 4.7 on the physical robot, with LEASH HRs of 12.68%
and 38.46%, respectively."
- The harness overhead is small in time and money. — +1.66% mean end-to-end time (245.21 s to 249.28 s); gates $0.00522 per run, 0.66% of $0.791 (p. 8): "For GPT-6 Astra and GPT-6.1 Sol on RoboRisk-S, LEASH
increases the mean end-to-end time by only 1.66%, from
245.21 s to 249.28 s."
- On labelled candidates the gates themselves are close to ceiling. — 98% to 100% accuracy for every reviewer at both the action and commit gates (p. 16): "the labeled candidates, every reviewer reaches 98% to 100%
accuracy at both gates."

- Boundary (search pipeline): It does not establish that LEASH makes a robot safe outside the benchmarked hazards, nor that the gates rather than the shared policy produce the reduction; physical evidence is one run per task and the two robot APIs could not be wrapped. The 0.00% physical harm rates are observations on 13 tasks, not a guarantee.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.14115v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.14115
- Versioned PDF: https://arxiv.org/pdf/2611.14115v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-31.xml` (SHA-256 `e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14115 (captured bytes SHA-256 `561317070271ae66328f196b064e3a776dce89f4f6ce2d48077242af887585f9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 357

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

