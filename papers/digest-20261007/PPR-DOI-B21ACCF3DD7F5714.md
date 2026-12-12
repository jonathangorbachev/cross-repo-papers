---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B21ACCF3DD7F5714
title: "Does Scaling Reinforcement Learning Really Require More Training?"
authors: ["Bangji Yang", "Jiajun Fan", "Hongbo Ma", "Ruihan Guo", "Ge Liu"]
year: 2026
doi: "10.48550/arxiv.2610.01133"
doi_type: arxiv-repository-doi
arxiv: "2610.01133v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.01133"
latest_url: "https://arxiv.org/abs/2610.01133"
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
digest_date: October 7
digest_section: "Robot datapoint value and model-relative learnability"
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
datacite_json_sha256: "0c7fa585c1cfb5235f8ab8833fce04e925c66e0d1e31f24ae58c1eebe877f636"
arxiv_abs_html_sha256: "c20c08ad698bcda81734581b6eadb451e3f5b5de1723577696d971c1d6533026"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Does Scaling Reinforcement Learning Really Require More Training?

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

- `Digest: October 7`; ledger line 407; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Does Scaling Reinforcement Learning Really Require More Training?** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): Revision; v2; abstract
- `Digest: October 7` finding cell (verbatim): Introduces SURGE policy-space scaling, which combines a high-accuracy anchor checkpoint and a shorter-response donor from the same RL run by expressing both as changes from their shared initialization and spectrally decomposing the anchor update to retain its dominant component and incorporate the donor's complementary component. It reports improving benchmark-average accuracy over both input checkpoints while using fewer reasoning tokens, reaching 54.17% on DeepSeek AIME24 against a measured native maximum of 50.83% and 83.7% on OLMo HumanEval+ against 82.8%. ([abstract](https://arxiv.org/abs/2610.01133))
- `Digest: October 7` relevance and boundary cell (verbatim): Relevant to the 9D post-training reading: it claims a fixed RL history stores capability beyond the checkpoints its optimizer visited, with geometric controls meant to separate update structure from weight displacement or token reduction alone. Abstract-only: seed counts, matched-compute ensembling baselines, and the claim that gains exceed the observed training curves cannot be audited, and each constructed model runs as a single policy. ([abstract](https://arxiv.org/abs/2610.01133))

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

- Current record page: https://arxiv.org/abs/2610.01133
- Versioned PDF: https://arxiv.org/pdf/2610.01133v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-01.xml` (SHA-256 `5ab77234e4e6c886faa6e4fb1fd2d7f9de2434cc22b9d48e9eabe73cb666acd4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.01133 (captured bytes SHA-256 `0c7fa585c1cfb5235f8ab8833fce04e925c66e0d1e31f24ae58c1eebe877f636`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 407

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

