---
type: paper
provenance: external-literature
paper_id: PPR-DOI-ACD80E198F13CEF1
title: "Curating Always-Loaded Context for LLM Agents: A Capacitated Assortment Model with Censored Feedback"
authors: ["Zexuan Liu", "Yuning Yang", "Tiancheng Zhao"]
year: 2026
doi: "10.48550/arxiv.2610.11007"
doi_type: arxiv-repository-doi
arxiv: "2610.11007v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11007"
latest_url: "https://arxiv.org/abs/2610.11007"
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
categories: ["cs.AI", "cs.LG", "math.OC"]
primary_category: "cs.AI"
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "2a992c5b61358232d6334017fde24d5a65e3cc1dd90496743fe916dae2f7445f"
datacite_json_sha256: "32303de634d039eaa3cfed91fe91336cf16a75a1383f7ba1d8c50a2721b1518d"
arxiv_abs_html_sha256: "89e087ff5c06a02d74e12d4d404bb45c8b7d09de3c47b8f3142e9b9a057d323b"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Curating Always-Loaded Context for LLM Agents: A Capacitated Assortment Model with Censored Feedback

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

- `Digest: October 7–8`; ledger line 414; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Curating Always-Loaded Context for LLM Agents: A Capacitated Assortment Model with Censored Feedback** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Abstract-only: the authors model curating an always-loaded agent context file (such as AGENTS.md) as a capacitated assortment problem and prove an upper bound on the optimal file size regardless of the number of candidates, that appending every instruction with positive standalone value can be arbitrarily worse in net value than selecting an optimal subset, and that a token budget limits the loss when the token price is underestimated. Feedback is censored - benefits and harms of loaded instructions are observable while missing instructions generate feedback only when their absence causes harm - and the authors report empirical experiments show irrelevant rules drawn from real context files reduce language-model compliance. ([abstract](https://arxiv.org/abs/2610.11007))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Directly relevant to datapoint-value/selection and to curricula as joint subset decisions (which units to keep under a finite budget) for persistent agent context. Abstract-only: no metrics, sample sizes or comparators are given for the empirical claim, so the size of the compliance drop and the practical validity of the regret bounds are unestablished. ([abstract](https://arxiv.org/abs/2610.11007))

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

- Current record page: https://arxiv.org/abs/2610.11007
- Versioned PDF: https://arxiv.org/pdf/2610.11007v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-18.xml` (SHA-256 `2a992c5b61358232d6334017fde24d5a65e3cc1dd90496743fe916dae2f7445f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11007 (captured bytes SHA-256 `32303de634d039eaa3cfed91fe91336cf16a75a1383f7ba1d8c50a2721b1518d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 414

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

