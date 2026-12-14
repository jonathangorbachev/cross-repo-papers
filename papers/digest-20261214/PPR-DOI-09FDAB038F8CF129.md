---
type: paper
provenance: external-literature
paper_id: PPR-DOI-09FDAB038F8CF129
title: "MinCPSD: Distillation of a Black-Box Model into a Thinking Model with Minimal Contrastive On-Policy Self-Distillation"
authors: ["Jiahui Li", "Chenxu Zhang", "Jin Lu", "Fei Dou"]
year: 2026
doi: "10.48550/arxiv.2612.17933"
doi_type: arxiv-repository-doi
arxiv: "2612.17933v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17933"
latest_url: "https://arxiv.org/abs/2612.17933"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-14
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1"
datacite_json_sha256: "78cabaf8b1176724d034d6fdeacb0ff03893d69df792116dedef2fc3ad604782"
arxiv_abs_html_sha256: "ca00e0412cba43abcd46c3b9b4c7bbb4163770a727629e9abb0ef87bd382d02c"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# MinCPSD: Distillation of a Black-Box Model into a Thinking Model with Minimal Contrastive On-Policy Self-Distillation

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

- `Digest: December 14`; ledger line 123; section: Post-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **MinCPSD: Distillation of a Black-Box Model into a Thinking Model with Minimal Contrastive On-Policy Self-Distillation** · P2
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): On 41 AIME 2024–2026 and HMMT 2025 problems failed 4/4 times by thinking-enabled Qwen3-4B, one round of MinCPSD with GPT-6 Luna diagnosis lifts hard pass@4 from 2/41 to 13/41 on Qwen3-4B (retaining 101/109 solved problems, vs. 3/41 and 2/109 for SFT and 5/41 for clipped OPSD) and from 6/41 to 14/41 on Qwen3-8B (improving 104/109 to 106/109, vs. 11/41 for OPSD), while three rounds peak at 17/41 (41.5%, round 3) on Qwen3-4B and 20/41 (48.8%, round 2; 15 in round 3) on Qwen3-8B. Across 600 Qwen3-4B source rollouts, omitting placebo calibration causes 39.7% (238/600) context hallucinations and 7/41 hard pass@4 (vs. 0.2% and 13/41 with MinCPSD), and on LiveCodeBench v6 MinCPSD leads in three of four settings (reaching 20/79 on Qwen3-8B v6 variants) while trailing Purified OPSD on 8B v1–v5 (10/79 vs. 13/79). ([full text](https://arxiv.org/pdf/2612.17933v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Directly addresses post-training distillation of frontier black-box reasoning models into thinking-enabled students by showing that localized trajectory notes avoid SFT chain-of-thought collapse while same-problem placebo calibration suppresses note-referencing hallucination in smaller models. Sharp boundary: trained once per method (single seed) on Qwen3-4B/8B with one closed teacher (GPT-6 Luna), relying on teacher-rewritten variants of failed test items for math and v6-variant code while slipping on disjoint 8B LiveCodeBench v1–v5 transfer (12.7% vs. 15.2% base), with middle pages 9–12 omitted from the provided text. ([full text](https://arxiv.org/pdf/2612.17933v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- One-round MinCPSD hard-math pass@4 on Qwen3-4B vs. SFT and OPSD — 13/41 (31.7%) vs. 2/41 Base, 3/41 SFT, 5/41 OPSD (p. 7): "On the 41 hard math problems, MinCPSD raises Qwen3-4B from 2/41 (4.9%, both via forced answering) to 13/41 (31.7%), improving across all four math columns in Table 1 (HMMT’25 pooled), vs. 3/41 (7.3%) for SFT and 5/41 for OPSD."
- One-round MinCPSD hard-math pass@4 and retention on Qwen3-8B — 14/41 (34.1%) hard and 106/109 (97.2%) retained vs. 11/41 and 105/109 OPSD (p. 7): "With Qwen3-8B, MinCPSD improves both splits (6/41 → 14/41, 34.1%; 104/109 → 106/109, 97.2%), ahead of OPSD (11/41, 105/109), while SFT collapses."
- Three-round MinCPSD progression on the 41 hard math problems — 17/41 (41.5%) for 4B and 20/41 (48.8%) peak for 8B (p. 7): "On the 41 hard problems, Qwen3-4B solves 13, 11, and 17 (41.5%) across rounds 1–3 (vs. 2 base), and Qwen3-8B solves 14, 20 (48.8%), and 15 (vs. 6 base), fluctuating under single-seed updates and shrinking variant sets."
- Placebo calibration ablation on Qwen3-4B math pass@4 and context hallucinations — 7/41 hard and 39.7% (238/600) hallucinations without placebo vs. 13/41 and 0.2% with MinCPSD (p. 15): "for Qwen3-4B, uncalibrated short guidance solves 7/41 hard problems (9/58 variants; 100/109 retained), but the smaller model still mimics note-referencing cues in 39.7% of rollouts (238/600) and hits the token limit in 23.7%"

- Boundary (search pipeline): Each method is trained once (single seed), using only LoRA rank 32 on Qwen3-4B/8B and one teacher (GPT-6 Luna); math and v6-variant code runs train on teacher-rewritten variants of failed test items, while unseen-problem code transfer on 8B (v1–v5) drops below base (12.7% vs. 15.2%) and trails Purified OPSD (16.5%); pages 9–12 are omitted from the provided text.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17933v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17933
- Versioned PDF: https://arxiv.org/pdf/2612.17933v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-01.xml` (SHA-256 `1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17933 (captured bytes SHA-256 `78cabaf8b1176724d034d6fdeacb0ff03893d69df792116dedef2fc3ad604782`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.17933.html` (SHA-256 `ca00e0412cba43abcd46c3b9b4c7bbb4163770a727629e9abb0ef87bd382d02c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 123

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
