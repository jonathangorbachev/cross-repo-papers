---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C62A5143D6D0C50B
title: "Knowing Without Saying: How Contextual Evidence Survives but Fails to Surface in Transformers"
authors: ["Ruochen Jin", "Tianyu Pang", "Chenxi Lin", "Lei Hsiung", "Jun Jie Ou Yang", "Tao Wen", "Yujun Yan", "Yaoqing Yang"]
year: 2026
doi: "10.48550/arxiv.2612.00761"
doi_type: arxiv-repository-doi
arxiv: "2612.00761v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.00761"
latest_url: "https://arxiv.org/abs/2612.00761"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b"
datacite_json_sha256: "1b2070569bb381b06f3d8bf7b6b02c81c28c8df2c9ca56387f21fcbe0b31211e"
arxiv_abs_html_sha256: "996f1a5c8a75b8e7167e3d99a0d76d5d80748360f1639d12c514dd150d047d16"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Knowing Without Saying: How Contextual Evidence Survives but Fails to Surface in Transformers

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

- `Digest: November 30–December 3`; ledger line 330; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Knowing Without Saying: How Contextual Evidence Survives but Fails to Surface in Transformers** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Across 9 model–dataset cells (Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, and Qwen-2.5-7B-Instruct on HotpotQA, 2WikiMultihopQA, and MuSiQue), the authors report that recollapse cases (n = 397) track flip cases (n = 479) through ~60% depth before diverging in the final ~40% of layers to reach -0.85 vs. +0.97 mean P(b) - P(a), while a linear probe's knowledge direction V is no more aligned with the unembedding output direction D than random (\|cos(V, D)\| = 0.0088 vs. 0.0128 random baseline, z = -0.41 across 361 pairs). Suppressing prior-restoring residual updates along V yields 0.0% answer-flip rate across all λ (6.4% behavioral rescue at λ=1.0), whereas D-only suppression across 360 collapse cases achieves 52.7% sign-flip and 15.3% rescue at λ=1.0, rising to 96.9% P(b) > P(a), 88.2% sign-flip, and 46.4% rescue at λ=2.0. ([full text](https://arxiv.org/pdf/2612.00761v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Challenges the assumption in mechanistic interpretability and knowledge-conflict mitigation that linear-probe directions or logit-lens readouts directly index the causal pathway governing generation, showing contextual evidence can survive mid-layers before late-layer prior restoration. Conditional suppression requires knowing a and b, causes off-target corruption at λ=2.0 (17.5% pooled and 24.3% macro correct-to-incorrect flips on 166 clean prompts; 37.2% s+ preservation), and leaves two small-n MuSiQue cells (two held-out cases per group) unseparated while Section 8 (two further benchmarks, long-form answers, and a 27B model) is omitted from the excerpt. ([full text](https://arxiv.org/pdf/2612.00761v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Flip (F) and recollapse (C) logit-lens trajectories remain indistinguishable through ~60% depth before diverging to +0.97 and -0.85 by the final layer. — +0.97 vs. −0.85 at final layer (n: F = 479, C = 397) (p. 4): "The two groups remain statistically indistinguishable through approximately the first 60% of normalized depth (horizontal arrow), then separate sharply: by the final layer, F reaches +0.97 while C reaches −0.85."
- Observed |cos(V, D)| across 361 collapse pairs is within 0.5 standard deviations of random unit vectors. — 0.0088 vs. 0.0128 (z = −0.41) (p. 7): "The mean observed alignment is 0.0088; the random baseline has mean 0.0128 and standard deviation 0.0097."
- Conditional residual suppression at λ=1.0 across 360 collapse cases yields 0% answer flips for V-only versus 52.7% for D-only and 52.8% for V+D. — V-only: 0% flip (6.4% rescue); D-only: 52.7% flip; V+D: 52.8% flip (p. 8): "Suppressing along V produces an answer-flip rate of 0% across every case. Its behavioral rescue rate is 6.4%. Intervention along D produces an answer-flip rate of 52.7%. Suppressing along both V and D yields 52.8%, only 0.1 percentage points above D-only."
- Strong D-only suppression causes substantial off-target corruption on unrelated clean prompts. — 17.5% (24.3% macro) flips at λ=2; 42.2% (52.0% macro) at λ=3 (p. 9): "On 166 matched held-out clean prompts across 13 cells, suppression turns 17.5% of correct answers incorrect at λ=2 and 42.2% at λ=3 (macro over cells: 24.3% and 52.0%)."

- Boundary (search pipeline): Requires oracle knowledge of both prior answer a and evidence answer b to construct D; MuSiQue cells have very small collapse sample sizes (e.g., 2–9 cases per model); long-form QA rescue remains brittle or zero in some cells (0% for Qwen/MuSiQue and Qwen/ConflictQA) and every-position suppression reduces Llama sentiment consistency by 50 points relative to the evidence baseline (41.7% vs. 91.7%); full-response consistency lags final-answer rescue even in selected long-form cells (0.0% to 75.0%).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.00761v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.00761
- Versioned PDF: https://arxiv.org/pdf/2612.00761v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-17.xml` (SHA-256 `72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.00761 (captured bytes SHA-256 `1b2070569bb381b06f3d8bf7b6b02c81c28c8df2c9ca56387f21fcbe0b31211e`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.00761.html` (SHA-256 `996f1a5c8a75b8e7167e3d99a0d76d5d80748360f1639d12c514dd150d047d16`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 330

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
