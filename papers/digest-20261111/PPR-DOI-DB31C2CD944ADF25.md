---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DB31C2CD944ADF25
title: "Which Successes Make Good References? Action-Sequence Alignment for Multi-Turn On-Policy Distillation"
authors: ["Mufei Li", "Nikki Lijing Kuang", "Zhuoer Wang", "Samson Koelle", "Jie Yuan", "Manqing Mao", "Hong Wang", "Yanjun Lin", "James Feng", "Daniel Edmiston", "Pan Li", "Wei Niu"]
year: 2026
doi: "10.48550/arxiv.2611.13135"
doi_type: arxiv-repository-doi
arxiv: "2611.13135v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13135"
latest_url: "https://arxiv.org/abs/2611.13135"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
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
arxiv_api_bytes_sha256: "de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8"
datacite_json_sha256: "aff22ab9a8a04689a2f44591b4871114b656358c9c4461016d3cd8501ba5442f"
arxiv_abs_html_sha256: "6c19c1525dee357b5b9bb5bfd0984543bb2371be253dfc5d0fa2e7d98ccbfbe1"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Which Successes Make Good References? Action-Sequence Alignment for Multi-Turn On-Policy Distillation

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

- `Digest: November 11`; ledger line 250; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Which Successes Make Good References? Action-Sequence Alignment for Multi-Turn On-Policy Distillation** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): LCS reference selection raises ALFWorld Valid Unseen overall success from 78.4% to 85.8% (Qwen2.5-3B-Instruct) and from 83.6% to 94.0% (Qwen2.5-7B-Instruct) over vanilla OPD, and on τ3-bench airline raises Pass^4 from 30.0% to 41.7% for Qwen3.5-2B and from 26.7% to 38.3% for Qwen3.5-4B. Airline-trained checkpoints transfer to retail without further optimization, with Pass^1 rising from 70.4% to 78.3% and from 56.2% to 69.4%. ([full text](https://arxiv.org/pdf/2611.13135v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The selector is a proxy validated only by end-task success, and the vanilla-OPD comparison also changes the update set to failures only, so the reported gain is not attributable to selection alone. Cost is disclosed only as roughly 4,500 A100 GPU-hours for all runs, with no per-selector accounting. ([full text](https://arxiv.org/pdf/2611.13135v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- LCS is the only evaluated reference selector that improves over reference-free vanilla OPD on both ALFWorld overall scores and all three airline metrics. — Claim is comparative across eight reference selectors (seven alternatives plus LCS) against vanilla OPD; no single number. (p. 1): "Experiments on ALFWorld and the airline domain of τ 3 -bench show that LCS is the only
evaluated reference selector to improve over reference-free vanilla OPD on both ALFWorld overall scores
and all three airline metrics."
- On ALFWorld Valid Unseen, LCS improves overall success over vanilla OPD for both students. — 78.4% -> 85.8% (Qwen2.5-3B-Instruct); 83.6% -> 94.0% (Qwen2.5-7B-Instruct) (p. 7): "On the more challenging Valid Unseen split, LCS improves overall success over vanilla OPD from 78.4% to 85.8% for Qwen2.5-3BInstruct and from 83.6% to 94.0% for Qwen2.5-7B-Instruct."
- On τ3-bench airline, LCS achieves the highest student Pass^4 for Qwen3.5-2B. — Pass^4 41.7% versus 30.0% for vanilla OPD (p. 7): "metrics for both students and achieves the highest student Pass^4, increasing it from 30.0% to 41.7% for Qwen3.5-2B"
- Airline-trained checkpoints transfer to τ3-bench retail without further optimization, and LCS improves Pass^1 for both students. — Pass^1 70.4% -> 78.3% (Qwen3.5-2B); 56.2% -> 69.4% (Qwen3.5-4B) (p. 9): "LCS improves all three metrics over vanilla OPD for both students.
Pass^1 increases from 70.4% to 78.3% for Qwen3.5-2B and from 56.2% to 69.4% for Qwen3.5-4B."
- Including already successful rollouts in the update degrades LCS-based reference-augmented OPD across all reported metrics for all four students. — Table 3: LCS ALFWorld Valid Unseen 85.8 failure-only versus 72.4 with successes; airline Pass^4 41.7 versus 21.7 for Qwen3.5-2B (p. 9): "including successful rollouts has mixed effects for vanilla OPD but consistently degrades LCS-based referenceaugmented OPD across all reported metrics."
- Total compute for the reported training and evaluation runs is disclosed. — approximately 4,500 A100 GPU-hours on 8 80G A100 GPUs (p. 21): "Across the reported training and evaluation runs, we estimate a computational budget
of approximately 4,500 A100 GPU-hours."

- Boundary (search pipeline): It establishes that one action-sequence similarity improves end-task success in two simulated benchmarks with three-to-four model pairs. It does not establish that the LCS score recovers latent-state compatibility, that the gain survives larger teacher pools or stochastic environments, or that the same selector helps a different learner or optimizer.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13135v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13135
- Versioned PDF: https://arxiv.org/pdf/2611.13135v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-27.xml` (SHA-256 `de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13135 (captured bytes SHA-256 `aff22ab9a8a04689a2f44591b4871114b656358c9c4461016d3cd8501ba5442f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 250

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

