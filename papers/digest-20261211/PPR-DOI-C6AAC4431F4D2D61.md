---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C6AAC4431F4D2D61
title: "FM-Pochi-32B: Beyond Open Weights With A Fully Open IMO-Medalist LLM to Study Emergent Math Reasoning"
authors: ["Yi-Chia Chen", "Kha Vu Chan", "Manh Nguyen", "Geremie Yeo", "Jacob Morrison", "Anna Genevaux", "Philip Vonderlind", "Sam Bealing", "Adam Vawda", "Michal Stefanik", "Pontus Stenetorp", "Simon Frieder"]
year: 2026
doi: "10.48550/arxiv.2612.17241"
doi_type: arxiv-repository-doi
arxiv: "2612.17241v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17241"
latest_url: "https://arxiv.org/abs/2612.17241"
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
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6"
datacite_json_sha256: "eb1449ba286fcda530e95be99c2f258005900b7818ec12d863c22d2d1e160e69"
arxiv_abs_html_sha256: "dcdd361895ba6c78709a0e8a900592c64af2e9bd06d0f9e28331e6df931416dc"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# FM-Pochi-32B: Beyond Open Weights With A Fully Open IMO-Medalist LLM to Study Emergent Math Reasoning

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

- `Digest: December 11`; ledger line 147; section: Post-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **FM-Pochi-32B: Beyond Open Weights With A Fully Open IMO-Medalist LLM to Study Emergent Math Reasoning** · P2
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): Starting from Olmo-3.1-32B-Think via tokenizer transplantation, 22.3B-token SFT, YaRN extension to 128K, offline distillation, and multi-agent full-vocabulary on-policy distillation on 1,776 hard problems with DeepSeek-V4-Flash as teacher, pre-cutoff FM-Pochi-32B scores 21 / 42 on IMO 2026 under a tool-free High proof-search budget (up to 512 proof and 16,384 verification calls per problem), earning full credit on Problems 1, 4, and 5 and exceeding the Bronze threshold of 16 / 42. Higher-budget Xhigh reruns (up to 1,024 proof and 65,536 verification calls) reproduce full-credit solutions on Problems 1, 4, and 5, expert grading verifies 28 / 42 (Silver-equivalent) on IMO 2025, and FM-Pochi-32B earns 17 of 20 transparency and evaluation-quality assessment points (next-highest shown in Table 1: 12 for GLM-5.2 + AutoFyn), though trailing closed and partially/post-eval open scores up to 42/42. ([full text](https://arxiv.org/pdf/2612.17241v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Establishes a uniquely inspectable post-training and inference-time search artifact for mathematical reasoning, releasing pre-competition weights, intermediate checkpoints (with step 225 as the final stable evaluated checkpoint before step-250 gradient spikes), training data/code, and complete reasoning traces. Boundaries: official IMO 2026 marking schemes were unavailable and grading was done by a project contributor (cross-checked with GPT-5.6 Sol Pro) rather than an independent audit, pre-cutoff weights do not prove preregistered harness or checkpoint selection, Table 1 compute budgets are unmatched, and Section 6 baseline/ablation results are absent from the visible excerpt. ([full text](https://arxiv.org/pdf/2612.17241v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- IMO 2026 overall score and per-problem full-credit results relative to Bronze threshold in a complete six-problem run. — 21 / 42 (Bronze >= 16 / 42) (p. 1): "In a complete six-problem evaluation the system scored 21 / 42 points on the IMO26 problems, receiving full credit on Problems 1, 4, and 5, exceeding the Bronze threshold of 16 / 42."
- Expert-verified IMO 2025 score equivalent to a Silver medal. — 28 / 42 (Silver-equivalent) (p. 1): "The same human expert verified our 28 / 42 result on IMO 2025, equivalent to a Silver medal."
- Transparency and evaluation-rigour assessment score out of 20 compared against other IMO 2026 systems. — 17 / 20 assessment points (p. 2): "FM-Pochi-32B scored 21/42 (bronze level) and earned 17 of 20 assessment points, the highest assessment total among the systems shown."
- Project-affiliated human grading qualification and scope boundary. — Contributor grader (non-independent) (p. 10): "The grader is a contributor to the project; the evaluation should be described as expert human assessment, not an institutionally independent audit or official IMO coordination."

- Boundary (search pipeline): Pages 11–114 (including Section 6 baseline/stage ablations against Olmo-3.1-32B-Think and FM-Pochi-32B-OPD, plus Appendices B, D, G) are omitted from the provided excerpt, preventing direct inspection of controlled stage-by-stage gains; training was halted at step 225 due to gradient-norm spikes and length explosions appearing by step 250; and stability reruns are reported only for the three solved problems under Xhigh budget rather than full multi-seed six-problem runs.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17241v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17241
- Versioned PDF: https://arxiv.org/pdf/2612.17241v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-02.xml` (SHA-256 `cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17241 (captured bytes SHA-256 `eb1449ba286fcda530e95be99c2f258005900b7818ec12d863c22d2d1e160e69`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.17241.html` (SHA-256 `dcdd361895ba6c78709a0e8a900592c64af2e9bd06d0f9e28331e6df931416dc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 147

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
