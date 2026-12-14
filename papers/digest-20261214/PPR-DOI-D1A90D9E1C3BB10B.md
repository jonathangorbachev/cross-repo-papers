---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D1A90D9E1C3BB10B
title: "Answer likelihood and person-specific recall after a training context change"
authors: ["Rory Garland"]
year: 2026
doi: "10.48550/arxiv.2612.17816"
doi_type: arxiv-repository-doi
arxiv: "2612.17816v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17816"
latest_url: "https://arxiv.org/abs/2612.17816"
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
digest_date: 2026-12-14
digest_section: "Mid-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1"
datacite_json_sha256: "1b76c9069f7508753eefc81227c0f50c892ae18c8d8ff2d01aab6bab3445476a"
arxiv_abs_html_sha256: "72418d836bacc18adb0b72882056245f821f6c1b9ed4d542e2697c3e102a7e56"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Answer likelihood and person-specific recall after a training context change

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

- `Digest: December 14`; ledger line 110; section: Mid-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Answer likelihood and person-specific recall after a training context change** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: December 14` finding cell (verbatim): Forks 12M-, 353M-, and 1B-parameter decoders at update 460 of a 1,024-update (4.2M-token) fictional-biography budget into 64- vs. 256-token sequences for 564 updates, where longer context lowers correct-answer loss by 1.8 to 1.9 bits in the first eight pairs per size mainly through unspecific answer likelihood, while independent replications confirm modest person-specific gains of 0.299 bits (+2.3 percentage points) in 21 new 353M pairs and 0.329 bits (95% interval 0.179 to 0.478, +2.88 points) in 15 new 1B pairs. Across 80 three-arm 12M seed sets intact order adds 0.101 bits over shuffled order while 0.315 bits over filler survive shuffling, and 564 updates of subsequent common-text training under a restarted learning rate in 128-token sequences shrink a 0.542-bit gap in 32 further 12M seed sets to 0.070 bits (within the +/-0.13-bit negligible bound). ([abstract](https://arxiv.org/abs/2612.17816))
- `Digest: December 14` relevance and boundary cell (verbatim): Directly relevant to pre/mid-training dynamics and factual binding by separating person-specific recall from answer-likelihood inflation and quantifying washout under continued common-text training. Abstract-only: restricted to fictional biographies under a 4.2M-token early-training budget, leaves 1B unprefixed filler effects unresolved (while filler hurts at 353M and helps at 12M), and omits common-text washout tests above 12M. ([abstract](https://arxiv.org/abs/2612.17816))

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

- Current record page: https://arxiv.org/abs/2612.17816
- Versioned PDF: https://arxiv.org/pdf/2612.17816v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-01.xml` (SHA-256 `1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17816 (captured bytes SHA-256 `1b76c9069f7508753eefc81227c0f50c892ae18c8d8ff2d01aab6bab3445476a`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.17816.html` (SHA-256 `72418d836bacc18adb0b72882056245f821f6c1b9ed4d542e2697c3e102a7e56`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 110

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
