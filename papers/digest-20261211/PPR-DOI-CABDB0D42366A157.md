---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CABDB0D42366A157
title: "Into the Continuum: Efficient Semi-Continuous Diffusion LLMs"
authors: ["Xinyang Zhou", "Zigeng Chen", "Qi Li", "Xinchao Wang"]
year: 2026
doi: "10.48550/arxiv.2612.16310"
doi_type: arxiv-repository-doi
arxiv: "2612.16310v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.16310"
latest_url: "https://arxiv.org/abs/2612.16310"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-11
digest_section: "Mid-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6"
datacite_json_sha256: "7222e19d08d12a2b216d0a20ca2e653430bbde52725452af7463612cdf82a009"
arxiv_abs_html_sha256: "9cb6504a0468fdc15b1661025e55815f93dfd0c08e558e6b112a8ef0f7125710"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Into the Continuum: Efficient Semi-Continuous Diffusion LLMs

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

- `Digest: December 11`; ledger line 132; section: Mid-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Into the Continuum: Efficient Semi-Continuous Diffusion LLMs** · P2
- `Digest: December 11` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: December 11` finding cell (verbatim): SC-dLLM converts pretrained autoregressive LLMs to blockwise semi-continuous diffusion generation via joint endpoint reconstruction and interior denoising, using approximately 1.1B additional training tokens (about 1/41 of ELF's OpenWebText budget) at 7B scale. Across seven benchmarks, the 1.5B and 7B models reach overall scores of 46.8 and 63.89—outperforming their AR initializers, AR fine-tuning controls, Fast-dLLM v2, and Fast-dLLM v2-FT—with the 7B model beating Fast-dLLM v2 on HumanEval Plus and MBPP Plus by 1.83 and 8.47 points at 1.27x and 1.14x throughput. ([abstract](https://arxiv.org/abs/2612.16310))
- `Digest: December 11` relevance and boundary cell (verbatim): Demonstrates a low-data mid-training conversion from autoregressive weights into semi-continuous block diffusion that preserves capability while raising generation throughput. Abstract-only: leaves the base AR model family and five non-coding benchmarks unnamed, and omits per-benchmark scores, denoising-step budgets, and memory overhead. ([abstract](https://arxiv.org/abs/2612.16310))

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

- Current record page: https://arxiv.org/abs/2612.16310
- Versioned PDF: https://arxiv.org/pdf/2612.16310v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-02.xml` (SHA-256 `cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.16310 (captured bytes SHA-256 `7222e19d08d12a2b216d0a20ca2e653430bbde52725452af7463612cdf82a009`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.16310.html` (SHA-256 `9cb6504a0468fdc15b1661025e55815f93dfd0c08e558e6b112a8ef0f7125710`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 132

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
