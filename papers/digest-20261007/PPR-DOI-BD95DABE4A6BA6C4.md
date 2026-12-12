---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BD95DABE4A6BA6C4
title: "When better traffic forecasts fail to improve signal control: a layered diagnostic study of forecast-to-decision value"
authors: ["Jianing Long", "Xiaobin Li", "Wuming Lei", "Weiguang Wang"]
year: 2026
doi: "10.48550/arxiv.2610.06992"
doi_type: arxiv-repository-doi
arxiv: "2610.06992v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.06992"
latest_url: "https://arxiv.org/abs/2610.06992"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: October 7
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f"
datacite_json_sha256: "bd9bcb5e1d5ec66a71411151f0acc581663ab0b37658bfd7ccd646cd1e44d871"
arxiv_abs_html_sha256: "740682214e2bdedbd1007f84f0a85abea2f21357ae16cd57d4f0b945484c0f4e"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# When better traffic forecasts fail to improve signal control: a layered diagnostic study of forecast-to-decision value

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

- `Digest: October 7`; ledger line 410; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **When better traffic forecasts fail to improve signal control: a layered diagnostic study of forecast-to-decision value** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): A layered diagnostic study over 29 days of reconstructed demand with seven test dates finds entry-level and movement-level forecasts reduce mean absolute error by 4.03% and 3.92% versus historical means, yet on the frozen test dates causal forecasts and a five-second event oracle increase queue vehicle-seconds by 6.09% and 3.39% relative to a matched no-future rollout, with paired-day bootstrap intervals crossing zero. A nominal 90% conformal interval achieves 90.72% marginal coverage but 75.66% on an ex-post high-demand subset, and only two of nine controlled intersections offer multiple effective actions. ([abstract](https://arxiv.org/abs/2610.06992))
- `Digest: October 7` relevance and boundary cell (verbatim): A direct methodological analogue for the 9D proxy-to-decision question: better prediction failed to improve matched closed-loop outcomes, with interface audits identifying decision-time leakage and action-identifiability limits. Abstract-only: one city and 29 days, and synthetic or partial elements (a 61.5% rollout-cost reduction only in a synthetic positive control; 3.78% spillback reduction for the oracle) bound what transfers. ([abstract](https://arxiv.org/abs/2610.06992))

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

- Current record page: https://arxiv.org/abs/2610.06992
- Versioned PDF: https://arxiv.org/pdf/2610.06992v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-03.xml` (SHA-256 `cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.06992 (captured bytes SHA-256 `bd9bcb5e1d5ec66a71411151f0acc581663ab0b37658bfd7ccd646cd1e44d871`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 410

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

