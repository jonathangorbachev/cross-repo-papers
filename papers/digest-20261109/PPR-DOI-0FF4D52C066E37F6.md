---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0FF4D52C066E37F6
title: "Dominant-Layer ZO: A Single Layer Dominates Zeroth-Order Fine-Tuning of LLMs"
authors: ["Wanhao Yu", "Ziyan Wang", "Zheng Wang", "Abeer Matar Almalky", "Yihang Zuo", "Shuteng Niu", "Sen Lin", "Adnan Siraj Rakin", "Deliang Fan", "Li Yang"]
year: 2026
doi: "10.48550/arxiv.2606.05516"
doi_type: arxiv-repository-doi
arxiv: "2606.05516v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.05516"
latest_url: "https://arxiv.org/abs/2606.05516"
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
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803"
datacite_json_sha256: "7b896076e62b8274321cf88758cd267f4b0ad4aaae4b9208b30d3b08d6452042"
arxiv_abs_html_sha256: "5d1864432b9006ec179f6f0e1e04fec1a12e0ea288e963e71fbad4d9523ef4f4"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Dominant-Layer ZO: A Single Layer Dominates Zeroth-Order Fine-Tuning of LLMs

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

- `Digest: November 9`; ledger line 347; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Dominant-Layer ZO: A Single Layer Dominates Zeroth-Order Fine-Tuning of LLMs** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): Across multiple LLM families and downstream tasks, fine-tuning only the single decoding layer identified by an inference-only analysis of activation outliers is reported to match or exceed full-model zeroth-order fine-tuning, and on LLaMA2-7B and Qwen3-8B across nine benchmarks it improves average performance over full-model MeZO and LoRA-based ZO fine-tuning with up to 4.52× training speedup. The paper attributes the effect to that layer's high perturbation sensitivity and early placement in the residual stream, which let perturbation-induced effects propagate and accumulate through the remaining decoding layers. ([abstract](https://arxiv.org/abs/2606.05516))
- `Digest: November 9` relevance and boundary cell (verbatim): Shows that zeroth-order adaptation concentrates in one layer that can be identified before training from activation statistics, a concrete case of an internal measurement predicting where learning will occur, which is the mechanism-versus-outcome question 9D's interpretability work asks. Abstract-only: the claim covers ZO fine-tuning on two model families and nine benchmarks, so it does not establish that the same locus or predictor holds for full-gradient training, other objectives or a different learner state. ([abstract](https://arxiv.org/abs/2606.05516))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2606.05516
- Versioned PDF: https://arxiv.org/pdf/2606.05516v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-05.xml` (SHA-256 `1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.05516 (captured bytes SHA-256 `7b896076e62b8274321cf88758cd267f4b0ad4aaae4b9208b30d3b08d6452042`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 347

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

