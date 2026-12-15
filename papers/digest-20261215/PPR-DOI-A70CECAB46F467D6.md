---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A70CECAB46F467D6
title: "A Unified Kullback--Leibler Divergence Analysis of Generative Diffusion Models via Entropy Production Rate"
authors: ["Han Wu", "Zhiwen Zhang"]
year: 2026
doi: "10.48550/arxiv.2608.02406"
doi_type: arxiv-repository-doi
arxiv: "2608.02406v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.02406"
latest_url: "https://arxiv.org/abs/2608.02406"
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
categories: ["math.NA", "stat.ML"]
primary_category: "math.NA"
digest_date: 2026-12-15
digest_section: "Model dynamics and physics"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "d5c9d56e7606c599d2e79e3ea725ff125b71009e1e81a258099617088ff1096e"
datacite_json_sha256: "45f9064672d92e93f56ac45dc64cdb6e50b266bc4a62ec02c2ccb2d679723413"
arxiv_abs_html_sha256: "e940884386189f38fb5fa15e429fc1759d9c88eaaecc73acf31d720391ad8211"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# A Unified Kullback--Leibler Divergence Analysis of Generative Diffusion Models via Entropy Production Rate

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

- `Digest: December 15`; ledger line 280; section: Model dynamics and physics; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **A Unified Kullback--Leibler Divergence Analysis of Generative Diffusion Models via Entropy Production Rate** · P3
- `Digest: December 15` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Derives an entropy-production-rate identity that decomposes terminal KL divergence across score-based SDEs, probability flow ODEs, flow matching, and stochastic interpolants into initialization, score approximation, and discretization errors. Using strong backward error analysis, the bound establishes a sharp $\mathcal{O}(n h^2)$ Euler-Maruyama convergence rate in dimension $n$ and step size $h$—improving on $\mathcal{O}(n h)$ Girsanov bounds and cutting iteration complexity to $\mathcal{O}(\sqrt{n})$—with numerical experiments confirming the predicted scalings. ([abstract](https://arxiv.org/abs/2608.02406))
- `Digest: December 15` relevance and boundary cell (verbatim): Unifies sampling-error theory across broad ML diffusion and flow-matching methods while tightening dimension and step-size convergence rates. Abstract-only: omits theorem regularity assumptions, score-error constants, and all numerical experiment setups, dimensions, and measured KL errors. ([abstract](https://arxiv.org/abs/2608.02406))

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

- Current record page: https://arxiv.org/abs/2608.02406
- Versioned PDF: https://arxiv.org/pdf/2608.02406v2
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-01.xml` (SHA-256 `d5c9d56e7606c599d2e79e3ea725ff125b71009e1e81a258099617088ff1096e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.02406 (captured bytes SHA-256 `45f9064672d92e93f56ac45dc64cdb6e50b266bc4a62ec02c2ccb2d679723413`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2608.02406.html` (SHA-256 `e940884386189f38fb5fa15e429fc1759d9c88eaaecc73acf31d720391ad8211`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 280

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
