---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E92EEE2B1E6E177F
title: "Trident: A Tri-LLM Architecture for Securing Dynamic Agentic AI Systems"
authors: ["Vishnu Asutosh Dasu", "Lilit Avetisyan", "Jorge Guajardo", "Gang Tan"]
year: 2026
doi: "10.48550/arxiv.2611.35150"
doi_type: arxiv-repository-doi
arxiv: "2611.35150v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.35150"
latest_url: "https://arxiv.org/abs/2611.35150"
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
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e"
datacite_json_sha256: "faf1156629f89f95aa52f19d1485821476d03c7d39a3545611d7fcbb9f82b287"
arxiv_abs_html_sha256: "986e664332646c770038da74cc72b986f84c19a213e1cb413995d971c2c866e2"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Trident: A Tri-LLM Architecture for Securing Dynamic Agentic AI Systems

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

- `Digest: November 30–December 3`; ledger line 460; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Trident: A Tri-LLM Architecture for Securing Dynamic Agentic AI Systems** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): TRIDENT splits an agent across three LLMs—a Planner-LLM isolated from raw untrusted text, an unprivileged Data-LLM, and a Policy-LLM—governed by a deterministic reference monitor that meters untrusted influence (beta) and feedback (sigma), with Lean-checked proofs showing attackers can select among at most 2^{beta+sigma} observable traces while every executed call satisfies the root policy. Evaluated across four models on AgentDojo and ReplanInject against adaptive attacks, TRIDENT completes 54% to 74% of ReplanInject tasks under attack—more on average than any evaluated defense—with no tested attack succeeding under a human in the loop. ([abstract](https://arxiv.org/abs/2611.35150))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Relevant to agentic safety and prompt-injection defense, pairing architectural privilege separation with formally verified information-flow bounds on dynamic replanning. Abstract-only: omits AgentDojo pass/attack numbers, baseline defense identities and scores, model names, and the latency or token overhead of three-LLM execution. ([abstract](https://arxiv.org/abs/2611.35150))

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

- Current record page: https://arxiv.org/abs/2611.35150
- Versioned PDF: https://arxiv.org/pdf/2611.35150v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-07.xml` (SHA-256 `ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.35150 (captured bytes SHA-256 `faf1156629f89f95aa52f19d1485821476d03c7d39a3545611d7fcbb9f82b287`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.35150.html` (SHA-256 `986e664332646c770038da74cc72b986f84c19a213e1cb413995d971c2c866e2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 460

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
