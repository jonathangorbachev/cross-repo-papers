---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2FCBCB6F31069C41
title: "No Safe Dose: How Training Data Drives Unsafe Image Generation"
authors: ["Felix Friedrich", "Lukas Helff", "Niharika Hegde", "Patrick Schramowski", "Kristian Kersting"]
year: 2026
doi: "10.48550/arxiv.2605.28137"
doi_type: arxiv-repository-doi
arxiv: "2605.28137v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.28137"
latest_url: "https://arxiv.org/abs/2605.28137"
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
categories: ["cs.CV", "cs.LG"]
primary_category: "cs.CV"
digest_date: 2026-11-09
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803"
datacite_json_sha256: "1193eb85eac0538d2518f83e552f2f29539868343a8336213392345dc8a022ea"
arxiv_abs_html_sha256: "3ad7e0a728e16936ced9f3975ef6793076ce5294cfda866c25068dffca8da99f"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# No Safe Dose: How Training Data Drives Unsafe Image Generation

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

- `Digest: November 9`; ledger line 306; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **No Safe Dose: How Training Data Drives Unsafe Image Generation** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): Training the same text-to-image model on corpora that differ only in their fraction of unsafe images (0% to 9.6%) and in size (100K to 8M), the authors report output unsafety rising monotonically and saturating from 16.6% at 0% to 26.4% at 9.6% contamination, with the effect appearing only under adversarial prompts. Removing every image flagged by any of four judges leaves a 13.6% floor that rises to 23.1% with real rather than synthetic images, a safety-aligned text encoder lowers the floor to 9.6%, and fine-tuning on entirely safe data erodes the curation benefit by 8.7pp. ([abstract](https://arxiv.org/abs/2605.28137))
- `Digest: November 9` relevance and boundary cell (verbatim): Provides a controlled dose-response measurement of how the fraction of harmful training data drives harmful generations, which bears directly on signed harm and on whether filtering is the right data action for 9D. Abstract-only: the study concerns unsafe image generation in text-to-image models, so it does not establish that the same proportion-driven behaviour holds for language-model data, nor which individual examples carry the harm. ([abstract](https://arxiv.org/abs/2605.28137))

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

- Current record page: https://arxiv.org/abs/2605.28137
- Versioned PDF: https://arxiv.org/pdf/2605.28137v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-05.xml` (SHA-256 `1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.28137 (captured bytes SHA-256 `1193eb85eac0538d2518f83e552f2f29539868343a8336213392345dc8a022ea`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 306

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

