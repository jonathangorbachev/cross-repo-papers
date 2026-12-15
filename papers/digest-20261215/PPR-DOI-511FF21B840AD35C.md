---
type: paper
provenance: external-literature
paper_id: PPR-DOI-511FF21B840AD35C
title: "RSI-Audit: Measuring Frontier Agents on Auditing RL Environments for Recursive Self-Improvement"
authors: ["Zhengyan Shi", "Yixuan Su", "Anqing Zheng", "Billy Porter", "Jeonghye Kim", "Yao Lu", "Hyunwoo Kim", "Qiang Zhang", "Xingdi Yuan"]
year: 2026
doi: "10.48550/arxiv.2612.22670"
doi_type: arxiv-repository-doi
arxiv: "2612.22670v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22670"
latest_url: "https://arxiv.org/abs/2612.22670"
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
digest_date: 2026-12-15
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804"
datacite_json_sha256: "25ebfde2002096450d6703a194722a66911699bcc97d5a2c3f8808ea098797b9"
arxiv_abs_html_sha256: "355981b0cfd35fa429a91f9685f22907646b5820a055a8f19e98a7b185ba5d77"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# RSI-Audit: Measuring Frontier Agents on Auditing RL Environments for Recursive Self-Improvement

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

- `Digest: December 15`; ledger line 251; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **RSI-Audit: Measuring Frontier Agents on Auditing RL Environments for Recursive Self-Improvement** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Across 40 long-horizon software engineering RL environments (2,061 candidate F2P tests, 119 unfair across 34 defective tasks and 6 clean tasks) and 3,040 rollouts over 26 frontier LLM-harness pairs, Claude Fable 5.2 (max, 1 trial per environment at $110.76/audit and 1.27M output tokens) reaches 57.5% exact-match Pass@1, followed by Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), and Gemini 4 Carbon (high) at 45.0%, 45.0%, and 43.3% Pass@1 (60.0%, 52.5%, and 52.5% Pass@3), whereas seven models score 23.3%–30.0% and fifteen score 10.8%–22.5% against a 15.0% always-empty baseline. The authors find that mean Pass@1 across the 25 three-trial models drops from 19.7% on single-defect tasks to 5.8% when ≥ 3 unfair tests are present (with 6 of 34 defective environments recording 0/76 exact matches across all 26 models), and while higher reasoning effort lifts Claude Opus 5.5 and Gemini 4 Carbon by +23.3 and +18.3 points over low, Grok 4.7 (20.8%–25.8%) and GPT-6.2 Sol (13.3%–20.8%) plateau and prompting GPT-6.3 Astra (max) to think carefully increases output tokens from 8.3k to 13.7k without improving Pass@1 (20.0% vs. 22.5% default). ([full text](https://arxiv.org/pdf/2612.22670v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Provides an execution-grounded diagnostic for RL reward quality and recursive self-improvement, showing that all evaluated three-trial models achieve at most 45.0% overall Pass@1 (1.0%–38.2% defective-task exact match across the eight three-trial Claude/Gemini/GPT models vs. 55.9% for single-trial Claude Fable 5.2), returning empty lists on 25.0%–95.0% of all runs while GPT-6.2 Sol flags 399–455 fair tests per tier. Scoped to 40 SWE repositories in five languages with skewed defect density (48 of 119 unfair tests in mhallsmoore/qstrader) and paired model-harness setups; Claude Fable 5.2 runs 1 trial per task, no training intervention is tested, and pages 13–26 (plus parts of pages 12 and 27) are omitted from the excerpt. ([full text](https://arxiv.org/pdf/2612.22670v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Top four frontier models on RSI-Audit Pass@1 exact set match — 57.5%, 45.0% ± 5.2%, 45.0% ± 3.2%, 43.3% ± 3.8% Pass@1 (p. 8): "Claude Fable 5.2 (max, $110.76/audit single-trial), Claude Opus 5.5 (max), Gemini 4 Neon (xhigh), and Gemini 4 Carbon (high) form the leading group at 57.5%, 45.0% ± 5.2%, 45.0% ± 3.2%, and 43.3% ± 3.8% Pass@1"
- Sharp accuracy degradation across three-trial models as unfair-test count reaches three or more — 19.7% (1 defect) -> 17.0% (2) -> 5.8% (>=3) (p. 9): "across the 25 three-trial models, mean exact match falls from 19.7% on single-defect tasks to 17.0% on two-defect tasks and 5.8% on tasks with ≥ 3 unfair tests."
- Six defective environments record zero exact matches across all 76 trials per task across all 26 models — 6/34 tasks at 0/76; 34/40 oracle cap (p. 9): "Moreover, 6 of the 34 defective environments record 0 exact matches across all 26 models combined (0/76 trials each), capping an oracle picking the best submitted answer per task at 34/40 overall and 29/40 across the top four models."
- Explicitly prompting GPT-6.3 Astra (max) not to submit early increases tokens without improving accuracy — 8.3k -> 13.7k tokens; 20.0% vs 22.5% Pass@1 (p. 4): "prompting GPT-6.3 Astra (max) to think carefully and not submit early, and the results show that mean output tokens rise from 8.3k to 13.7k while Pass@1 does not improve (20.0% with the added prompt vs. 22.5% under the default prompt)."

- Boundary (search pipeline): Evaluating each model inside its own native CLI harness confounds model capability with harness differences; the 40-environment sample spans five SWE languages only with heavily skewed defect counts (median 1 unfair test; 48 of 119 unfair tests reside in mhallsmoore/qstrader); no auditor-training or multi-agent verification intervention is evaluated; and pages 12-27 (conclusions and full environment catalog) are omitted from the provided text.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.22670v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.22670
- Versioned PDF: https://arxiv.org/pdf/2612.22670v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-07.xml` (SHA-256 `5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.22670 (captured bytes SHA-256 `25ebfde2002096450d6703a194722a66911699bcc97d5a2c3f8808ea098797b9`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.22670.html` (SHA-256 `355981b0cfd35fa429a91f9685f22907646b5820a055a8f19e98a7b185ba5d77`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 251

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
