---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F4BBA93C7759CFCD
title: "Rethinking Data Selection as Distribution Matching on Semantic Manifolds"
authors: ["Peng Sun", "Yi Yang", "Mingshuo Chen", "Chunxiao Li", "Yao Zhu", "Huawen Shen", "Tianfan Fu"]
year: 2026
doi: "10.48550/arxiv.2611.08495"
doi_type: arxiv-repository-doi
arxiv: "2611.08495v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.08495"
latest_url: "https://arxiv.org/abs/2611.08495"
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
digest_date: 2026-11-09
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a"
datacite_json_sha256: "0459456a84743e17bff26484adf98dd392b20062409f8a62bdf0d4f3018b9c80"
arxiv_abs_html_sha256: "21416fec498c1741182083dde45f5db0508fc6efbd0bddf18cc1cabe17bf1aa5"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Rethinking Data Selection as Distribution Matching on Semantic Manifolds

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

- `Digest: November 9`; ledger line 297; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: November 9` paper/priority cell (verbatim): **Rethinking Data Selection as Distribution Matching on Semantic Manifolds** · P1 †
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): On Vision-Flan with LLaVA-V1.5-7B, QMAC reaches average relative performance of 104.04 at a 10% budget and 106.04 at a 15% budget against 100.00 for full-data training, the best of eleven compared selectors at both budgets, and on SmallThoughts at a 30% budget it reaches 105.03 and 103.04 on its two target models. Across the three text and reasoning datasets it beats random selection in every one of the 18 model-budget combinations and beats full data in half of them. ([full text](https://arxiv.org/pdf/2611.08495v1))
- `Digest: November 9` relevance and boundary cell (verbatim): This is a set-level, learner-agnostic selector: it matches the embedding distribution of the chosen subset to the full data plus a quality tilt, so it answers a composition question rather than the value of a datapoint for a particular learner or checkpoint. Every reported comparison is a single training run with no seed, repeat or interval, and the per-dataset Optuna search has no stated objective or validation split, so the margins over full data are not yet replicated evidence. ([full text](https://arxiv.org/pdf/2611.08495v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- On Vision-Flan with LLaVA-V1.5-7B as the target model, QMAC reaches an average relative performance of 104.04 at a 10% budget and 106.04 at 15%, above Full Data's 100.00. — ARP 104.04 (10% budget) and 106.04 (15% budget) on 12 benchmarks, against 100.00 for Full Data; best among all compared selectors at both budgets (p. 6): "When the budget increases to 10% and 15%, QMAC reaches ARP of 104.04 and 106.04, respectively, outperforming all data selection baselines and even surpassing Full Data."
- On the mathematical reasoning dataset SmallThoughts, QMAC reaches an average relative performance of 105.03 and 103.04 at a 30% budget on the two target models. — ARP 105.03 and 103.04 at the 30% budget (Qwen2.5-Math-1.5B and Qwen2.5-Math-7B) (p. 7): "On the more challenging mathematical reasoning dataset SmallThoughts, QMAC achieves ARP of 105.03 and 103.04 at the 30% budget on the two target models, respectively."
- Across the three text and reasoning datasets, QMAC beats random selection in every model and budget combination and beats Full Data in half of them. — three datasets, six target models, three budgets; QMAC above Random Selection throughout and above Full Data in half of the 18 model-budget combinations (p. 7): "Across the three datasets, six target models, and three budgets, QMAC consistently outperforms Random Selection and surpasses Full Data in half of the model and budget combinations."
- The distribution term and the quality term are complementary: QMAC's combined variant is best at every budget, while quality-only wins at the smallest budget and distribution-only overtakes it as the budget grows. — TOT (quality + CFD) best at 5%, 10% and 15% on Vision-Flan with LLaVA-V1.5-7B; QUA better at 5%, CFD better from 10% onward (p. 9): "TOT achieves the best performance under all budgets. This shows that the quality constraint and the distribution constraint are complementary"
- The selection is robust to embedding-model scale: all three Qwen3-Embedding sizes beat random selection at all budgets, and the 8B model is best at the two larger budgets. — 0.6B, 4B and 8B embedding variants all above Random Selection on OpenHermes with Qwen2.5-3B; 8B best at the 20% and 30% budgets (p. 9): "all embedding models substantially outperform Random Selection under all budgets, indicating that QMAC is robust to the scale of the embedding model. Overall, larger embedding models tend to yield better performance, and the 8B model achieves the best results at the 20% and 30% budgets."
- The paper's scope spans four data types, eight target models and 44 benchmarks. — 4 data types (image-text instruction, text instruction, image-text reasoning, text reasoning), 8 target models, 44 benchmarks (p. 1): "We systematically evaluate QMAC on 4 data types, 8 target models, and 44 benchmarks."

- Boundary (search pipeline): It does not establish that distribution matching beats per-datapoint value or gradient-based selection under a matched selection budget, since only Vision-Flan has non-trivial baselines and none of them is gradient-based. It also does not establish that the gains replicate: no seed, repeat or interval is reported, the tuning objective is unstated, and the 5% budget is not the best result in its own table.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.08495v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.08495
- Versioned PDF: https://arxiv.org/pdf/2611.08495v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-12.xml` (SHA-256 `d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08495 (captured bytes SHA-256 `0459456a84743e17bff26484adf98dd392b20062409f8a62bdf0d4f3018b9c80`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 297

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

