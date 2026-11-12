---
type: paper
provenance: external-literature
paper_id: PPR-DOI-654EF5A3BCBD4726
title: "Robust Flow Matching under Target Corruption and Label Noise"
authors: ["Mert Can Kurucu", "Erik Englesson", "Hossein Azizpour"]
year: 2026
doi: "10.48550/arxiv.2611.13324"
doi_type: arxiv-repository-doi
arxiv: "2611.13324v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13324"
latest_url: "https://arxiv.org/abs/2611.13324"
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
categories: ["cs.LG", "cs.CV"]
primary_category: "cs.LG"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092"
datacite_json_sha256: "f587f6e8ef43fc85e3dca5a7c956994fc5e3aa4c8a286363de8d16c4eba9dbb5"
arxiv_abs_html_sha256: "de25aa98e44c7fac33b03ae61e41183c4bbc5bafe8e26dbdef5813f4401a3bb2"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Robust Flow Matching under Target Corruption and Label Noise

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

- `Digest: November 11`; ledger line 263; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Robust Flow Matching under Target Corruption and Label Noise** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): Under 20% target corruption on CIFAR-10, OT-FM's FID rises from 2.67 to 73.17 (Gaussian) and 64.73 (salt-and-pepper), while FM-TRS brings these to 2.91 and 3.61. On 2D spirals FM-TRS lowers W2 from 1.199 to 0.434 and MMD from 0.279 to 0.048, about 40% and 63% below FM-DeepGUM. ([full text](https://arxiv.org/pdf/2611.13324v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The score is a corruption detector tied to the generative objective, so it transfers to 9D only as a design pattern: derive the weighting from how the corruption enters the learner's loss, and check the score against known corruption before trusting it. It says nothing about which examples improve a downstream policy or language model. ([full text](https://arxiv.org/pdf/2611.13324v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- 2D segmented spirals under 20% off-manifold target corruption, FM-TRS against OT-FM. — W2 1.199 -> 0.434; MMD 0.279 -> 0.048 (p. 7): "Table 1 shows that, compared with OT-FM, FM-TRS reduces W2 from 1.199 to 0.434 and MMD
from 0.279 to 0.048."
- Size of the FM-TRS advantage over the strongest generic robust-regression baseline on the same 2D target-corruption benchmark. — about 40% lower W2 and 63% lower MMD than FM-DeepGUM (p. 7): "FM-TRS still reduces W2 and MMD by about 40% and 63% relative to
FM-DeepGUM."
- CIFAR-10 with 20% corrupted training images, FID against the clean test distribution. — OT-FM 2.67 clean -> 73.17 (Gaussian) and 64.73 (salt-and-pepper); FM-TRS 2.91 and 3.61 (p. 8): "Table 3 shows that OT-FM is severely degraded under target corruption: FID increases
from 2.67 to 73.17 under Gaussian corruption and to 64.73 under SP corruption. FM-TRS reduces
these values to 2.91 and 3.61, respectively, nearly recovering the clean reference."
- CIFAR-10 under 40% symmetric label noise, class-wise FID and classification accuracy score. — OT-FM CW-FID 11.42 -> 33.10 and CAS 0.938 -> 0.547; FM-CCS at tau = 0.001 CW-FID 16.90 and CAS 0.894 (p. 9): "With 40% symmetric noise, OT-FM’s CW-FID increases from the clean reference of
11.42 to 33.10, while CAS falls from 0.938 to 0.547. FM-CCS substantially reduces this degradation:
with τ = 0.001, CW-FID falls to 16.90 and CAS rises to 0.894."
- Ablation isolating late-biased time sampling from TRS reweighting on 2D target corruption. — late-biased sampling alone W2 1.208 -> 0.970 and MMD 0.281 -> 0.179; full FM-TRS W2 0.441 and MMD 0.049 (p. 21): "Late-biased sampling alone improves over OT-FM, reducing W2 from 1.208
to 0.970 and MMD from 0.281 to 0.179. However, the full FM-TRS method is substantially stronger,
reaching W2 = 0.441 and MMD = 0.049."
- CIFAR-100 under 40% symmetric label noise at both temperatures. — all three class-conditional metrics improve over OT-FM, at 1.44x-1.48x the runtime (p. 10): "Both temperatures improve all three class-conditional metrics over OT-FM, with
1.44×–1.48× the runtime (Table 5)."

- Boundary (search pipeline): Establishes robustness gains on controlled corruptions and noisy-label image benchmarks for flow-matching generative models; it does not show that the residual score identifies valuable datapoints for a discriminative, language or policy learner, nor that downweighted samples are harmful rather than merely hard. The score is a corruption detector, not a value estimate, and no result connects it to downstream task performance.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13324v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13324
- Versioned PDF: https://arxiv.org/pdf/2611.13324v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-28.xml` (SHA-256 `311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13324 (captured bytes SHA-256 `f587f6e8ef43fc85e3dca5a7c956994fc5e3aa4c8a286363de8d16c4eba9dbb5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 263

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

