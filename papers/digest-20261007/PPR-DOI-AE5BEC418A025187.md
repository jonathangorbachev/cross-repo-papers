---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AE5BEC418A025187
title: "Does an Agent's History Tell You When Compaction Will Hurt? A Modest, Bounded Effect on the TRACE Paired-Replay Corpus"
authors: ["Egor Pakhomov", "Erik Nijkamp"]
year: 2026
doi: "10.48550/arxiv.2610.08722"
doi_type: arxiv-repository-doi
arxiv: "2610.08722v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.08722"
latest_url: "https://arxiv.org/abs/2610.08722"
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
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "eabed87f673deb654fcd50dc75759cbcddef1a448587d8e70a6d424f820120f8"
datacite_json_sha256: "d21bb9eb7b9328fb710553fb777016ae6621008a212bcb837a17fe5c9be74a32"
arxiv_abs_html_sha256: "40f04c32daebf1f0a744648b1867c59599af2f048a462c8288daac79ae7d1aaa"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Does an Agent's History Tell You When Compaction Will Hurt? A Modest, Bounded Effect on the TRACE Paired-Replay Corpus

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

- `Digest: October 7`; ledger line 392; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **Does an Agent's History Tell You When Compaction Will Hurt? A Modest, Bounded Effect on the TRACE Paired-Replay Corpus** · P2
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): On TRACE's public corpus of 590 harness-triggered AppWorld compaction boundaries, which replay each boundary from a re-executed prefix state under the pre-compaction context and under the summary and record next-action burden (calls that error or repeat a call already made), the authors find pre-boundary history predicts post-compaction harm only weakly - an internally prespecified contrast by prefix placement is a wide null (its naive "has-written" label measures trajectory phase) - and the best extension-protocol trigger reaches held-out AUROC 0.66 (0.64 on the replicate's own label) against a same-boundary replicate of 0.72. The best frozen interpretable trigger avoids 21% of harmful (positive-burden) boundaries while keeping 84% of compaction opportunities, and whether the best trigger beats a token-budget rule at matched retention cannot be evaluated on the release. ([abstract](https://arxiv.org/abs/2610.08722))
- `Digest: October 7` relevance and boundary cell (verbatim): Directly relevant to the 9D persistent-memory and World 3-style evaluation thread as an honest bounded negative result on predicting when context compaction hurts, shipping a paired-replay corpus and stating what the release cannot answer. Abstract-only: constructions such as positive burden and the AUROC definition cannot be inspected, and no confidence intervals are reported. ([abstract](https://arxiv.org/abs/2610.08722))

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

- Current record page: https://arxiv.org/abs/2610.08722
- Versioned PDF: https://arxiv.org/pdf/2610.08722v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-08.xml` (SHA-256 `eabed87f673deb654fcd50dc75759cbcddef1a448587d8e70a6d424f820120f8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.08722 (captured bytes SHA-256 `d21bb9eb7b9328fb710553fb777016ae6621008a212bcb837a17fe5c9be74a32`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 392

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

