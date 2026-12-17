---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B6647BDA2B51A354
title: "Concession Aversion: Why Skeptical Language Model Personas Reject True Claims"
authors: ["Petr Shipitsin"]
year: 2026
doi: "10.48550/arxiv.2612.25095"
doi_type: arxiv-repository-doi
arxiv: "2612.25095v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.25095"
latest_url: "https://arxiv.org/abs/2612.25095"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-17
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9"
datacite_json_sha256: "865afd9a38a6c924b7408f78374573ba0604333c146336a128b9974de4f4006d"
arxiv_abs_html_sha256: "6e0b5b9738c093d866436cab9dd21e1cd9dfb315218d15eaa1bcbcc2446508c8"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Concession Aversion: Why Skeptical Language Model Personas Reject True Claims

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

- `Digest: December 17`; ledger line 159; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Concession Aversion: Why Skeptical Language Model Personas Reject True Claims** · P2
- `Digest: December 17` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: December 17` finding cell (verbatim): In Gemma-4-31B (base and LoRA), a skeptical persona refutes 59/60 myths yet affirms only 34/60 true Russian claims despite a linear truth readout from prompt states, whereas a tagless checking instruction gives correct spoken stance on 120/120 Russian items for both and 119/120 (base) and 120/120 (LoRA) English items, and replacing the last prompt position across all layers on the BF16 base with the checked-version state achieves 120/120 Russian and 118/120 English items. Spectral-profile weight edits reach at most 203/240 automatic strict score versus 200 for fixed ablation, 196 for base, and 193 for a random mask with no contrast passing Holm correction, while an item audit finds factual errors in 222 of 3,505 stance-positive legacy replies. ([abstract](https://arxiv.org/abs/2612.25095))
- `Digest: December 17` relevance and boundary cell (verbatim): Relevant to mechanistic interpretability and safety as a causal demonstration of dissociation between internal truth representations and persona-induced refusal to concede true claims, contrasting successful activation patching with null weight-edit results. Abstract-only: covers a single Gemma-4-31B model family on 120-item Russian and English sets, omitting claim provenance, linear-probe accuracies, judge identities, and post-intervention explanation factuality rates. ([abstract](https://arxiv.org/abs/2612.25095))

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

- Current record page: https://arxiv.org/abs/2612.25095
- Versioned PDF: https://arxiv.org/pdf/2612.25095v2
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-01.xml` (SHA-256 `c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.25095 (captured bytes SHA-256 `865afd9a38a6c924b7408f78374573ba0604333c146336a128b9974de4f4006d`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.25095.html` (SHA-256 `6e0b5b9738c093d866436cab9dd21e1cd9dfb315218d15eaa1bcbcc2446508c8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 159

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
