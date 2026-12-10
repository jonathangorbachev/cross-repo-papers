---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BF274BACFA2F3708
title: "Judging chains of thought before they end"
authors: ["Akshay Balsubramani"]
year: 2026
doi: "10.48550/arxiv.2612.06454"
doi_type: arxiv-repository-doi
arxiv: "2612.06454v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06454"
latest_url: "https://arxiv.org/abs/2612.06454"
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
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-07
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8"
datacite_json_sha256: "6a07122eae5399779c36510d17eefaaf69a61770ec40f329f80a278185b98cbc"
arxiv_abs_html_sha256: "8189a7b1991ff84d561de8d976bf5174036b38102725456fa5e804b562ddfb6e"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Judging chains of thought before they end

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

- `Digest: December 7`; ledger line 189; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Judging chains of thought before they end** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): Formalizing a process-reward model's cumulative log-odds as Wald's sequential test (expected length log((1 − δ)/δ)/K + O(1)), the paper evaluates four public PRMs on 6,400 1.5B Qwen2.5 chains and finds raw scores are overconfident (two 7B families stop in 1.42 and 2.35 steps at δ = 0.05 with 0.664 and 0.682 verdict accuracy) and early stopping under the two Skywork scorers certifies outcomes rather than immediate answers (0.153 and 0.248 greedy accuracy at the stop vs. 0.487 at natural end), while on the 350-problem 1.5B/7B GSM8K/MATH panel under held-out recalibration at δ = 0.2 a three-step probe loses to an unprobed random order at equal spend across B/N = 4 to 12. In 1.5B GRPO fine-tuning, per-step telescoping rewards reduce to outcome plus terminal-confidence bonus: greedy accuracy reaches 0.791 under dense log-odds vs. 0.766 under outcome reward alone (margin covering zero in every seed), while lengthening chains from 227 to 278 tokens (vs. 184 for outcome) and raising terminal training-scorer score to 0.67 vs. 0.46. ([full text](https://arxiv.org/pdf/2612.06454v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Establishes sharp theoretical and empirical baselines for test-time compute allocation and RLVR reward shaping: proves when potential-difference dense rewards telescope into terminal-confidence gaming, why raw PRMs fail sequential stopping guarantees, and why difficulty metering requires a binding-budget slack check against an unprobed random order. Sharp boundary: empirical evidence is restricted to open 1.5–7B models on GSM8K and MATH (metering on one PRM and workload; GRPO on one 1.5B generator), leaving the predicted −2 small-gap scaling slope, 70B-plus models, and unsolvable problem fractions untested. ([full text](https://arxiv.org/pdf/2612.06454v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Two public 7B PRMs are overconfident on raw scores, halting chains in 1.4 to 2.3 steps with verdict accuracy only 0.08 to 0.10 above majority class. — 1.4 and 2.3 mean steps; +0.08 and +0.10 verdict accuracy over majority class (p. 5): "On raw scores at δ = 0.05 their chains stop after 1.4 and 2.3 steps on average. Their verdict accuracy sits 0.08 and 0.10 above the majority class"
- Halting at the stop certifies the final chain outcome rather than providing an accurate immediate answer if forced to answer early. — 0.153 (Skywork 1.5B) and 0.248 (Skywork 7B) at stop vs. 0.487 at natural end (p. 4): "The answer at the stop is right on 0.153 of the chains under the smaller scorer and on 0.248 under the larger, against 0.487 for the chain’s own answer at its natural end."
- Under held-out recalibration at δ = 0.2 with full committed chains charged, a 3-step probe allocator loses to an unprobed random order at equal spend across all binding budgets B/N = 4 to 12. — Probed LedgerAlloc < unprobed random order across B/N = 4 to 12 (p. 8): "There the order metered by a three-step probe loses at equal total spend to an unprobed random order at every budget tested, B/N = 4 to 12, all of which bind, with intervals excluding zero"
- In 1.5B GRPO training, dense per-step rewards show no resolved greedy accuracy advantage over outcome reward alone across seeds. — 0.791 (dense) vs. 0.766 (outcome); margin covers zero in every seed (p. 8): "Greedy accuracy rises from 0.659 to 0.791 under the dense reward and to 0.766 under the outcome reward alone. The dense arm’s margin over the outcome arm covers zero in every seed."

- Boundary (search pipeline): Real-chain evaluations are restricted to 1.5B and 7B Qwen2.5 models on GSM8K and MATH, with high censoring rates (84%–91% at δ = 0.05 after recalibration); under recalibration at δ = 0.05, wrong-boundary error among stopped decided chains still exceeds δ across all four scorers (0.059–0.090); and when charged for committed chains, simpler fixed-length or running-minimum rules match or beat the sequential stop while metering fails to beat an unprobed random order.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.06454v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.06454
- Versioned PDF: https://arxiv.org/pdf/2612.06454v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-01.xml` (SHA-256 `add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06454 (captured bytes SHA-256 `6a07122eae5399779c36510d17eefaaf69a61770ec40f329f80a278185b98cbc`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.06454.html` (SHA-256 `8189a7b1991ff84d561de8d976bf5174036b38102725456fa5e804b562ddfb6e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 189

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
