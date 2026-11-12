---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1123AD50BB83ACD9
title: "RAPTOR: Ridge-Adaptive Logistic Probes"
authors: ["Ziqi Gao", "Yaotian Zhu", "Qingcheng Zeng", "Xu Zhao", "Ziqing Wang", "Feng Ruan", "Kaize Ding"]
year: 2026
doi: "10.48550/arxiv.2602.00158"
doi_type: arxiv-repository-doi
arxiv: "2602.00158v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2602.00158"
latest_url: "https://arxiv.org/abs/2602.00158"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v4
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "16b255fc341618c69c57556906aa302d5578d3750cdf9159b43aa425b3599bbe"
datacite_json_sha256: "8adc3ed9f1b9b88febc831ddc5d3ce7fd24eec59c27873785c14894d1c810f97"
arxiv_abs_html_sha256: "45fff7f4b64713fe898928c952c5a8c3afd77fcf1321f9d92a873b1ab65e2127"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# RAPTOR: Ridge-Adaptive Logistic Probes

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

- `Digest: November 10`; ledger line 356; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **RAPTOR: Ridge-Adaptive Logistic Probes** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v4; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The paper proposes RAPTOR, an L2-regularized logistic probe whose validation-tuned ridge strength yields concept vectors from normalized weights, targeting probe accuracy, directional stability under ablation and low training cost rather than accuracy alone. It reports that RAPTOR matches or exceeds strong baselines on instruction-tuned LLMs and human-written concept datasets with competitive directional stability and substantially lower training cost, that downstream steering is demonstrated only qualitatively, and that a Gaussian teacher-student analysis via the Convex Gaussian Min-max Theorem explains how penalty strength mediates accuracy and concept-vector stability. ([abstract](https://arxiv.org/abs/2602.00158))
- `Digest: November 10` relevance and boundary cell (verbatim): Bears directly on the probe-then-steer pipeline: it treats directional stability under ablation and training cost as first-class, which is the distinction between a probe that describes a representation and one that can be used to change behaviour. Abstract-only: no dataset sizes, model scales or steering-effect magnitudes are reported and the steering evidence is explicitly qualitative, so it does not establish that a more accurate or stabler concept vector yields a larger closed-loop effect. ([abstract](https://arxiv.org/abs/2602.00158))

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

- Current record page: https://arxiv.org/abs/2602.00158
- Versioned PDF: https://arxiv.org/pdf/2602.00158v4
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-01.xml` (SHA-256 `16b255fc341618c69c57556906aa302d5578d3750cdf9159b43aa425b3599bbe`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2602.00158 (captured bytes SHA-256 `8adc3ed9f1b9b88febc831ddc5d3ce7fd24eec59c27873785c14894d1c810f97`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 356

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

