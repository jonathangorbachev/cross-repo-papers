---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BBD0CF8F28044E1D
title: "DepthWorld: 3D World Model for Robot Manipulation"
authors: ["Jai Bardhan", "Josef Sivic", "Vladimir Petrik"]
year: 2026
doi: "10.48550/arxiv.2610.08780"
doi_type: arxiv-repository-doi
arxiv: "2610.08780v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.08780"
latest_url: "https://arxiv.org/abs/2610.08780"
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
categories: ["cs.RO", "cs.AI", "cs.CV"]
primary_category: "cs.RO"
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "eabed87f673deb654fcd50dc75759cbcddef1a448587d8e70a6d424f820120f8"
datacite_json_sha256: "27acc8286999d7eea12c08ca8a68c02f13538d4200b94855a37826ad6dccc856"
arxiv_abs_html_sha256: "fd8e89c9fb1e9c812d9aefa413ea340d519026cd1e8882a249eabf8f364a8d1b"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# DepthWorld: 3D World Model for Robot Manipulation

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

- `Digest: October 7`; ledger line 394; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **DepthWorld: 3D World Model for Robot Manipulation** · P2
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Introduces DepthWorld, a Stable Video Diffusion-based world model that jointly predicts multi-view RGB and depth via spatial latent tiling while leaving the pretrained VAE unchanged, trained on DROID-3D - a calibrated dataset from DROID that pools all episodes collected from the same physical robot with learned stereo depth and a joint factor graph, achieving <0.7 px reprojection error on 90% of episodes for external cameras. The authors report depth supervision improves RGB prediction by +1.48 dB PSNR over an identical RGB-only baseline at equal training budget while simultaneously yielding accurate metric depth for downstream geometric reasoning. ([abstract](https://arxiv.org/abs/2610.08780))
- `Digest: October 7` relevance and boundary cell (verbatim): Relevant to the 9D world-model and robot threads: faithful 3D geometry for policy evaluation, improvement, and planning, with an equal-budget RGB-only ablation isolating the supervision effect. Abstract-only: downstream policy-evaluation and planning results are not quantified, and calibration quality does not by itself establish rollout 3D consistency. ([abstract](https://arxiv.org/abs/2610.08780))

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

- Current record page: https://arxiv.org/abs/2610.08780
- Versioned PDF: https://arxiv.org/pdf/2610.08780v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-08.xml` (SHA-256 `eabed87f673deb654fcd50dc75759cbcddef1a448587d8e70a6d424f820120f8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.08780 (captured bytes SHA-256 `27acc8286999d7eea12c08ca8a68c02f13538d4200b94855a37826ad6dccc856`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 394

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

