---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1FB8101C8689F7CD
title: "Training a 4B Lean Prover with Search and Reinforcement Learning: A Matched-Budget Comparison of Expert Iteration and GRPO"
authors: ["Bertil Braun"]
year: 2026
doi: "10.48550/arxiv.2612.08936"
doi_type: arxiv-repository-doi
arxiv: "2612.08936v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.08936"
latest_url: "https://arxiv.org/abs/2612.08936"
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
categories: ["cs.LG", "cs.AI", "cs.LO"]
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
arxiv_api_bytes_sha256: "cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f"
datacite_json_sha256: "8428f9e7fb5b184fd68f764c5bf5f129a3a3763b62ddc1968b2569f4acdff4b3"
arxiv_abs_html_sha256: "66005233a7b7eb506b2523e18dd3baa7e1d6989bbe664b82345e3183790e96cd"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Training a 4B Lean Prover with Search and Reinforcement Learning: A Matched-Budget Comparison of Expert Iteration and GRPO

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

- `Digest: December 8`; ledger line 196; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Training a 4B Lean Prover with Search and Reinforcement Learning: A Matched-Budget Comparison of Expert Iteration and GRPO** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Training a Lean 4 prover pairing a 4-billion-parameter policy, a 2-billion-parameter value model, and best-first search in a closed loop raises solve rate on 2,000 held-out in-distribution problems from 36% to 62%, with the trained value model explaining roughly 30% of the gain. Under matched generated search tokens, expert iteration and the best step-level GRPO reward solve nearly equal numbers of problems at full budget—though GRPO leads by 3.5 points at half budget—while step-level rewards induce unwanted habits, cheap mid-training evals misrank recipes, and top variants gain about 6 points on miniF2F. ([abstract](https://arxiv.org/abs/2612.08936))
- `Digest: December 8` relevance and boundary cell (verbatim): Standout post-training RL study comparing expert iteration and step-level GRPO at matched search-token budgets while documenting value-model importance and proxy-eval misranking. Abstract-only: rests on single training runs per recipe, omits base model identity, absolute miniF2F scores, exact token budgets, and specifics of the unwanted reward-induced habits. ([abstract](https://arxiv.org/abs/2612.08936))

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

- Current record page: https://arxiv.org/abs/2612.08936
- Versioned PDF: https://arxiv.org/pdf/2612.08936v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-05.xml` (SHA-256 `cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.08936 (captured bytes SHA-256 `8428f9e7fb5b184fd68f764c5bf5f129a3a3763b62ddc1968b2569f4acdff4b3`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.08936.html` (SHA-256 `66005233a7b7eb506b2523e18dd3baa7e1d6989bbe664b82345e3183790e96cd`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 196

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
