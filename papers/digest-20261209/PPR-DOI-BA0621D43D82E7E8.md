---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BA0621D43D82E7E8
title: "A Randomized Framework for Validating Benchmark Contamination Claims"
authors: ["Amine Lbath", "Massih-Reza Amini"]
year: 2026
doi: "10.48550/arxiv.2612.13256"
doi_type: arxiv-repository-doi
arxiv: "2612.13256v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.13256"
latest_url: "https://arxiv.org/abs/2612.13256"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-09
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc"
datacite_json_sha256: "6679011c2aa29207c151c85c81b387d03a7904ddd49f70a872cd97bd84a681c4"
arxiv_abs_html_sha256: "95d5da1a3d3da9b1cb6c35d5e329977304618953b9d174fae091de808c5e7443"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# A Randomized Framework for Validating Benchmark Contamination Claims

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

- `Digest: December 9`; ledger line 251; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **A Randomized Framework for Validating Benchmark Contamination Claims** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Using the TRACE complementary-sibling randomization across five open base models on 366 GSM8K and 600 MMLU-Pro items, the authors report that standard-dose exposure increases retention and inflates GSM8K greedy accuracy by +10.4 [+6.1, +14.6] points on SmolLM3-3B (rising to +18.0 [+16.2, +19.8] at 64 exposures) and 8-sample GSM8K accuracy by +3.0 [+2.4, +3.6] points on Qwen3-4B, whereas pooled low-dose on-policy rehearsal across nine sibling pairs (Qwen3-4B, SmolLM3-3B, Granite-4.1-8B) yields +4.3 [+3.1, +5.6] (x10^-3) GSM8K retention with +0.4 [-0.7, +1.5] greedy and -0.2 [-0.8, +0.4] 8-sample inflation. Against randomized ground truth on 80-item benchmarks, Min-K% reports +3.1 [+2.1, +4.1] (SmolLM3-3B) and +1.6 [+1.1, +2.2] (Qwen3-4B) points of false inflation at zero added exposure, while corrected GSM-Plus twin gaps recover only (1 - rho) * tau of true inflation because 0.38 [0.13, 0.66] of SmolLM3-3B's original-item gain transfers to numeric twins. ([full text](https://arxiv.org/pdf/2612.13256v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Directly informs contamination auditing and post-training evaluation by proving via a randomized sibling control that item retention (including 0.96 [0.95, 0.97] likelihood-loss transfer to fresh re-instantiations) does not establish score inflation and that rewriting gaps are lower bounds. Scope is bounded to single-epoch rank-32 LoRA fine-tuning on five pretrained models across two benchmarks (GSM8K and MMLU-Pro), with only two models passing the held-out damage check at standard dose (three seeds each) and four models failing under standard web replay (1–2 seeds). ([full text](https://arxiv.org/pdf/2612.13256v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- SmolLM3-3B standard-dose exposure inflates GSM8K greedy accuracy by +10.4 points overall and +18.0 points at 64 exposures while preserving held-out accuracy. — +10.4 [+6.1, +14.6] pts overall; +18.0 [+16.2, +19.8] pts at 64 exposures (p. 3): "SmolLM3-3B keeps its held-out accuracy and gains +10.4 [+6.1, +14.6] points on its exposed GSM8K items, rising to +18.0 [+16.2, +19.8] at 64 exposures, and +6.4 [−1.4, +14.2] on MMLU-Pro."
- At low dose pooled across nine sibling pairs in three models, GSM8K and MMLU-Pro inflation is indistinguishable from zero despite measurable retention. — +0.4 [−0.7, +1.5] (greedy), −0.2 [−0.8, +0.4] (8-sample), +0.5 [−0.4, +1.3] (MMLU-Pro) (p. 3): "Pooled over nine sibling pairs in three models, GSM8K inflation is +0.4 [−0.7, +1.5] (greedy) and −0.2 [−0.8, +0.4] (eight samples), and MMLU-Pro inflation is +0.5 [−0.4, +1.3]."
- Min-K% reports positive inflation on benchmarks with zero added exposure for both SmolLM3 and Qwen3 at standard dose. — +3.1 [+2.1, +4.1] pts (SmolLM3); +1.6 [+1.1, +2.2] pts (Qwen3) (p. 4): "On a benchmark with no added exposure, Min-K% reports +3.1 [+2.1, +4.1] points of inflation for SmolLM3 at standard dose and +1.6 [+1.1, +2.2] for Qwen3 at standard dose."
- Exposure lowers loss on fresh numerically re-instantiated items by 0.96 of the drop on the public form, invalidating fresh forms as non-members for likelihood audits. — 0.96 [0.95, 0.97] loss-drop transfer ratio (p. 4): "For likelihood, the transfer is almost complete, as exposure lowers the loss of the fresh form by 0.96 [0.95, 0.97] of the drop on the public form."

- Boundary (search pipeline): Only two of five tested base models survive the held-out accuracy damage check at standard dose (requiring different replay mixtures for SmolLM3-3B vs. Qwen3-4B), and failed pairs run at only 1–2 seeds. Retention is evaluated solely via variant log-probability differences rather than internal weight/activation probes, and standard-dose experiments inject up to 64 exposures in a single LoRA epoch, which may not reflect lower-frequency pretraining repetition schedules.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.13256v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.13256
- Versioned PDF: https://arxiv.org/pdf/2612.13256v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-02.xml` (SHA-256 `d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.13256 (captured bytes SHA-256 `6679011c2aa29207c151c85c81b387d03a7904ddd49f70a872cd97bd84a681c4`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.13256.html` (SHA-256 `95d5da1a3d3da9b1cb6c35d5e329977304618953b9d174fae091de808c5e7443`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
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
