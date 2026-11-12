---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E6923C07A9A282CA
title: "Are Dense Rewards Worth Their Tokens in GRPO?"
authors: ["Vikash Singh", "Weicong Chen", "Debargha Ganguly", "Yanyan Zhang", "Mohsen Hariri", "Sreehari Sankar", "Wang Yang", "Chaoda Song", "Alexander Nemecek", "Osama Zafar", "Yuting Shao", "Kai Ye", "Biyao Zhang", "Xinpeng Li", "Shouren Wang", "Erman Ayday", "Jing Ma", "Sanmukh Rao Kuppannagari", "Vipin Chaudhary"]
year: 2026
doi: "10.48550/arxiv.2611.13560"
doi_type: arxiv-repository-doi
arxiv: "2611.13560v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13560"
latest_url: "https://arxiv.org/abs/2611.13560"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5"
datacite_json_sha256: "b1629be48dc0fb5a8589d18ddf98d386ef6b30f0046114c742ed5dbb9effa877"
arxiv_abs_html_sha256: "c4da3831faacdac5cf937a57abf730f9f05d7dda9d324974292a272895fd3594"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Are Dense Rewards Worth Their Tokens in GRPO?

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

- `Digest: November 11`; ledger line 252; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Are Dense Rewards Worth Their Tokens in GRPO?** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): At a matched 12.25M generated-token budget on Qwen2.5-1.5B, the k = 4 Monte-Carlo reward makes 50 updates against 584 for outcome-only GRPO and ends 14.3 points lower, and it is still 7.8 points lower at equal H200 training time. Prompt selection by a predicted-success critic gains 1.7 points on Qwen3-0.6B and 0.8 on Qwen2.5-1.5B at equal tokens, but a 2x learning-rate baseline comes within half a point. ([full text](https://arxiv.org/pdf/2611.13560v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The gain is a head start worth about a fifth of the token budget that fades by 2B, and the account that it appears when candidates are predicted to fail more often than not was formed post hoc and held in five of six preregistered tests. The claim that no dense-reward variant wins even with more training time comes from a single 768-token study on one model, so it is not established across models. ([full text](https://arxiv.org/pdf/2611.13560v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- At a matched generated-token budget, the k = 4 Monte-Carlo reward makes 50 updates while outcome-only GRPO makes 584, because continuations take 91% of generated tokens — 50 vs 584 updates; 91% of generated tokens (p. 5): "At k = 4, continuations take 91% of the generated tokens,
so by the time the token budget B is used up, training with
it has made 50 updates and outcome-only GRPO 584."
- At the reward's own training time, outcome-only GRPO leads by 7.8 points, in all twelve seeds — -7.8 points [6.8, 8.8] (p. 5): "Even when
it stops at the reward’s training time, outcome-only GRPO
leads by 7.8 [6.8, 8.8] points, in all twelve seeds† ."
- Prompt selection gains at equal tokens on two of six models: 1.7 points on Qwen3-0.6B and 0.8 on Qwen2.5-1.5B, with 1.0 and 0.5 at equal training time — +1.7 and +0.8 points (equal tokens); +1.0 and +0.5 (equal time) (p. 7): "Yes, on two of six models: by 1.7 and 0.8 points at equal
tokens and by 1.0 and 0.5 at equal training time (exploratory)."
- The per-token gradient efficiency test ranks the Monte-Carlo variants as training does but overestimates accuracy by 0.8 to 1.8 points on average across five rewards — overestimate of 0.8 to 1.8 points (p. 6): "Across all five rewards, the extrapolation overestimates accuracy by 0.8 to 1.8 points on average, and every interval
excludes zero (exploratory for the Monte-Carlo rewards)."
- The matched-compute studies comprise 1,668 runs and 1,468 GPU-hours on one GPU per run — 1,668 runs; 1,468 GPU-hours (p. 17): "Together the studies comprise 1,668 runs and
1,468 GPU-hours, with one GPU per run."

- Boundary (search pipeline): Does not establish that prompt selection helps outside Qwen models on MATH, or that the mean-predicted-success rule is causal rather than a post-hoc account: Llama-3.2-1B and 3B were the only non-Qwen tests and neither showed the predicted gain. Compute is matched in generated tokens and wall-clock training hours, not in FLOPs or memory, and the token budget excludes the critic's prefill pass.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13560v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13560
- Versioned PDF: https://arxiv.org/pdf/2611.13560v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-29.xml` (SHA-256 `15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13560 (captured bytes SHA-256 `b1629be48dc0fb5a8589d18ddf98d386ef6b30f0046114c742ed5dbb9effa877`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 252

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

