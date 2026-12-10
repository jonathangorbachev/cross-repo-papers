---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DF74235C0DE6EAE8
title: "Neuron Populations Exhibit Divergent Selectivity with Scale"
authors: ["Amil Dravid", "Yasaman Bahri", "Alexei A. Efros", "Yossi Gandelsman"]
year: 2026
doi: "10.48550/arxiv.2606.03990"
doi_type: arxiv-repository-doi
arxiv: "2606.03990v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.03990"
latest_url: "https://arxiv.org/abs/2606.03990"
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
categories: ["cs.LG", "cs.CL", "cs.CV"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5805dc584e4e5d782c5819c330c8408422673d43ce71f7a0d3f9690b369c4609"
datacite_json_sha256: "7e448e835ea540930b4faebdad603859939948679a5e2f90127cb032d2a579a3"
arxiv_abs_html_sha256: "06e734485ebc1872676cf970b48cc555b50fb044e73d405b49273d73fb25d330"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Neuron Populations Exhibit Divergent Selectivity with Scale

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

- `Digest: November 30–December 3`; ledger line 291; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Neuron Populations Exhibit Divergent Selectivity with Scale** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Analyzes Rosetta Neurons—neurons with matched activation patterns across independently trained models—in language models up to 30B parameters and vision models up to 5B parameters, finding their count follows a sublinear power law in model size that grows absolutely while shrinking as a share of total neurons. Rosetta Neurons also exhibit a Neuron Polarization Effect, becoming more selective and domain-specialized with scale relative to less-selective non-Rosetta neurons, which the authors illustrate via targeted data filtering for continued pretraining. ([abstract](https://arxiv.org/abs/2606.03990))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Bridges mechanistic interpretability, scaling laws, and mid/continued pretraining by linking cross-model neuron universality to increasing monosemanticity and data selection. Abstract-only: omits model families, fitted power-law exponents, selectivity metric definitions, and quantitative downstream gains from the data-filtering case study. ([abstract](https://arxiv.org/abs/2606.03990))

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

- Current record page: https://arxiv.org/abs/2606.03990
- Versioned PDF: https://arxiv.org/pdf/2606.03990v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-02.xml` (SHA-256 `5805dc584e4e5d782c5819c330c8408422673d43ce71f7a0d3f9690b369c4609`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.03990 (captured bytes SHA-256 `7e448e835ea540930b4faebdad603859939948679a5e2f90127cb032d2a579a3`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2606.03990.html` (SHA-256 `06e734485ebc1872676cf970b48cc555b50fb044e73d405b49273d73fb25d330`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 291

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
