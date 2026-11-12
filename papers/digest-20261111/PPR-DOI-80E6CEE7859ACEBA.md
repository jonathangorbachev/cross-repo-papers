---
type: paper
provenance: external-literature
paper_id: PPR-DOI-80E6CEE7859ACEBA
title: "From Prediction to Action: Learning Physical Context for Deformable Linear Object Manipulation"
authors: ["Chengxiao Dong", "Alessio Caporali", "Hongyu Lan", "Gianluca Palli"]
year: 2026
doi: "10.48550/arxiv.2611.14274"
doi_type: arxiv-repository-doi
arxiv: "2611.14274v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14274"
latest_url: "https://arxiv.org/abs/2611.14274"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4"
datacite_json_sha256: "76d5d7eaa9a3558099dc6866bb8f2119c1c4b9cbe8c9088b52b65ef71ed68a55"
arxiv_abs_html_sha256: "ebcca19f4a5c16718d5ddf932d4ee7118edae80eff7e3f9815d756a9e14c3172"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# From Prediction to Action: Learning Physical Context for Deformable Linear Object Manipulation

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

- `Digest: November 11`; ledger line 255; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **From Prediction to Action: Learning Physical Context for Deformable Linear Object Manipulation** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): On 470 paired AGX trials, history-conditioned GPF (Hist-FiLM) cuts executed shape error by 0.921 mm (9.9%) over geometry-only GPF, while estimated physical parameters give a 0.436 mm gain whose 95% CI [−0.119, 1.026] includes zero even though they are 0.146 mm more predictive than history. GPF-Geom itself reaches 9.257 mm against 13.782 mm for DLO-DP with 4.05M against 75.66M parameters. ([full text](https://arxiv.org/pdf/2611.14274v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The decoupling is measured on one planar DLO task with one training run per variant, so it is evidence about this backbone rather than a general law that predictive representations fail control. Real-robot evidence is zero-shot over 60 rollouts per controller and has no paired intervals for the prediction table. ([full text](https://arxiv.org/pdf/2611.14274v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Estimated parameters are more predictive than history in simulation, yet their control gain over geometry-only GPF is not detectable — control gain CI includes zero (p. 6): "Although Estimated is more predictive than
Hist in simulation, its control gain over GPF-Geom is not
detectable because the paired confidence interval includes
zero."
- Ground-truth parameters outperform geometry-only prediction by 2.391 mm, and Estimated outperforms Hist by 0.146 mm on held-out transitions — 2.391 mm [2.290, 2.489]; 0.146 mm [0.095, 0.198] (p. 6): "Oracle outperforms None by 2.391 mm (95%
CI [2.290, 2.489]), while Estimated outperforms Hist by
0.146 mm (95% CI [0.095, 0.198])."
- Hist-FiLM reduces executed error by 0.485 mm relative to Estimated-concat, a paired difference whose interval excludes zero — 0.485 mm [0.086, 0.955] (p. 6): "Hist-FiLM also reduces error by 0.485 mm relative to
Estimated-concat (95% CI [0.086, 0.955])."
- In closed-loop simulation, Hist-FiLM reaches the 5 mm threshold in 36% of trials against 25% for GPF-Geom and 20% for DLO-DP — 36% vs 25% vs 20% at 5 mm (p. 7): "Within the 10-action budget, Hist-FiLM reaches 5 mm in
36% of trials, compared with 25% for GPF-Geom and 20%
for DLO-DP."
- GPF-Geom has the lowest executed error with 18.7 times fewer parameters than the DLO-specific diffusion policy — 18.7x fewer parameters (p. 6): "GPF-Geom achieves the lowest executed error while
using 18.7× fewer parameters and substantially lower latency
than DLO-DP."

- Boundary (search pipeline): Does not establish that interaction history helps generally or which properties it encodes, and the authors state the experiments do not isolate the mechanism; the evidence is one planar DLO task with a single training run per variant. Hardware evidence is zero-shot with 60 rollouts per controller, and its prediction table lacks paired intervals, so the sim-to-real reordering is descriptive rather than replicated.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.14274v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.14274
- Versioned PDF: https://arxiv.org/pdf/2611.14274v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-31.xml` (SHA-256 `e67eaba2070d5af3a2dc406a23b0388a22c5227cdccbf70b938aa83cff4648c4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14274 (captured bytes SHA-256 `76d5d7eaa9a3558099dc6866bb8f2119c1c4b9cbe8c9088b52b65ef71ed68a55`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 255

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

