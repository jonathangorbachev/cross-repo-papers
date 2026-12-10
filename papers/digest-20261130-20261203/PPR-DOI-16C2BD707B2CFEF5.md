---
type: paper
provenance: external-literature
paper_id: PPR-DOI-16C2BD707B2CFEF5
title: "Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards"
authors: ["Milad Aghajohari", "Kamran Chitsaz", "Sarath Chandar", "Alessandro Sordoni", "Michael Noukhovitch", "Aaron Courville"]
year: 2026
doi: "10.48550/arxiv.2611.41862"
doi_type: arxiv-repository-doi
arxiv: "2611.41862v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.41862"
latest_url: "https://arxiv.org/abs/2611.41862"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "c64c907a086b24473a31871e2d8e207d1139a6e95097ea54acceabc52b4a5cfd"
datacite_json_sha256: "33eda38b0385e4a92623c2a44abc06e13194adec52cf3804d7bbeffcb3e2d079"
arxiv_abs_html_sha256: "af686a7b58308da1140c515494bba3d75760144d6a599a339fcfdc3c935e2988"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards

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

- `Digest: November 30–December 3`; ledger line 263; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Reframes train-inference mismatch in RLVR as training the test-time sampler rather than correcting off-policy trainer gradients, proposing Sampler Replay to replay the sampler's hidden states, logits, and routing decisions in the trainer forward pass and proving Score Centering is a logit-only special case. Across tasks and model scales, Sampler Replay stabilizes RLVR under mismatch from weight, activation, and KV-cache quantization, weight perturbation, and staleness while outperforming strong baselines. ([abstract](https://arxiv.org/abs/2611.41862))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Directly addresses RLVR post-training stability and dynamics when inference relies on quantized or stale samplers. Abstract-only: omits model names, benchmarks, quantitative reward or accuracy gains, named baselines, and the memory or runtime cost of replaying hidden states and routing decisions. ([abstract](https://arxiv.org/abs/2611.41862))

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

- Current record page: https://arxiv.org/abs/2611.41862
- Versioned PDF: https://arxiv.org/pdf/2611.41862v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-16.xml` (SHA-256 `c64c907a086b24473a31871e2d8e207d1139a6e95097ea54acceabc52b4a5cfd`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.41862 (captured bytes SHA-256 `33eda38b0385e4a92623c2a44abc06e13194adec52cf3804d7bbeffcb3e2d079`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.41862.html` (SHA-256 `af686a7b58308da1140c515494bba3d75760144d6a599a339fcfdc3c935e2988`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 263

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
