---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A1ADEC833939CB9E
title: "Break the Loop with Good Attention: Visual-Attention-Based Probes in GRPO Rewards to Mitigate Repetition Collapse"
authors: ["Isabella Shapland", "Hardy Chen", "Cihang Xie", "Yuyin Zhou"]
year: 2026
doi: "10.48550/arxiv.2612.06666"
doi_type: arxiv-repository-doi
arxiv: "2612.06666v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06666"
latest_url: "https://arxiv.org/abs/2612.06666"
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
categories: ["cs.CL", "cs.CV", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-07
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8"
datacite_json_sha256: "bb49d98b387fdd02706557a608c0c26e2a34ed0fa5854dc4e5f2cf209deb7610"
arxiv_abs_html_sha256: "1d35f034935596cd40618468b009bc58d8cc4f1bca32291520bf18ef876cad8c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Break the Loop with Good Attention: Visual-Attention-Based Probes in GRPO Rewards to Mitigate Repetition Collapse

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

- `Digest: December 7`; ledger line 198; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Break the Loop with Good Attention: Visual-Attention-Based Probes in GRPO Rewards to Mitigate Repetition Collapse** · P2
- `Digest: December 7` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: December 7` finding cell (verbatim): FT-GRPO adds a frozen visual-attention probe into GRPO only as an order-preserving advantage perturbation within task-reward ties, avoiding direct reward shaping toward misreads and requiring no new grounding annotations. On Qwen3-VL-8B-Thinking, it raises in-domain accuracy by 3.4 points and the seven-benchmark OOD mean by 2.4 points while cutting 4-gram repetition and truncation by roughly one third, whereas a length control loses 20.9 in-domain points and random or repetition controls fail to reproduce the joint gain. ([abstract](https://arxiv.org/abs/2612.06666))
- `Digest: December 7` relevance and boundary cell (verbatim): Relevant to post-training RL and mechanistic diagnostics, connecting repetition collapse in reasoning VLMs to image-to-text attention drift and isolating a tie-only probe reward. Abstract-only: omits the probe's layer-head architecture and training data, the seven OOD benchmark names, absolute baseline scores, and seed counts. ([abstract](https://arxiv.org/abs/2612.06666))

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

- Current record page: https://arxiv.org/abs/2612.06666
- Versioned PDF: https://arxiv.org/pdf/2612.06666v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-01.xml` (SHA-256 `add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06666 (captured bytes SHA-256 `bb49d98b387fdd02706557a608c0c26e2a34ed0fa5854dc4e5f2cf209deb7610`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.06666.html` (SHA-256 `1d35f034935596cd40618468b009bc58d8cc4f1bca32291520bf18ef876cad8c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 198

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
