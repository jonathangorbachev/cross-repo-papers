---
type: paper
provenance: external-literature
paper_id: PPR-DOI-13FFC171E4A8CA46
title: "Post-Grokking Collapse at the Representation-Readout Interface in Muon-Trained Transformers"
authors: ["Ali Janati", "Kaoutar El Maghraoui", "Anass Belfatmi"]
year: 2026
doi: "10.48550/arxiv.2608.07436"
doi_type: arxiv-repository-doi
arxiv: "2608.07436v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.07436"
latest_url: "https://arxiv.org/abs/2608.07436"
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
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "5ab77234e4e6c886faa6e4fb1fd2d7f9de2434cc22b9d48e9eabe73cb666acd4"
datacite_json_sha256: "b3e62d0fc3f0e79d40bfd5fe5b7157c920bc91fe13e92bc79f4f5fef3629286d"
arxiv_abs_html_sha256: "05075bffe8f62481e9ea2586ba0b22fdb0a46e5b0c81e3dad2bae5be5bb99587"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Post-Grokking Collapse at the Representation-Readout Interface in Muon-Trained Transformers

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

- `Digest: October 7`; ledger line 438; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Post-Grokking Collapse at the Representation-Readout Interface in Muon-Trained Transformers** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): Revision; v2; abstract
- `Digest: October 7` finding cell (verbatim): The abstract reports that Muon-trained modular-arithmetic transformers can lose accuracy while retaining linearly decodable task information, that adjacent swaps localize five captured unnormalized failures to AdamW readout updates whose displacement multiplied by the large feature mean nearly reproduces each failure as a class-dependent logit offset shared across inputs, and that training-only decoders recover 98.20-100% held-out accuracy. Correcting cross-entropy derivative errors is reported to stabilize five matched branches through step 100,000, while four prospective accurate-CE RMS runs fail through embedding updates. ([abstract](https://arxiv.org/abs/2608.07436))
- `Digest: October 7` relevance and boundary cell (verbatim): It matters to the representation-geometry program as a decodable-information-versus-behavior dissociation at the representation-readout interface, localized to optimizer-specific update geometry. Abstract-only: the setting is modular arithmetic, and seeds, training details and the meaning of the matched branches are compressed, so generality beyond this task and the stability of the proposed correction are not established. ([abstract](https://arxiv.org/abs/2608.07436))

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

- Current record page: https://arxiv.org/abs/2608.07436
- Versioned PDF: https://arxiv.org/pdf/2608.07436v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-01.xml` (SHA-256 `5ab77234e4e6c886faa6e4fb1fd2d7f9de2434cc22b9d48e9eabe73cb666acd4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.07436 (captured bytes SHA-256 `b3e62d0fc3f0e79d40bfd5fe5b7157c920bc91fe13e92bc79f4f5fef3629286d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 438

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

