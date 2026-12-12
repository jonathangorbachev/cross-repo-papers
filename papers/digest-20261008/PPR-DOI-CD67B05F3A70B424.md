---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CD67B05F3A70B424
title: "Whose Memory Is It? Scope-Aware Commit Rules for Long-Term LLM Memory"
authors: ["Hongyu Gu", "Xinchang Li"]
year: 2026
doi: "10.48550/arxiv.2610.09008"
doi_type: arxiv-repository-doi
arxiv: "2610.09008v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09008"
latest_url: "https://arxiv.org/abs/2610.09008"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: "arxiv-preprint; journal-ref: NeurIPS 2026 Workshop LP4FM Poster, https://openreview.net/forum?id=jXE0A1Pv0T"
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: October 7–8
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "20b7fafdfb495b9f12a9ba26a5ca829701e721f7ada7d9f2e7c5128066f5acb8"
datacite_json_sha256: "eba70ad84b9c51edd97150727079d2edf613ba5d4c2bdcd7b18354d1803ee1d4"
arxiv_abs_html_sha256: "7cf8b4bd0a7f40b9e5fd7c92d1f381290a75fc03d8ee8fa2a9db6183d3a4c4d5"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Whose Memory Is It? Scope-Aware Commit Rules for Long-Term LLM Memory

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

- `Digest: October 7–8`; ledger line 258; section: CELL and 9D memory architecture; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7–8` paper/priority cell (verbatim): **Whose Memory Is It? Scope-Aware Commit Rules for Long-Term LLM Memory** · P2 †
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): The abstract introduces CASK (Causally Anchored Scoping Keys), a commit rule that lets shared-world facts enter durable memory while keeping provisional content in its original scope, and reports that language models already carry a causally active ownership signal that conventional memory interfaces discard. It reports that storing the discovered internal coordinates is unreliable because equivalent representations need not keep the same coordinates, so CASK preserves the stable relations that express ownership instead. ([abstract](https://arxiv.org/abs/2610.09008))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: the abstract reports controlled long-conversation conflicts and tool-agent traces but no sample sizes, baselines or quantified admission rates, so the size of the benefit is unspecified. It is relevant to memory write/commit validity and to the ownership context a memory record must preserve. ([abstract](https://arxiv.org/abs/2610.09008))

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

- Current record page: https://arxiv.org/abs/2610.09008
- Versioned PDF: https://arxiv.org/pdf/2610.09008v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-12.xml` (SHA-256 `20b7fafdfb495b9f12a9ba26a5ca829701e721f7ada7d9f2e7c5128066f5acb8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09008 (captured bytes SHA-256 `eba70ad84b9c51edd97150727079d2edf613ba5d4c2bdcd7b18354d1803ee1d4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 258

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

