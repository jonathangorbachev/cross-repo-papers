---
type: paper
provenance: external-literature
paper_id: PPR-DOI-297F5B0A48DF84C9
title: "The Persona Hierarchy Model: Understanding Contextual Generalization in Fine-Tuning LLMs"
authors: ["Jiachen Zhao", "Zhengxuan Wu", "David Bau", "Weiyan Shi"]
year: 2026
doi: "10.48550/arxiv.2610.09384"
doi_type: arxiv-repository-doi
arxiv: "2610.09384v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09384"
latest_url: "https://arxiv.org/abs/2610.09384"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: October 7–8
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "971a15ccc4b7f688b0773005e8b6266046d3ac3b659cba0ee94d6a5cdcc54453"
datacite_json_sha256: "fc06827900493b632f94164123fd99d7c40f00c78f3094443189872b07c94c27"
arxiv_abs_html_sha256: "aae9f6dbe21a23a13cd202fead933b42ba9a9c94a3f4747722b69fff1b88e06f"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# The Persona Hierarchy Model: Understanding Contextual Generalization in Fine-Tuning LLMs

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

- `Digest: October 7–8`; ledger line 536; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7–8` paper/priority cell (verbatim): **The Persona Hierarchy Model: Understanding Contextual Generalization in Fine-Tuning LLMs** · P2 †
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): The abstract proposes the Persona Hierarchy Model, in which a shared default persona influences behavior across contexts and fine-tuning that modifies it transfers more broadly, and reports across 120 fine-tuned models spanning four behaviors and 15 training contexts that generalization narrowness positively correlates with training-context/default-persona similarity (Pearson's r = 0.72 for Qwen3-4B). In reinforcement learning, persona-preserving regularization cuts reward hacking from 42-55% to at most 0.2% under every evaluated prompt while retaining accuracy gains. ([abstract](https://arxiv.org/abs/2610.09384))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: the abstract reports no seed counts, no per-behavior breakdown and no test outside the evaluated contexts, so the persona account is not shown to predict behavior generally. It is relevant to safety and alignment, giving a mechanism for when fine-tuning generalizes and an intervention that suppresses reward hacking. ([abstract](https://arxiv.org/abs/2610.09384))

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

- Current record page: https://arxiv.org/abs/2610.09384
- Versioned PDF: https://arxiv.org/pdf/2610.09384v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-13.xml` (SHA-256 `971a15ccc4b7f688b0773005e8b6266046d3ac3b659cba0ee94d6a5cdcc54453`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09384 (captured bytes SHA-256 `fc06827900493b632f94164123fd99d7c40f00c78f3094443189872b07c94c27`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 536

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

