---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AD1A0C107A33DADA
title: "Attention as In-Context Empirical Bayes: A Two-Stage View via Particle Dynamics"
authors: ["Matthew Smart", "Soumya Ganguly", "Nilava Metya", "Alexandre V. Morozov", "Anirvan M. Sengupta"]
year: 2026
doi: "10.48550/arxiv.2605.29351"
doi_type: arxiv-repository-doi
arxiv: "2605.29351v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.29351"
latest_url: "https://arxiv.org/abs/2605.29351"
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
categories: ["cs.LG", "math.DS", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803"
datacite_json_sha256: "cbc4ee6cf1d10c05a00b6e7b748ba1f27fb4f66193f190d34a7bc5cf9929c8f6"
arxiv_abs_html_sha256: "d0b609998e2a667f586b1e777594236c102db1b298da5a121b28e33d3811a2b4"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Attention as In-Context Empirical Bayes: A Two-Stage View via Particle Dynamics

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

- `Digest: November 10`; ledger line 454; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Attention as In-Context Empirical Bayes: A Two-Stage View via Particle Dynamics** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Shows that minimal attention-only transformers under all-token corruption admit a two-stage empirical Bayes interpretation in which a single attention step computes a kernel-weighted posterior mean with respect to the empirical distribution defined by the context, depth refines that distribution through particle dynamics, and a long-range skip connection carries the noisy input as a query for posterior inference. The authors show that effective denoising emerges without an explicit noise schedule from a fixed kernel bandwidth and a finite integration horizon, and prove posterior-mean recovery for Gaussian priors under sequential asymptotic conditions. ([abstract](https://arxiv.org/abs/2605.29351))
- `Digest: November 10` relevance and boundary cell (verbatim): Offers a statistical reading of depth and of attention residuals as inference over a context-induced energy landscape, which is the kind of structural account the energy-based and attention-inspection threads could borrow rather than a new mechanism to test. Abstract-only: the results are asymptotic and specific to Gaussian priors, and the abstract reports no finite-sample experiment, no check on a trained transformer and no evidence that the interpretation predicts behaviour outside the minimal setting. ([abstract](https://arxiv.org/abs/2605.29351))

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

- Current record page: https://arxiv.org/abs/2605.29351
- Versioned PDF: https://arxiv.org/pdf/2605.29351v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-05.xml` (SHA-256 `1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.29351 (captured bytes SHA-256 `cbc4ee6cf1d10c05a00b6e7b748ba1f27fb4f66193f190d34a7bc5cf9929c8f6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 454

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

