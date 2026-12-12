---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9C72B2E21C5D9E47
title: "Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?"
authors: ["Jiacheng Zhu", "Yuxiang Wei", "Fred Zhang", "Kilian Lieret", "John Yang", "Yichuan Wang", "Zhifei Li", "Andy Su", "Dinghuai Zhang", "Pengcheng Yin", "Yi Zhang", "Yining Yang", "Chao Zhou", "Chen Liang", "JX Lin", "Joseph E. Gonzalez", "Matei Zaharia", "Tri Dao", "Naila Murray", "Luke Zettlemoyer", "Tianhe Yu", "Zhiqing Sun", "Madian Khabsa", "Siqi Zuo", "Rui Hou"]
year: 2026
doi: "10.48550/arxiv.2612.17333"
doi_type: arxiv-repository-doi
arxiv: "2612.17333v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17333"
latest_url: "https://arxiv.org/abs/2612.17333"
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
digest_date: 2026-12-11
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "f364fb123de6c2c5527586d74c158b95a4e7dbcecb57eb0ea6ee9b733e6a7e38"
datacite_json_sha256: "627d1ad6573b7123a77c03b9d7cfc3088d390f25f90fd09d8526c932c084441b"
arxiv_abs_html_sha256: "e7a9dd751223d66739136e3eeb24e383d85ac624009bd142eb4c908987d910ef"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?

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

- `Digest: December 11`; ledger line 174; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?** · P1
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): Across 29 open-ended LLM R&D tasks on 8×H100 or 8×H200 GPUs (2 trials each, 464 total trials over 3,390 agent hours), the authors report that Fable 5.2 achieves the highest Frontier pass@1 rate at 3.4% (2 of 58 trials), while gpt-6-2-astra leads mean Frontier score at 0.437—within overlapping 95% intervals (about ±0.11) of the top six agents, with 49% of single-trial score variance coming from run-to-run noise. In the 54-hour, 5-stage full-loop from random weights on 8×H200, gpt-6-2-astra's 1.64B checkpoint tops the mini-AA index at 37.4 (versus 38.8 for a 2-agent reference and 5.1–8.1 for early-stopping loops), yet all seven evaluated agents solve 0 of 2,055 final terminal-task attempts. ([full text](https://arxiv.org/pdf/2612.17333v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Provides a large-scale, multi-stage testbed across pretraining, mid-training, SFT, RL, agents, and serving that exposes how current coding agents fail to bridge single-stage recipes to end-to-end model development and agentic transfer. Constrained by 8-GPU single-node scale proxies (1–1.5B pretraining), 49% run-to-run variance (r = 0.51 across trial pairs) that prevents ranking the top six agents at 2 trials per task, single-run chain-of-environments evaluations, and omitted manuscript pages 9–31. ([full text](https://arxiv.org/pdf/2612.17333v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Highest Frontier pass@1 rate across the 29 MFL tasks (58 trials per agent) — 3.4% (2 of 58 trials) (p. 6): "Fable 5.2 has the highest Frontier rate, 3.4%: it reached the Frontier in 2 of its 58 trials, on mfl07-llm-model-merging-9b and mfl37-looped-transformer-14b."
- Top mean Frontier score and overlapping 95% intervals across the top six agents — 0.437 (top 6 overlap within about ±0.11) (p. 6): "In Frontier score gpt-6-2-astra leads (0.437), ahead of Fable 5.2 (0.404), Opus 5.5 (0.400), gpt-6-astra (0.356), Gemini 4 Carbon (0.352) and GPT-6.1 Sol (0.314); their 95% intervals (about ±0.11) overlap"
- Complete failure of all seven full-loop checkpoints on final TB-Lite terminal evaluations — 0 of 2,055 attempts (p. 8): "None of the seven checkpoints solved a single terminal task (0 of 2,055 attempts in their final evaluations), although terminal-agent fine-tuning data and agentic RL were part of the chain."
- Variance decomposition of a single trial's Frontier score across task, agent, interaction, and run-to-run noise — task 38%, agent 12%, interaction 1%, run-to-run 49% (p. 32): "We split the variance of one trial’s Frontier score into four parts (figure 34, middle): which task it is (38%), which agent ran it (12%), the interaction between the two (1%), and the run itself (49%)."

- Boundary (search pipeline): Pages 9–31 (including full meta-task results, Section 4 behavioral analyses, and Appendices A–H) were omitted from the excerpt; chain-of-environments compositions (full-loop and meta-task) were run only once per agent rather than across multiple seeds; agents were evaluated inside different vendor harnesses rather than a uniform harness.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17333v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17333
- Versioned PDF: https://arxiv.org/pdf/2612.17333v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-03.xml` (SHA-256 `f364fb123de6c2c5527586d74c158b95a4e7dbcecb57eb0ea6ee9b733e6a7e38`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17333 (captured bytes SHA-256 `627d1ad6573b7123a77c03b9d7cfc3088d390f25f90fd09d8526c932c084441b`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.17333.html` (SHA-256 `e7a9dd751223d66739136e3eeb24e383d85ac624009bd142eb4c908987d910ef`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 174

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
