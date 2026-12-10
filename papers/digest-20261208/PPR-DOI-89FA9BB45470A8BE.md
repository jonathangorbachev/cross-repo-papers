---
type: paper
provenance: external-literature
paper_id: PPR-DOI-89FA9BB45470A8BE
title: "How to Train Your Swarm: Counterfactual Credit for Scalable Communication"
authors: ["Xuefei Julie Wang", "Yisong Yue"]
year: 2026
doi: "10.48550/arxiv.2612.10834"
doi_type: arxiv-repository-doi
arxiv: "2612.10834v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.10834"
latest_url: "https://arxiv.org/abs/2612.10834"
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
categories: ["cs.LG", "cs.AI", "cs.MA"]
primary_category: "cs.LG"
digest_date: 2026-12-08
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "660d83e7ffab341042f15a93eb70e200d01478bdc674722b4eac5f8f87fbbadf"
datacite_json_sha256: "d268b119d49de45c06045b222e0e6d9d1c6021d64762c936c3368875d4f5facc"
arxiv_abs_html_sha256: "fe6cf65dede2ec0ca5363e995e8602aadbbd7aac52329417c0baa0583a36906c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# How to Train Your Swarm: Counterfactual Credit for Scalable Communication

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

- `Digest: December 8`; ledger line 203; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **How to Train Your Swarm: Counterfactual Credit for Scalable Communication** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Counterfactual Message Optimization (CoMO) exploits conditional independence of messages within each communication round to estimate counterfactual message policy gradients directly from standard GRPO rollouts, crediting agents for messages that raise peers' task rewards. A 27B model post-trained in swarms of 4 agents generalizes zero-shot to 512-agent swarms and inputs up to 4 million tokens, beating the strongest baseline by 13 points on an unseen 4M-token reasoning task and delivering 4x the gains of orchestrator post-training on a distributed aggregation task. ([abstract](https://arxiv.org/abs/2612.10834))
- `Digest: December 8` relevance and boundary cell (verbatim): Standout post-training/RL contribution demonstrating that decentralized counterfactual credit assignment teaches generalizable multi-agent communication that scales sharply in context length and swarm size. Abstract-only: leaves unspecified the base 27B model family, training task distribution, rollout and compute budgets, baseline identities, and failure modes at 512-agent scale. ([abstract](https://arxiv.org/abs/2612.10834))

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

- Current record page: https://arxiv.org/abs/2612.10834
- Versioned PDF: https://arxiv.org/pdf/2612.10834v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-08.xml` (SHA-256 `660d83e7ffab341042f15a93eb70e200d01478bdc674722b4eac5f8f87fbbadf`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.10834 (captured bytes SHA-256 `d268b119d49de45c06045b222e0e6d9d1c6021d64762c936c3368875d4f5facc`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.10834.html` (SHA-256 `fe6cf65dede2ec0ca5363e995e8602aadbbd7aac52329417c0baa0583a36906c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 203

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
