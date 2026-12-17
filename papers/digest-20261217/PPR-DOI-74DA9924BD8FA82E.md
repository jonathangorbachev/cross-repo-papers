---
type: paper
provenance: external-literature
paper_id: PPR-DOI-74DA9924BD8FA82E
title: "CulTURLU: Learning Turkish Culture, Keeping General Skills"
authors: ["Himmet Toprak Kesgin", "Mehmet Fatih Amasyali"]
year: 2026
doi: "10.48550/arxiv.2612.25428"
doi_type: arxiv-repository-doi
arxiv: "2612.25428v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25428"
latest_url: "https://arxiv.org/abs/2612.25428"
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
digest_date: 2026-12-17
digest_section: "Mid-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9"
datacite_json_sha256: "8f349c373537463e327f0456432936b6fe7537f349f152ca82504070ee0c7465"
arxiv_abs_html_sha256: "8b7a37bccf666ed4c5cbe5725cb41d649d264f47abfc4e9bdd7fceecda4b6301"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# CulTURLU: Learning Turkish Culture, Keeping General Skills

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

- `Digest: December 17`; ledger line 124; section: Mid-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **CulTURLU: Learning Turkish Culture, Keeping General Skills** · P2
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): On the 1,000-question 5-shot CulTURLU-Bench, CulTURLU models improve accuracy over off-the-shelf instruction-tuned Gemma models from 0.528 to 0.653 on Gemma 3 4B, 0.497 (0.498 in abstract) to 0.588 on Gemma 4 E2B, and 0.365 to 0.445 on Gemma 3 1B, with Gemini 3.1 Pro audits finding a 0–1% error rate in source-based generation. Because Gemma 3 12B (0.752) and Gemma 4 31B (0.798) underperform the 4B student (0.906) on an internal 1,000-question development set, the authors apply on-policy distillation only to mathematics (4B) and instruction following (E2B, using Gemma 4 E2B instruction model) and report in the abstract that mathematics and instruction following were largely restored. ([full text](https://arxiv.org/pdf/2612.25428v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Relevant to mid-training and post-training for low-resource cultural adaptation because it shows culture-weighted CPT+SFT can outperform larger off-the-shelf instruction models on an internal 1,000-question dev set (0.906 vs. 0.752 and 0.798), motivating task-selective on-policy distillation alongside GRPO with language gating and unnormalized group advantages. Bounded to Turkish on Gemma 1B–4B and by the omission of pages 9–11 from the excerpt, leaving exact math, instruction-following, and ablation numbers unverified here. ([full text](https://arxiv.org/pdf/2612.25428v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- 5-shot accuracy gains on the 1,000-question CulTURLU-Bench across 1B, 2B-effective, and 4B Gemma models — 4B: 0.528->0.653; E2B: 0.498 (Table 1: 0.497)->0.588; 1B: 0.365->0.445 (p. 1): "Accuracy on CulTURLU-Bench, a 1,000-question Turkish culture test, rose from 0.528 to 0.653 for the 4-billion-parameter model, from 0.498 to 0.588 for the 2-billion-effective-parameter model, and from 0.365 to 0.445 for the 1-billion model"
- Source-grounded data generation error rate measured on 100 examples per subset using Gemini 3.1 Pro — 0–1% error rate (100 examples/subset) (p. 6): "Finally, 100 examples from each subset were verified using Gemini 3.1 Pro along with the full source text. The error rate in source-based new generation was found to be 0–1%."
- Training mixture ratios combining cultural data with English and general Turkish retention data — 65% culture, 23% English, 12% general Turkish (~17B tokens) (p. 7): "Culture buckets make up 65% of the mixture: raw culture text (25%), culture Q&As and multiple-choice questions (25%), and the same raw text wrapped in instructions (15%). The remaining portion is allocated to English (23%) and general Turkish (12%) data"
- Larger teacher models scoring below the 4B culturally adapted student on the internal 1,000-question development set — Teachers 0.752 (12B) and 0.798 (31B) vs. 4B student 0.906 (p. 8): "On an internal 1,000-question development set used for intermediate decisions, the Gemma 3 12B and Gemma 4 31B instruction models score below the 4B student (0.752 and 0.798 vs. 0.906)."

- Boundary (search pipeline): Pages 9–11 (Sections 4–5 covering quantitative math/instruction-following/general-skill recovery tables, per-scale recipe comparisons, and GRPO reward-hacking results) are omitted from the provided excerpt; CulTURLU-Corpus and CulTURLU-Bench rely on Gemini-generated and judge-verified text; 1B used a different earlier training pipeline than E2B/4B; and Table 1 reports baseline Gemma 4 E2B as 0.497 whereas the abstract reports 0.498.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.25428v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.25428
- Versioned PDF: https://arxiv.org/pdf/2612.25428v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-01.xml` (SHA-256 `c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.25428 (captured bytes SHA-256 `8f349c373537463e327f0456432936b6fe7537f349f152ca82504070ee0c7465`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.25428.html` (SHA-256 `8b7a37bccf666ed4c5cbe5725cb41d649d264f47abfc4e9bdd7fceecda4b6301`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 124

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
