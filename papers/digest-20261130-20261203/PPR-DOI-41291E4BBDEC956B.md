---
type: paper
provenance: external-literature
paper_id: PPR-DOI-41291E4BBDEC956B
title: "It's the Writer, Not the Reader: Why Hidden-State Probes of Code Correctness Weaken on Chat-Format Instruct Models"
authors: ["Gaurab Panthee"]
year: 2026
doi: "10.48550/arxiv.2612.01106"
doi_type: arxiv-repository-doi
arxiv: "2612.01106v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.01106"
latest_url: "https://arxiv.org/abs/2612.01106"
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
categories: ["cs.AI", "cs.SE"]
primary_category: "cs.AI"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "898f69b1eda75d968baf035c15d5ca67023bdf8553636355e51d4a2f4184166d"
datacite_json_sha256: "a34f109eb0de66df029afa560c50305d56290d40fc031e3659c0bf5d5530ce09"
arxiv_abs_html_sha256: "fa5f7ccff4a831b8502cddfafb42d72c7ef22425a616595d53222fb9b2e46253"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# It's the Writer, Not the Reader: Why Hidden-State Probes of Code Correctness Weaken on Chat-Format Instruct Models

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

- `Digest: November 30–December 3`; ledger line 332; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **It's the Writer, Not the Reader: Why Hidden-State Probes of Code Correctness Weaken on Chat-Format Instruct Models** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Across six base/instruct pairs from three families (1.5B to 14B) on HumanEval and MBPP, within-task AUROC of hidden-state linear probes for code failure drops from 0.78 to 0.64 on instruct models (10 of 12 comparisons passing a rule fixed in advance), yet cross-reading shows instruct readers detect base-written failures in 12 of 12 comparisons while base readers fail on instruct-written programs in 11 of 12. The signal follows the writer and format rather than missing representations—instruct weights writing in completion format recover 0.74 AUROC versus 0.62 in chat format, surviving type-hint and variable-renaming checks and repeating on Qwen3-8B—because chat-format errors do not surprise readers and probes match the writer's token probability. ([abstract](https://arxiv.org/abs/2612.01106))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Sharp methodological warning for mechanistic interpretability and probe-based verifiers: weak probing on chat models can reflect how the writer formats mistakes rather than absent internal knowledge. Abstract-only: leaves unnamed the three model families, layer/probe hyperparameters, and exact task pass rates beyond noting the gap halves on partially solved tasks. ([abstract](https://arxiv.org/abs/2612.01106))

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

- Current record page: https://arxiv.org/abs/2612.01106
- Versioned PDF: https://arxiv.org/pdf/2612.01106v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-18.xml` (SHA-256 `898f69b1eda75d968baf035c15d5ca67023bdf8553636355e51d4a2f4184166d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.01106 (captured bytes SHA-256 `a34f109eb0de66df029afa560c50305d56290d40fc031e3659c0bf5d5530ce09`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.01106.html` (SHA-256 `fa5f7ccff4a831b8502cddfafb42d72c7ef22425a616595d53222fb9b2e46253`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 332

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
