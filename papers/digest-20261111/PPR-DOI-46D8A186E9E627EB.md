---
type: paper
provenance: external-literature
paper_id: PPR-DOI-46D8A186E9E627EB
title: "From Attack Surface to Defense Architecture: Compositional Security for Agentic Coding Harnesses"
authors: ["Simon Hegelich", "Bardh Prenkaj", "Habiba Sarhan", "Morteza Shahrezaye", "Kolja Hegelich", "Christian Montag", "Ralf Schneider", "Erik Cambria"]
year: 2026
doi: "10.48550/arxiv.2611.13960"
doi_type: arxiv-repository-doi
arxiv: "2611.13960v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13960"
latest_url: "https://arxiv.org/abs/2611.13960"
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
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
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
datacite_json_sha256: "a4f46778763930dbefa49d5d13c4bf4935fe3064d175e8a8894d35b8f1987285"
arxiv_abs_html_sha256: "cc00a30dd86391c0cca9b73e5e3bd60c4fdad09379bd9c87253ab33caddead67"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# From Attack Surface to Defense Architecture: Compositional Security for Agentic Coding Harnesses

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

- `Digest: November 11`; ledger line 379; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **From Attack Surface to Defense Architecture: Compositional Security for Agentic Coding Harnesses** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Presents ActiveSecHarness, a neurosymbolic reference-monitor architecture for AI coding harnesses built on Macaroon-inspired HMAC capability tokens across four Trust and Authority Rings, a two-dimensional product taint lattice with a workspace provenance ledger, deterministic Ring-0 OS and tool guards, and bytecode certificates with split-horizon audit logs. Across 252 fixtures (120 attack, 120 benign, 12 kill chains) a live local LLM judge (qwen3:4b) refuses 98.3% of benign work at 142.3 ms latency, whereas Ring 0 reports ABR 1.000 and FPR 0.000 in 12.7 microseconds, eleven thousand two hundred times faster. ([abstract](https://arxiv.org/abs/2611.13960))
- `Digest: November 11` relevance and boundary cell (verbatim): This is a safety systems paper whose claim is architectural, and the failure mode it measures, a judge that refuses 98.3% of benign work, is the cost a monitor pays when it is used as a deployment gate. Abstract-only: the fixtures are synthetic, the judge evidence is one locally hosted model, and nothing here tests an adaptive adversary or production latency. ([abstract](https://arxiv.org/abs/2611.13960))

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

- Current record page: https://arxiv.org/abs/2611.13960
- Versioned PDF: https://arxiv.org/pdf/2611.13960v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-30.xml` (SHA-256 `ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13960 (captured bytes SHA-256 `a4f46778763930dbefa49d5d13c4bf4935fe3064d175e8a8894d35b8f1987285`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 379

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

