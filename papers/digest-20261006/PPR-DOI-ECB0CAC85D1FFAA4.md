---
type: paper
provenance: external-literature
paper_id: PPR-DOI-ECB0CAC85D1FFAA4
title: "Stability-Shaped Deep Graph Learning"
authors: ["Junyou Zhu", "Langzhou He", "Fenying Cai", "Christian Nauck", "Ping Xiong", "Chao Gao", "Philip S. Yu", "Klaus-Robert Müller", "Jürgen Kurths", "Frank Hellmann"]
year: 2026
doi: "10.48550/arxiv.2610.06344"
doi_type: arxiv-repository-doi
arxiv: "2610.06344v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.06344"
latest_url: "https://arxiv.org/abs/2610.06344"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: October 6
digest_section: "Energy, graphs, spectra, and foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "4e1dae2265b5044fd2c00bb0c98357fdda84cc72af98909dc4a42ae5f2af1900"
datacite_json_sha256: "5880416768ee0f19ec01d93cef1969a95d5fe141b4f7a6b6d37ba94e65badc93"
arxiv_abs_html_sha256: "e8a8401781b37d8ad17214ce6d76847f7126232c001b7ea0e801cd8c8b38a766"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# Stability-Shaped Deep Graph Learning

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label.
> The paper text, tables, figures, methods and results have **not** been audited for this note. The digest row is
> user-supplied triage by the digest author, not evidence and not a quotation from the paper. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- Digest date: October 6; section: Energy, graphs, spectra, and foundations; priority: P1; review depth: targeted full text by digest author
- Digest title: Stability-Shaped Deep Graph Learning
- Digest status/evidence cell: New; v1; targeted full text
- Digest finding: SDGL connects deep graph propagation to a master-stability decomposition and builds diffusion-induced-patterning and near-critical variants. [arXiv 2610.06344v1](https://arxiv.org/html/2610.06344v1) Its near-critical theorem controls the spectral radius of equilibrium-linearized modal Euler maps for a connected graph, positive reaction/diffusion parameters and sufficiently small step size; the plotted depth gain is spectral radius raised to depth. [arXiv 2610.06344v1](https://arxiv.org/html/2610.06344v1)
- Digest relevance and boundary: The decomposition assumes diagonalizability and nonnegative diffusion frequencies, so its local eigenvalue result is not a global nonlinear or nonnormal finite-horizon guarantee. [arXiv 2610.06344v1](https://arxiv.org/html/2610.06344v1) The fetched experimental appendix gives tuned layer/width/dropout/rate values and public splits but does not specify seed counts, a validation-selection protocol or operational enforcement of the theorem's step-size threshold. [arXiv 2610.06344v1](https://arxiv.org/html/2610.06344v1) Before interpreting retained graph variation as useful causal information, compare actual Jacobian-product norms and perturbation transfer with spectral-radius powers under matched width, compute and depth. [arXiv 2610.06344v1](https://arxiv.org/html/2610.06344v1)

The digest's finding and boundary cells are frozen user-supplied triage, reproduced for provenance. They are not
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

- Current record page: https://arxiv.org/abs/2610.06344
- Versioned PDF: https://arxiv.org/pdf/2610.06344v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-05.xml` (SHA-256 `4e1dae2265b5044fd2c00bb0c98357fdda84cc72af98909dc4a42ae5f2af1900`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.06344 (captured bytes SHA-256 `5880416768ee0f19ec01d93cef1969a95d5fe141b4f7a6b6d37ba94e65badc93`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 232

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

