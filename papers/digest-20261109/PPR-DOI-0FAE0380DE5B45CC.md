---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0FAE0380DE5B45CC
title: "Negation Neglect: When models fail to learn negations in training"
authors: ["Harry Mayne", "Lev McKinney", "Jan Dubiński", "Adam Karvonen", "James Chua", "Owain Evans"]
year: 2026
doi: "10.48550/arxiv.2605.13829"
doi_type: arxiv-repository-doi
arxiv: "2605.13829v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.13829"
latest_url: "https://arxiv.org/abs/2605.13829"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-11-09
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "267902b2127040df2b60c04a4519feafe7d846ddbd5a29f16b385e7dc7dcb5a4"
datacite_json_sha256: "b4d3fce66be87072d38e6df0a315e38674e1ca96b78427b75f8b99068f66de6c"
arxiv_abs_html_sha256: "d04b1c2b64bdbbc4efc336e2c7441d88be2359e8f0236e5235ef4071665b8617"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Negation Neglect: When models fail to learn negations in training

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

- `Digest: November 9`; ledger line 396; section: Safety, alignment, and other standing foundations; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Negation Neglect: When models fail to learn negations in training** · P1
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): Finetuning LLMs on documents that repeatedly flag a fabricated claim as false makes them answer as if the claim were true, with the average belief rate on Qwen3.5-397B-A17B rising from 2.5% to 88.6% after finetuning on negated documents versus 92.4% on documents without negations, even though the models recognize the claim as false when the same documents are in context. The effect appears in all tested models including Kimi K2.5, GPT-4.1 and Qwen3.5-35B-A3B, extends to other epistemic qualifiers and to flagged behaviours, and largely disappears when the negation is local to the claim sentence itself. ([abstract](https://arxiv.org/abs/2605.13829))
- `Digest: November 9` relevance and boundary cell (verbatim): This is a signed-harm result for data curation, because a document that looks like a correction can teach the opposite of what it says, so 9D's data-value estimates must condition on document form and not only on content or label. Abstract-only: the evidence is a finetuning study on fabricated claims in one model family, with no dose-response curve, no retention test after further training, and no demonstration that a filter removes the effect at scale. ([abstract](https://arxiv.org/abs/2605.13829))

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

- Current record page: https://arxiv.org/abs/2605.13829
- Versioned PDF: https://arxiv.org/pdf/2605.13829v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-03.xml` (SHA-256 `267902b2127040df2b60c04a4519feafe7d846ddbd5a29f16b385e7dc7dcb5a4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.13829 (captured bytes SHA-256 `b4d3fce66be87072d38e6df0a315e38674e1ca96b78427b75f8b99068f66de6c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 396

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

