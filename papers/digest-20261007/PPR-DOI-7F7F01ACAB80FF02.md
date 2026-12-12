---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7F7F01ACAB80FF02
title: "Proving at Scale for Universal Algebra"
authors: ["João Araújo", "Jan Hůla", "Mikoláš Janota", "Edmond W. H. Lee", "Bartosz Naskręcki"]
year: 2026
doi: "10.48550/arxiv.2610.02500"
doi_type: arxiv-repository-doi
arxiv: "2610.02500v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.02500"
latest_url: "https://arxiv.org/abs/2610.02500"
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
categories: ["cs.LO", "math.GR"]
primary_category: "cs.LO"
digest_date: October 7
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "1139e6ac5688e31c961497036947efee9ca1563a16c3433364a0723f5aaf9853"
datacite_json_sha256: "a0df77eccc71d3385f3770ef57d8d6cfafb1482025cbd9d83bffeb509f0b070c"
arxiv_abs_html_sha256: "b54646d4a204ffd38767c8f23f46766ecf929e84789e326f2633d876748f246c"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Proving at Scale for Universal Algebra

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

- `Digest: October 7`; ledger line 486; section: Safety, alignment, and other standing foundations; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **Proving at Scale for Universal Algebra** · P1
- `Digest: October 7` status/evidence cell (verbatim): Revision; v2; abstract
- `Digest: October 7` finding cell (verbatim): Introduces SemiBase, which computes and formally certifies finite identity bases for small semigroups: LLM-guided agents search for completeness proofs, a referee agent rebuilds them from source, and the Lean kernel checks the corpus in a final audit, with humans choosing targets and approving outcomes. It certifies every semigroup of order at most 6 (all 1,309 of order at most 5 and all 15,973 of order 6), including proofs that the four known nonfinitely based semigroups have no finite basis, and the order-6 bases define 505 distinct varieties whose inclusion order Vampire determines except for four pairs. ([abstract](https://arxiv.org/abs/2610.02500))
- `Digest: October 7` relevance and boundary cell (verbatim): A strong formal-reasoning example for 9D of LLM plus Lean at corpus scale with independent replay, referee rebuild, and kernel check as evidence gates, plus a machine-checked catalogue of literature-scattered results. Abstract-only: search cost, failure behavior, agent configuration, and the four unresolved variety pairs are not detailed, so the pipeline's reliability cannot be judged. ([abstract](https://arxiv.org/abs/2610.02500))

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

- Current record page: https://arxiv.org/abs/2610.02500
- Versioned PDF: https://arxiv.org/pdf/2610.02500v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-02.xml` (SHA-256 `1139e6ac5688e31c961497036947efee9ca1563a16c3433364a0723f5aaf9853`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.02500 (captured bytes SHA-256 `a0df77eccc71d3385f3770ef57d8d6cfafb1482025cbd9d83bffeb509f0b070c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 486

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

