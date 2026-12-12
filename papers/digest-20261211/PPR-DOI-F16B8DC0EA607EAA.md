---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F16B8DC0EA607EAA
title: "OmniMoE: An Efficient MoE by Orchestrating Atomic Experts at Scale"
authors: ["Jingze Shi", "Zhangyang Peng", "Yizhang Zhu", "Yifan Wu", "Guang Liu", "Yuyu Luo"]
year: 2026
doi: "10.48550/arxiv.2602.05711"
doi_type: arxiv-repository-doi
arxiv: "2602.05711v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2602.05711"
latest_url: "https://arxiv.org/abs/2602.05711"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-12-11
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "d1be11d9773a02389a74bb4d0e4b7773d37018ef91424af1ba6a97d7ca828879"
datacite_json_sha256: "5971bb4234e92e8147d9f66a7e3765261d68cbc69a486d4b57289d329eefcf2a"
arxiv_abs_html_sha256: "d2ba2a14025f97b0624c21f149fdd17df0e238895990032b00429c5d86e78b96"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# OmniMoE: An Efficient MoE by Orchestrating Atomic Experts at Scale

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

- `Digest: December 11`; ledger line 121; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **OmniMoE: An Efficient MoE by Orchestrating Atomic Experts at Scale** · P2
- `Digest: December 11` status/evidence cell (verbatim): Revision; v3; abstract; Fri listing
- `Digest: December 11` finding cell (verbatim): OmniMoE pushes MoE granularity to vector-level Atomic Experts alongside a shared dense MLP branch, using a Cartesian Product Router (reducing routing complexity from O(N) to O(sqrt(N))) and Expert-Centric Scheduling to convert scattered lookups into dense matrix operations. With 1.7B active parameters, it reaches 50.9% zero-shot accuracy across seven benchmarks—outperforming DeepSeekMoE and PEER—while cutting inference latency from 73ms to 6.7ms (a 10.9-fold speedup) over PEER. ([abstract](https://arxiv.org/abs/2602.05711))
- `Digest: December 11` relevance and boundary cell (verbatim): Demonstrates a system-algorithm co-design for fine-grained MoE architectures targeting parameter efficiency and inference latency reduction. Abstract-only: does not name the seven benchmarks, total parameter count, training token budget, hardware setup, or accuracy margins over DeepSeekMoE and PEER. ([abstract](https://arxiv.org/abs/2602.05711))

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

- Current record page: https://arxiv.org/abs/2602.05711
- Versioned PDF: https://arxiv.org/pdf/2602.05711v3
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-00.xml` (SHA-256 `d1be11d9773a02389a74bb4d0e4b7773d37018ef91424af1ba6a97d7ca828879`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2602.05711 (captured bytes SHA-256 `5971bb4234e92e8147d9f66a7e3765261d68cbc69a486d4b57289d329eefcf2a`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2602.05711.html` (SHA-256 `d2ba2a14025f97b0624c21f149fdd17df0e238895990032b00429c5d86e78b96`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 121

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
