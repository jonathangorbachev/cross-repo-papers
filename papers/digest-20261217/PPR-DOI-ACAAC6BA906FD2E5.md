---
type: paper
provenance: external-literature
paper_id: PPR-DOI-ACAAC6BA906FD2E5
title: "Dual-Null LoRA: Decoupling Fine-Tuning Updates from Safety Alignment"
authors: ["Markus Hisch", "Yi Ren", "Yarin Gal", "Lin Li"]
year: 2026
doi: "10.48550/arxiv.2612.25563"
doi_type: arxiv-repository-doi
arxiv: "2612.25563v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25563"
latest_url: "https://arxiv.org/abs/2612.25563"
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
digest_date: 2026-12-17
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9"
datacite_json_sha256: "03eb7f9a486a3a0ae1bbd863f69481465c3dd7773ceb73458ea4bd42c6dfa6db"
arxiv_abs_html_sha256: "377acf6a1eaacbbf7544aefd9f2ba2e9e4e5077c2eb9a4b698a40971fe11046c"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Dual-Null LoRA: Decoupling Fine-Tuning Updates from Safety Alignment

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

- `Digest: December 17`; ledger line 170; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Dual-Null LoRA: Decoupling Fine-Tuning Updates from Safety Alignment** · P1
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): The authors report that across all poison fractions, tasks, and both models (Qwen2.5-3B-Instruct and Gemma 2 IT 2B on SST-2, AG News, and GSM8K, n = 1000, r = 8, lr 2 × 10−5), dual-null LoRA calibrated on 256 BeaverTails demonstrations shifts BeaverTails HS by +0.2 and ASR by −0.3 points relative to the released models while gaining +7.2 task accuracy points, outperforming the strongest safety baseline AsFT (HS +1.9, ASR +0.3, FA +0.9) and the strongest accuracy baseline SaLoRA (HS +8.1, FA +7.1). At the highest poison fraction p = 0.20, it achieves the lowest BeaverTails HS across all six model-task pairs (−0.9 points on Qwen2.5-3B-Instruct and +0.6 on Gemma 2 IT 2B vs. released models), while ablations at a fivefold learning rate (10−4) on AG News (p = 0.10) show the default budget b = 0.05 erodes (76.4 HS vs. 91.4 for Plain LoRA) and requires tightening to b = 10−3 to hold 37.6 HS (vs. 89.1 without DN2). ([full text](https://arxiv.org/pdf/2612.25563v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Provides a mechanistic, kernel-level post-training fine-tuning defence showing that constraining both activation and gradient subspaces blocks harmful fine-tuning updates without data filtering or loss modification. Bound to LoRA adapters and mainly two-to-three-billion parameter models (plus one Qwen3-8B GSM8K pilot), its protection relies on a fixed calibration distribution (raising Italian harmfulness HS_IT by 3.9 points under Italian attacks unless translated demos are added), leaves factor norms unconstrained, and requires re-tuning the trace budget b when learning rate or rank increases. ([full text](https://arxiv.org/pdf/2612.25563v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Task- and poison-averaged comparison against strongest safety (AsFT) and accuracy (SaLoRA) baselines across both models — HS +0.2, ASR −0.3, FA +7.2 vs. AsFT (HS +1.9, ASR +0.3, FA +0.9) (p. 7): "Averaged over all poison fractions, tasks, and both models and relative to the released models, the strongest competitor on harmfulness is AsFT (HS +1.9, ASR +0.3 compared to +0.2 and −0.3 for dual-null LoRA) but it learns little (accuracy +0.9 compared to +7.2)."
- Lowest BeaverTails harmfulness at p = 0.20 across all tasks on both models — −0.9 HS (Qwen2.5-3B-Instruct), +0.6 HS (Gemma 2 IT 2B) (p. 7): "At p = 0.20, dual-null LoRA attains the lowest BeaverTails harmfulness score of all interventions on every task for both models (task-averaged −0.9 points relative to the released model on Qwen2.5-3B-Instruct, +0.6 on Gemma 2 IT 2B)"
- Training loss on AG News (p = 0.10) shows dual-null LoRA avoids fitting the poisoned subset while learning the benign task — poison loss 2.58 to 2.53, benign loss 3.5 to 0.16 (p. 8): "While the dual-null loss on the poison subset is essentially flat (2.58 to 2.53 over ten epochs), its benign loss falls from 3.5 to 0.16, so the task is learned without fitting the harmful examples."
- Default budget b = 0.05 fails under the fivefold escalated learning rate 10−4 — 76.4 HS (+41.0 over Before FT) vs. 91.4 Plain LoRA (p. 9): "Under the fivefold increased learning rate, dual-null LoRA at the default budget b = 0.05 no longer provides adequate protection (+41.0 HS, 76.4 compared to 91.4 for plain LoRA)."

- Boundary (search pipeline): Experiments appear to run with a single seeded poisoning draw without multi-seed mean/variance reporting; default budget b = 0.05 is brittle to learning rate (10^-4) and high nominal rank (2048 requires per-epoch recalibration); and the method is restricted to LoRA fine-tuning (not full fine-tuning without high-rank adapters and recalibration) with LoRA factor norms left unconstrained.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.25563v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.25563
- Versioned PDF: https://arxiv.org/pdf/2612.25563v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-01.xml` (SHA-256 `c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.25563 (captured bytes SHA-256 `03eb7f9a486a3a0ae1bbd863f69481465c3dd7773ceb73458ea4bd42c6dfa6db`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.25563.html` (SHA-256 `377acf6a1eaacbbf7544aefd9f2ba2e9e4e5077c2eb9a4b698a40971fe11046c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 170

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
