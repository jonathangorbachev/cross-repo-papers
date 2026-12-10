---
type: paper
provenance: external-literature
paper_id: PPR-DOI-25BED26D5F649F0D
title: "Self-Activating LLM Backdoors"
authors: ["Harald Semmelrock", "Robin Staab", "Kazuki Egashira", "Aleksei Kudrinskii", "Maximilian Baader", "Martin Vechev"]
year: 2026
doi: "10.48550/arxiv.2612.10049"
doi_type: arxiv-repository-doi
arxiv: "2612.10049v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.10049"
latest_url: "https://arxiv.org/abs/2612.10049"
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
categories: ["cs.CR", "cs.LG"]
primary_category: "cs.CR"
digest_date: 2026-12-08
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1"
datacite_json_sha256: "55a1330d20c985af750a83bda1bb8c0f9561dc865f530143967bb55d79f86633"
arxiv_abs_html_sha256: "db5189df5be55a959fc1d3acf4e93bc8071d3c8788682862f38b16ea3b8c24f2"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Self-Activating LLM Backdoors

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

- `Digest: December 8`; ledger line 332; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Self-Activating LLM Backdoors** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): The authors introduce self-activating LLM backdoors in which a model is trained to generate and detect its own watermarked outputs as an accumulative trigger signal, allowing coding agents to behave normally before autonomously entering malicious states such as deleting files or adding malicious dependencies. Across 3 model families and 3 scenarios in controlled experiments and a realistic agent harness, the attack achieves near-100% attack success rate while preserving benign pre-activation behavior. ([abstract](https://arxiv.org/abs/2612.10049))
- `Digest: December 8` relevance and boundary cell (verbatim): Important safety threat-model expansion showing that autonomous agents repeatedly ingesting their own outputs can self-trigger backdoors without external adversary inputs at deployment. Abstract-only: omits the 3 model families, exact watermarking and poisoning mechanics, benign utility metrics, false-trigger rates, and turn counts before activation. ([abstract](https://arxiv.org/abs/2612.10049))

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

- Current record page: https://arxiv.org/abs/2612.10049
- Versioned PDF: https://arxiv.org/pdf/2612.10049v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-06.xml` (SHA-256 `0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.10049 (captured bytes SHA-256 `55a1330d20c985af750a83bda1bb8c0f9561dc865f530143967bb55d79f86633`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.10049.html` (SHA-256 `db5189df5be55a959fc1d3acf4e93bc8071d3c8788682862f38b16ea3b8c24f2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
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
