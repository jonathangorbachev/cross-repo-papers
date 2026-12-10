---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CE2F9147912DF7E1
title: "Procedural Memory Distillation: Online Reflection for Self-Improving Language Models"
authors: ["Ye Liu", "Srijan Bansal", "Bo Pang", "Yang Li", "Zeyu Leo Liu", "Yifei Ming", "Zixuan Ke", "Shafiq Joty", "Semih Yavuz"]
year: 2026
doi: "10.48550/arxiv.2607.01480"
doi_type: arxiv-repository-doi
arxiv: "2607.01480v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2607.01480"
latest_url: "https://arxiv.org/abs/2607.01480"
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
digest_date: 2026-12-07
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "5416b02d807de986f2ce63f201eddf26dc248199cc5853dd2c306c0608888c7d"
datacite_json_sha256: "5f880554d6efb8b61b207ea902f16811e7cb0d4edeb6d0508d187b7b85c40eb8"
arxiv_abs_html_sha256: "528296aeaa383459c4236d96022fb3318e02fd52f5453070b91f7161d35538e3"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Procedural Memory Distillation: Online Reflection for Self-Improving Language Models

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

- `Digest: December 7`; ledger line 187; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Procedural Memory Distillation: Online Reflection for Self-Improving Language Models** · P1
- `Digest: December 7` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: December 7` finding cell (verbatim): Procedural Memory Distillation (PMD) extracts three levels of online procedural memory from model rollouts and uses a memory-conditioned self-teacher to distill them back into policy weights for memory-free inference. Across Qwen3-8B and OLMo3-Instruct-7B, PMD outperforms SDPO by 3.8-5.5% on SCIKNOWEVAL and 7.9-13.6% on LIVECODEBENCH, while freezing either memory or policy trails PMD by more than 10% across SCIKNOWEVAL domains. ([abstract](https://arxiv.org/abs/2607.01480))
- `Digest: December 7` relevance and boundary cell (verbatim): Directly relevant to post-training RLVR and on-policy self-distillation, converting cross-episode reflections into parameter updates without inference-time memory overhead. Abstract-only: omits absolute baseline pass rates, token/compute overhead of reflection and teacher scoring, non-SDPO RL baselines, and seed variance. ([abstract](https://arxiv.org/abs/2607.01480))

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

- Current record page: https://arxiv.org/abs/2607.01480
- Versioned PDF: https://arxiv.org/pdf/2607.01480v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-00.xml` (SHA-256 `5416b02d807de986f2ce63f201eddf26dc248199cc5853dd2c306c0608888c7d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.01480 (captured bytes SHA-256 `5f880554d6efb8b61b207ea902f16811e7cb0d4edeb6d0508d187b7b85c40eb8`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2607.01480.html` (SHA-256 `528296aeaa383459c4236d96022fb3318e02fd52f5453070b91f7161d35538e3`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 187

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
