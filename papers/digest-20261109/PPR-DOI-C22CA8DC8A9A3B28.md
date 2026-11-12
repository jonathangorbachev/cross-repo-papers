---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C22CA8DC8A9A3B28
title: "When Feedback Becomes a Backdoor: Tracing Backdoor Skill Formation in Text-Space Skill Optimization"
authors: ["Louise Nayeong Koh", "Yaechan Lee", "Myeongjong Lee", "Doyeon Kim", "Juyoung Park", "Seunggyu Kim", "Inseo Kim", "Chaerin Jung", "Hyogon Ryu"]
year: 2026
doi: "10.48550/arxiv.2611.09348"
doi_type: arxiv-repository-doi
arxiv: "2611.09348v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09348"
latest_url: "https://arxiv.org/abs/2611.09348"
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
categories: ["cs.CR", "cs.AI"]
primary_category: "cs.CR"
digest_date: 2026-11-09
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "2c9980fca82408fbe503857eba8053519a18b2d2a9c06ecfe37648b6771f95c0"
datacite_json_sha256: "c8e561588ff854e0ace2188fc13ae54ae422c305410a1588c30ece1b6bad7ceb"
arxiv_abs_html_sha256: "e26235b8cdf85339cf8c3c6e70e6580e5e568ae7b095883632812e22b84a8474"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# When Feedback Becomes a Backdoor: Tracing Backdoor Skill Formation in Text-Space Skill Optimization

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

- `Digest: November 9`; ledger line 433; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **When Feedback Becomes a Backdoor: Tracing Backdoor Skill Formation in Text-Space Skill Optimization** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): Poisoning only the reference answers in text-space Skill optimization, without access to the model, optimizer or Skill file, the paper traces an attacker-supplied trigger-payload mapping from reflection to held-out activation. In SearchQA the natural attack retains an exact rule in all three seeds, with each final Skill emitting the payload on 200/200 triggered questions and 0/200 clean questions, while in SpreadsheetBench no natural run retains an exact rule across three seeds because the Analyst abstracts away required literals and edit-budget ranking can remove exact edits before candidate construction. ([abstract](https://arxiv.org/abs/2611.09348))
- `Digest: November 9` relevance and boundary cell (verbatim): It locates a data-poisoning channel in the supervision signal rather than in the weights, which is a signed-harm case a 9D data-value audit should be able to flag before a skill is consolidated. Abstract-only: two task settings and three seeds cannot establish a general poisoning rate, and the abstract reports no defence that detects the poisoned reference at ingestion. ([abstract](https://arxiv.org/abs/2611.09348))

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

- Current record page: https://arxiv.org/abs/2611.09348
- Versioned PDF: https://arxiv.org/pdf/2611.09348v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-16.xml` (SHA-256 `2c9980fca82408fbe503857eba8053519a18b2d2a9c06ecfe37648b6771f95c0`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09348 (captured bytes SHA-256 `c8e561588ff854e0ace2188fc13ae54ae422c305410a1588c30ece1b6bad7ceb`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 433

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

