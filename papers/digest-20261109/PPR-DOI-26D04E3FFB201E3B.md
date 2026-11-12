---
type: paper
provenance: external-literature
paper_id: PPR-DOI-26D04E3FFB201E3B
title: "Failure Profiling and Reachable Trajectory Selection for Reasoning Distillation"
authors: ["Yijun Zhu", "Jianxin Wang", "Chengchao Shen"]
year: 2026
doi: "10.48550/arxiv.2611.09042"
doi_type: arxiv-repository-doi
arxiv: "2611.09042v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09042"
latest_url: "https://arxiv.org/abs/2611.09042"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-11-09
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341"
datacite_json_sha256: "c9f9fb9967c70843727d960b90789fb53e7a88a0f4ff8ccd156e4911f7fa5bff"
arxiv_abs_html_sha256: "d06ee212bf1f43fae8f59ecdde0bea4fc952da776989f9d5c6d4f3b73731abc4"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Failure Profiling and Reachable Trajectory Selection for Reasoning Distillation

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

- `Digest: November 9`; ledger line 301; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Failure Profiling and Reachable Trajectory Selection for Reasoning Distillation** · P1
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): At 88.90K constructed examples FPRT averages 79.7% on Llama-3.1-8B and 80.6% on DeepSeek-Math-7B, 2.4% and 1.8% above LEMMA, and on the 62.74K first-pass set BPR selection reaches 79.0% against 76.6% for random-one-correct on Llama. ([full text](https://arxiv.org/pdf/2611.09042v1))
- `Digest: November 9` relevance and boundary cell (verbatim): It is a direct, retraining-verified comparator for learner-conditional data selection with a random-selection control at the same candidate pool; it does not price its sampling cost or show transfer to a second learner. ([full text](https://arxiv.org/pdf/2611.09042v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The method has the highest five-benchmark average on both backbones at 88.90K examples, above LEMMA. — 79.7% and 80.6%; +2.4% and +1.8% over LEMMA (p. 7): "Our method attains the highest average on both backbones, 79.7% on Llama-3.1-8B
and 80.6% on DeepSeek-Math-7B, exceeding the strongest comparison method, LEMMA, by 2.4%
and 1.8%, respectively."
- At the same candidate pools, BPR selection beats Random-one-correct selection on both backbones. — 76.6% vs 79.0% (Llama); 79.0% vs 80.0% (DeepSeek) (p. 8): "It achieves 76.6%
and 79.0%, compared with BPR’s 79.0% and 80.0% on Llama and DeepSeek, respectively."
- Replacing behavioural profiling with a single uniform prompt is the largest ablation drop. — 79.0% to 72.9% average; GSM8K drop 8.0% (p. 8): "Replacing profiling with a
uniform prompt causes the largest single drop, from 79.0% to 72.9% on average, with the largest
benchmark-specific drop on GSM8K (8.0%)."
- The method trails LEMMA on MATH on both backbones. — -2.6% on Llama, -1.8% on DeepSeek (p. 8): "On MATH, our method trails LEMMA by 2.6% on Llama-3.1-8B and 1.8%
on DeepSeek-Math-7B, while ranking second on both backbones."
- The full construction pipeline beats direct teacher-trace SFT on both backbones. — +3.1% on Llama, +1.9% on DeepSeek (p. 8): "Our pipeline outperforms this control by 3.1% on Llama and 1.9% on
DeepSeek, evaluating the full supervision-construction pipeline."
- The 88.90K rows report three-seed means with a sample standard deviation. — three SFT seeds (p. 7): "The 88.90K Ours rows report mean ± sample standard deviation
across three SFT seeds."

- Boundary (search pipeline): Does not establish that the reachability score predicts value for a different learner, task or teacher, and does not separate the effect of candidate construction from candidate selection in the headline comparisons. It measures accuracy on five mathematics benchmarks only, so nothing follows about other capabilities or about retention after further training.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.09042v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.09042
- Versioned PDF: https://arxiv.org/pdf/2611.09042v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-15.xml` (SHA-256 `12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09042 (captured bytes SHA-256 `c9f9fb9967c70843727d960b90789fb53e7a88a0f4ff8ccd156e4911f7fa5bff`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 301

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

