---
type: paper
provenance: external-literature
paper_id: PPR-DOI-813FC76B4DBEB5BD
title: "Suppressed or Absent? A Statistical Test for Language Model Unlearning"
authors: ["Xin Zhang", "Linpeng Sun", "Victor S. Sheng"]
year: 2026
doi: "10.48550/arxiv.2611.40372"
doi_type: arxiv-repository-doi
arxiv: "2611.40372v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.40372"
latest_url: "https://arxiv.org/abs/2611.40372"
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
categories: ["cs.CL", "cs.LG", "stat.ML"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "de93e5c8823518e8a6a0592a2f880574f4617481ad6d6a425821c9872b8e3ccb"
datacite_json_sha256: "fbbf2de0acc4337db16c134944a68d9547f53ac1fe2b7ddc801b1255811bb50a"
arxiv_abs_html_sha256: "b62c7a191431343b25d13f1e81577ca00f9836abb38a887e575ef0b72cc2fa1a"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Suppressed or Absent? A Statistical Test for Language Model Unlearning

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

- `Digest: November 30–December 3`; ledger line 429; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Suppressed or Absent? A Statistical Test for Language Model Unlearning** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v2; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Formalizes knowledge absence relative to non-forgotten training data and introduces a statistical audit that fine-tunes on a few forgotten facts to test whether held-out recovery exceeds data-implied chance at a bounded false alarm rate, while proving a strict hierarchy across output, representation, and edit audits. On Gemma 3 and Llama 3.2 (one to four billion parameters) trained on fictional medical facts and Wikidata, the test flags every unlearned model—even when unperturbed outputs hide the knowledge—while rarely flagging unexposed controls. ([abstract](https://arxiv.org/abs/2611.40372))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Rigorous safety evaluation method for LLM unlearning that distinguishes genuine removal from reversible surface suppression. Abstract-only: omits exact false-positive and detection rates, audit fine-tuning budgets, tested unlearning algorithms, and estimation errors for Wikidata chance baselines. ([abstract](https://arxiv.org/abs/2611.40372))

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

- Current record page: https://arxiv.org/abs/2611.40372
- Versioned PDF: https://arxiv.org/pdf/2611.40372v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-14.xml` (SHA-256 `de93e5c8823518e8a6a0592a2f880574f4617481ad6d6a425821c9872b8e3ccb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.40372 (captured bytes SHA-256 `fbbf2de0acc4337db16c134944a68d9547f53ac1fe2b7ddc801b1255811bb50a`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.40372.html` (SHA-256 `b62c7a191431343b25d13f1e81577ca00f9836abb38a887e575ef0b72cc2fa1a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 429

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
