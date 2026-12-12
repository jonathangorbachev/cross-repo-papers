---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CB67023BD9751B3D
title: "Juno: Taming Predictive Latents for Vision-Language-Action Models"
authors: ["Yuchen Zhu", "Chenyi Xu", "Yulin Zhang", "Gang Xu", "Wentao Zhu"]
year: 2026
doi: "10.48550/arxiv.2610.09940"
doi_type: arxiv-repository-doi
arxiv: "2610.09940v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09940"
latest_url: "https://arxiv.org/abs/2610.09940"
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
categories: ["cs.RO", "cs.CV"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "60cac9ceec15b0e994d3ac5b152535139f0230e6185af73129e3d631fdec481f"
datacite_json_sha256: "5b14e79acf49c32aa207c95363b0f3164c9f6403b5cf8eae30dd42da9920ec4d"
arxiv_abs_html_sha256: "9347ef89f73890186114967af8912731b8cffab929cd7f6bdf77e0a5567a6ef9"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Juno: Taming Predictive Latents for Vision-Language-Action Models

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

- `Digest: October 7–8`; ledger line 301; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Juno: Taming Predictive Latents for Vision-Language-Action Models** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: October 7–8` finding cell (verbatim): Juno raises SimplerEnv average success from 60.9% to 68.5% over Qwen3GR00T and to 72.7% with test-time adaptation, and on a real arm reports 100% (20/20) in-domain and 70-75% under background, height and object shifts where the baseline reports 0/20. A leave-one-out ablation drops to 53.9% when patch fusion is removed, below the base VLA (60.9%). ([full text](https://arxiv.org/pdf/2610.09940v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): A direct comparator for 9D's JEPA-in-VLA and failure-aware adaptation work, but the gains are not separated from additional deployment interactions and the real-robot evidence is one task and one seed. ([full text](https://arxiv.org/pdf/2610.09940v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- SimplerEnv average success over Qwen3GR00T — 68.5 (p. None): "On SimplerEnv, Juno raises average success from
 60.9 % 60.9\% to 68.5 % 68.5\% over Qwen3GR00T, the strongest baseline"
- RoboCasa-GR1 average success — 59.6 (p. None): "Juno achieves 59.6 % 59.6\% average success, improving on Qwen3GR00T
( 47.8 % 47.8\% ) by 11.8 11.8 points"
- Real-robot in-domain success vs baseline — 20 trials (p. None): "In the in-domain condition, Juno succeeds in all 20 trials
( 100 % 100\% ), whereas the baseline succeeds in 8 of 20 ( 40 % 40\% ), a gap of
 60 60 percentage points"
- Real-robot baseline under accumulated shifts — 0 of 20 trials (p. None): "The baseline collapses to 0 of 20 trials in all three shifted
conditions, despite reaching 40 % 40\% in domain."
- Ablation: removing patch fusion — 53.9 (p. None): "Removing fusion alone causes the largest
drop ( 53.9 % 53.9\% ), even below the base VLA"
- Juno-TTT recovery under Gaussian observation noise — 65 (p. None): "Gaussian observation noise, the frozen
policy retains only 40 % 40\% success, and Juno-TTT recovers it to 65"

- Boundary (search pipeline): Does not establish that the JEPA latents, rather than the extra training data and deployment interactions, cause the reported gains: no compute-matched control isolates the JEPA contribution, no per-datapoint or per-transition value is estimated, and one real-robot task plus one seed prevent replication claims.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.09940v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.09940
- Versioned PDF: https://arxiv.org/pdf/2610.09940v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-15.xml` (SHA-256 `60cac9ceec15b0e994d3ac5b152535139f0230e6185af73129e3d631fdec481f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09940 (captured bytes SHA-256 `5b14e79acf49c32aa207c95363b0f3164c9f6403b5cf8eae30dd42da9920ec4d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 301

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

