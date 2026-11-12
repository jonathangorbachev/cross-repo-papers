---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A07B46BDAFD89E0C
title: "Provable State Estimation with Recurrent Models"
authors: ["Vincent Andrieu", "Pauline Bernard", "Lucas Brivadis", "Laurent Praly", "Christian Wolf"]
year: 2026
doi: "10.48550/arxiv.2611.09217"
doi_type: arxiv-repository-doi
arxiv: "2611.09217v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09217"
latest_url: "https://arxiv.org/abs/2611.09217"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: "arxiv-preprint; journal-ref: 40th Conference on Neural Information Processing Systems (NeurIPS 2026), Neural Information Processing Systems Foundation, Dec 2026, Paris, France"
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "math.OC"]
primary_category: "cs.LG"
digest_date: 2026-11-09
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341"
datacite_json_sha256: "0cb76f3f972833caca9cfc95be874f9d8e6203934dde5ba6bf103ae7830177f6"
arxiv_abs_html_sha256: "ccde96c705432ffcc07fc91e66159570292db396376e97f15b69ac1e97b492a4"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Provable State Estimation with Recurrent Models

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

- `Digest: November 9`; ledger line 251; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Provable State Estimation with Recurrent Models** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): Framing recurrent models as time discretizations of continuous latent dynamical systems, the paper proves that a contraction condition on the latent flow yields a smooth injective map of the true physical state into latent space and makes the architecture a tunable observer whose error can be driven arbitrarily small at an exponential rate by one scalar gain. It also bounds the MLP complexity needed to decode the latent state and reports that on a real mobile-robot task a provably contracting model outperforms a vanilla GRU with more stable training. ([abstract](https://arxiv.org/abs/2611.09217))
- `Digest: November 9` relevance and boundary cell (verbatim): Contraction is the assumption that would make a latent memory's read stable under repeated rollout, so this supplies a checkable condition rather than an empirical hope. Abstract-only: the guarantees are for the observer model, not for a learned world model trained on pixels, and the empirical comparison is one real robot task without seed or compute matching. ([abstract](https://arxiv.org/abs/2611.09217))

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

- Current record page: https://arxiv.org/abs/2611.09217
- Versioned PDF: https://arxiv.org/pdf/2611.09217v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-15.xml` (SHA-256 `12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09217 (captured bytes SHA-256 `0cb76f3f972833caca9cfc95be874f9d8e6203934dde5ba6bf103ae7830177f6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 251

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

