---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B76B58F464DBFDB6
title: "Kerkoporta: Injecting Structured-Output Backdoors in Reasoning Coding Agents"
authors: ["Georgios Syros", "Blake Bullwinkel", "Alina Oprea", "Cristina Nita-Rotaru", "Amanda Minnich", "Xiaodong Liu", "Giorgio Severi"]
year: 2026
doi: "10.48550/arxiv.2611.00138"
doi_type: arxiv-repository-doi
arxiv: "2611.00138v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.00138"
latest_url: "https://arxiv.org/abs/2611.00138"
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
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "a79aa8252de225de09d73232c298068cf5f47196880581c6536902c2fb8656d6"
datacite_json_sha256: "739e1c54bb1edcb2ae4fa2c39fdfe4e1e59de7f98fcafae5e91fb1ed7c07394b"
arxiv_abs_html_sha256: "35bd2e35e4f31917d1ba5b79cb7d4f1b7592d66749b3cdc5e7b2ff84aff31a89"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Kerkoporta: Injecting Structured-Output Backdoors in Reasoning Coding Agents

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

- `Digest: November 30–December 3`; ledger line 455; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Kerkoporta: Injecting Structured-Output Backdoors in Reasoning Coding Agents** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing; prior digest
- `Digest: November 30–December 3` finding cell (verbatim): Kerkoporta injects structured-output backdoors into reasoning coding agents by constructing poison samples, inserting the backdoor via supervised fine-tuning, and recovering utility loss with lightweight reinforcement learning so an in-context trigger elicits an attacker-chosen tool call. Across proprietary and open-source coding harnesses on heavily post-trained open-weight models, the attack reaches up to 96.2% success rate, can bind to one harness or generalize across harnesses, and can outperform clean baselines on standard utility benchmarks. ([abstract](https://arxiv.org/abs/2611.00138))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Demonstrates an agentic post-training safety risk where SFT+RL backdoors hijack tool execution while preserving or exceeding benchmark utility. Abstract-only: names no base models, agent harnesses, utility benchmarks, poisoning budgets, or detection/defense baselines. ([abstract](https://arxiv.org/abs/2611.00138))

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

- Current record page: https://arxiv.org/abs/2611.00138
- Versioned PDF: https://arxiv.org/pdf/2611.00138v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-05.xml` (SHA-256 `a79aa8252de225de09d73232c298068cf5f47196880581c6536902c2fb8656d6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.00138 (captured bytes SHA-256 `739e1c54bb1edcb2ae4fa2c39fdfe4e1e59de7f98fcafae5e91fb1ed7c07394b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.00138.html` (SHA-256 `35bd2e35e4f31917d1ba5b79cb7d4f1b7592d66749b3cdc5e7b2ff84aff31a89`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 455

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
