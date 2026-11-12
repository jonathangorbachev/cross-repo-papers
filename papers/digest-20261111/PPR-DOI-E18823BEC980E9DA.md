---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E18823BEC980E9DA
title: "Game-Enhanced Embodied Learning with Event and Foresight Pretraining"
authors: ["Lianlei Shan", "Han Jin", "Yaunchao Ma", "Xinpeng Chen", "Linhao Zhou", "Xin Bin"]
year: 2026
doi: "10.48550/arxiv.2611.13819"
doi_type: arxiv-repository-doi
arxiv: "2611.13819v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13819"
latest_url: "https://arxiv.org/abs/2611.13819"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: 2026-11-11
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af"
datacite_json_sha256: "c2ac964084b2fe9ec21ffab6096bdd2a0028e8cd529a705fc3f520482fa236bd"
arxiv_abs_html_sha256: "d48b5310b1b4d5bceeecd880881b2a1812ff6c419b24e133f5e7bfeebd818c01"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Game-Enhanced Embodied Learning with Event and Foresight Pretraining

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

- `Digest: November 11`; ledger line 233; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Game-Enhanced Embodied Learning with Event and Foresight Pretraining** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper studies event-and-foresight pretraining for InternVLA-A1.5, combining recorded keyboard and mouse event prediction with history-conditioned visual supervision through a frozen video model, with coverage-preserving anchor selection over a corpus of 394 recordings across 20 games and an attention mask that keeps teacher-forced future actions out of foresight queries. After the game-pretraining stage, aggregate LIBERO success rises from 85.90% to 90.55%, a gain of 4.65 percentage points, with suite gains of 9.2, 6.8, 0.2 and 2.4 points and a 40-task breakdown of 24 improvements and 10 declines. ([abstract](https://arxiv.org/abs/2611.13819))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a pretraining-data result with the accounting a data program asks for: corpus size, a same-protocol fine-tuning comparison and a task-level breakdown showing the aggregate gain is not uniform. Abstract-only: the authors state the comparison includes additional optimization and does not isolate game data, the two objectives or training variability, so no claim that the game corpus rather than extra compute causes the gain can be made. ([abstract](https://arxiv.org/abs/2611.13819))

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

- Current record page: https://arxiv.org/abs/2611.13819
- Versioned PDF: https://arxiv.org/pdf/2611.13819v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-30.xml` (SHA-256 `ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13819 (captured bytes SHA-256 `c2ac964084b2fe9ec21ffab6096bdd2a0028e8cd529a705fc3f520482fa236bd`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 233

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

