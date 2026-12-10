---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6B3115DA0E1849DD
title: "Emptying Input Columns at a Fixed Weight Count: A Pre-Specified Placebo Test in Pruned Transformer Encoders"
authors: ["Vishwaksena V. Dingari", "Anthony J. Scriffignano", "Narahara C. Dingari"]
year: 2026
doi: "10.48550/arxiv.2612.09092"
doi_type: arxiv-repository-doi
arxiv: "2612.09092v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.09092"
latest_url: "https://arxiv.org/abs/2612.09092"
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
digest_date: 2026-12-08
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f"
datacite_json_sha256: "91b9ee7f3e88edbc126f150932e29536547fef57e0a0395e15bc0acf9a2ada2f"
arxiv_abs_html_sha256: "de1018b3b9ceac37619118112f05e390ae9726c5f191775bc0bd1fa6059fc8bb"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Emptying Input Columns at a Fixed Weight Count: A Pre-Specified Placebo Test in Pruned Transformer Encoders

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

- `Digest: December 8`; ledger line 382; section: Broader very interesting machine learning; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Emptying Input Columns at a Fixed Weight Count: A Pre-Specified Placebo Test in Pruned Transformer Encoders** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Tests whether emptying input columns ('channel corruption') harms pruned MNLI checkpoints of DistilBERT, BERT, and RoBERTa at 50-70% magnitude or Wanda sparsity when matched against a score-matched placebo at fixed kept-weight count and 96 optimizer steps: 8 of 18 configurations show mean harm above 1 accuracy point with 95% intervals above zero, though no lower bound exceeds 1. Follow-up experiments show this stems from stranding about 2% of kept weights in upstream rows on output matrices—reallocating that budget cuts mean harm from 0.98 to 0.17 points—whereas on query, key, value, and feed-forward input matrices, emptying columns alters accuracy by less than 0.5 points with no interval excluding zero. ([abstract](https://arxiv.org/abs/2612.09092))
- `Digest: December 8` relevance and boundary cell (verbatim): Sharp methodological control for pruning and circuit-ablation studies, demonstrating that matched kept-weight counts can confound usable-weight budgets via stranded upstream rows. Abstract-only: relies on a single MNLI checkpoint per encoder family, lacks an independent placebo for the budget-reallocation arm, and tests no generative LLMs. ([abstract](https://arxiv.org/abs/2612.09092))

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

- Current record page: https://arxiv.org/abs/2612.09092
- Versioned PDF: https://arxiv.org/pdf/2612.09092v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-05.xml` (SHA-256 `cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09092 (captured bytes SHA-256 `91b9ee7f3e88edbc126f150932e29536547fef57e0a0395e15bc0acf9a2ada2f`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.09092.html` (SHA-256 `de1018b3b9ceac37619118112f05e390ae9726c5f191775bc0bd1fa6059fc8bb`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 382

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
