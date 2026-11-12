---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DAE6EB9A38AC119E
title: "Finding and using interpretable latents in a neutrino foundation model with sparse autoencoders"
authors: ["Raphaël Bonnet-Guerrini", "Johann Ioannou-Nikolaides", "Inar Timiryasov", "Vincenzo Piuri"]
year: 2026
doi: "10.48550/arxiv.2608.26090"
doi_type: arxiv-repository-doi
arxiv: "2608.26090v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.26090"
latest_url: "https://arxiv.org/abs/2608.26090"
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
categories: ["astro-ph.HE", "cs.AI", "cs.LG", "hep-ex"]
primary_category: "astro-ph.HE"
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "6271b30bb6d3f7557875a64c1c55b0b1136e72ac305b85d54c2837ab57b2061c"
datacite_json_sha256: "9a8a48d7183f48d0166bfab9d630d69e6bce877f91e25919f1b3c5a860ab50bc"
arxiv_abs_html_sha256: "cad47e6ae493cb16733e97dfffc33002a85e5120e93338209e349ed0d2aae314"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Finding and using interpretable latents in a neutrino foundation model with sparse autoencoders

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

- `Digest: November 9`; ledger line 335; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Finding and using interpretable latents in a neutrino foundation model with sparse autoencoders** · P1
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): In PolarBERT's final-layer CLS state the bright-clean latent zbc reaches held-out AUROC 0.911 (0.79 after matching five nuisance variables), yet zeroing it shifts the direction head by +0.034 deg against +0.024 deg for matched controls. The same coordinates are causal for an uncertainty head trained on that representation, where zeroing zbc shifts predicted log error by M1 = +0.31 (a factor 1.36), and its selector cuts median angular error at 20% efficiency from 20.2 deg for total charge to 3.15 deg. ([full text](https://arxiv.org/pdf/2608.26090v2))
- `Digest: November 9` relevance and boundary cell (verbatim): The paper shows a measurement can improve a decision, but only by training a new head on the same frozen representation; it does not show that an SAE atlas helps the direction task it was extracted from, nor that the uncertainty gain exceeds a black-box regressor on the same target. ([full text](https://arxiv.org/pdf/2608.26090v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The bright-clean read-out zbc (latent 640) discriminates its concept on held-out events, and survives nuisance matching at a lower but passing level. — Held-out AUROC 0.911; 0.79 after matching; minimum control AUROC 0.787 (p. 10): "In the reference dictionary this is latent 640. On the independent validation split, it separates bright-clean events from strongly auxiliary, dim events
with AUROC 0.911,"
- Removing the validated bright-clean read-out leaves the direction head unchanged relative to matched controls. — +0.034 degrees for zeroing zbc versus +0.024 degrees for matched-rate latents, against a 56.4-degree mean-ablation reference (p. 14): "Compared to this, zeroing zbc shifts the angular error
by only +0.034◦ , essentially the same as removing unrelated latents with matched firing rates
(+0.024◦ )."
- The dense brightness-support coordinate zbs is causally necessary for direction reconstruction. — Zeroing zbs raises angular error by 15.0 degrees on clean-bright and 10.9 degrees on clean-dim events (p. 15): "Setting it to
zero increases the direction-head angular error by 15.0◦ on clean-bright events and 10.9◦
on clean-dim events."
- The same clean-side latents are causal for an uncertainty head trained on the frozen representation. — Zeroing zbc shifts predicted log error by M1 = +0.31, multiplying 1 + error/deg by about 1.36 (p. 17): "Zeroing zbc gives M1 = +0.31. This multiplies 1 + ∆ψpred /deg by
approximately e0.31 ≃ 1.36."
- At 20% selection efficiency, total charge is the strongest detector observable and the uncertainty heads are far sharper. — Median angular error 20.2 degrees for total charge versus 3.16 and 3.15 degrees for the linear and MLP heads, from 51.3 degrees unselected (p. 20): "Among the detector-level observables, total charge gives the
strongest selection: retaining the highest-charge 20% of events reduces the median to 20.2◦ ."
- The representation-derived heads retain their advantage at the same efficiency. — At the same 20% efficiency: 3.16 degrees (linear) and 3.15 degrees (MLP) (p. 20): "At the same efficiency, the linear and MLP heads reach 3.16◦ and 3.15◦ , respectively."

- Boundary (search pipeline): Does not establish that SAE features are the mechanisms a head computes with, only that the tested coordinates are or are not causally needed by two specific heads of one model at one layer. The atlas is layer- and architecture-specific, the data are simulated, and the selection improvement is measured against detector observables rather than against the best opaque predictor.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2608.26090v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2608.26090
- Versioned PDF: https://arxiv.org/pdf/2608.26090v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-07.xml` (SHA-256 `6271b30bb6d3f7557875a64c1c55b0b1136e72ac305b85d54c2837ab57b2061c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.26090 (captured bytes SHA-256 `9a8a48d7183f48d0166bfab9d630d69e6bce877f91e25919f1b3c5a860ab50bc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 335

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

