---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6F1DDA90CDECFDCE
title: "Sumeru-4B: Pushing the Frontier of Scientific Reasoning at 4B Scale"
authors: ["Shengji Tang", "Haonan He", "Yichen Jiang", "Weihao Lin", "Fangchen Yu", "Wenlong Zhang", "Shufei Zhang", "Wanli Ouyang", "Bo Zhang", "Peng Ye"]
year: 2026
doi: "10.48550/arxiv.2612.22238"
doi_type: arxiv-repository-doi
arxiv: "2612.22238v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22238"
latest_url: "https://arxiv.org/abs/2612.22238"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-15
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804"
datacite_json_sha256: "c197202f3e841c3b6ffc54142408622fa5a1e3a7c86f77d970ee6e7e361be42c"
arxiv_abs_html_sha256: "cbc9ea7428cbd7781fcc0d667e8d6c63ed76edf1044e7553447968a3cf54aaf9"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Sumeru-4B: Pushing the Frontier of Scientific Reasoning at 4B Scale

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

- `Digest: December 15`; ledger line 188; section: Post-training; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Sumeru-4B: Pushing the Frontier of Scientific Reasoning at 4B Scale** · P3
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): To prevent SFT entropy collapse and cross-domain interference in compact scientific reasoning at 4B scale, Sumeru-4B freezes a mathematical proof-SFT teacher and redistills it into the base model via entropy-regularized on-policy distillation (ER-OPD) to preserve predictive uncertainty for downstream exploration. Domain-specific RL then produces 4B teachers for mathematics, physics, chemistry-biology, and scientific coding, which are consolidated via multi-teacher on-policy distillation by pairing each teacher with prompts matched to its empirical strengths. ([abstract](https://arxiv.org/abs/2612.22238))
- `Digest: December 15` relevance and boundary cell (verbatim): Describes a post-training pipeline combining entropy-regularized on-policy distillation, RL, and multi-teacher consolidation for compact reasoning models. Abstract-only: reports zero benchmark scores, base model identity, compute or data budgets, and ablation numbers isolating ER-OPD or prompt-matched distillation. ([abstract](https://arxiv.org/abs/2612.22238))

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

- Current record page: https://arxiv.org/abs/2612.22238
- Versioned PDF: https://arxiv.org/pdf/2612.22238v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-07.xml` (SHA-256 `5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.22238 (captured bytes SHA-256 `c197202f3e841c3b6ffc54142408622fa5a1e3a7c86f77d970ee6e7e361be42c`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.22238.html` (SHA-256 `cbc9ea7428cbd7781fcc0d667e8d6c63ed76edf1044e7553447968a3cf54aaf9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 188

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
