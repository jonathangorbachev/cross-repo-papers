---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D2638ADD9F88618B
title: "Concentration, Not Uncertainty: Why Targeted Synthetic Data Doesn't Help Camouflaged Object Detection"
authors: ["Akshat Dobhal", "Sanjay Singh"]
year: 2026
doi: "10.48550/arxiv.2610.09807"
doi_type: arxiv-repository-doi
arxiv: "2610.09807v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09807"
latest_url: "https://arxiv.org/abs/2610.09807"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "60cac9ceec15b0e994d3ac5b152535139f0230e6185af73129e3d631fdec481f"
datacite_json_sha256: "50f321f10a879e5d357d4a97b6ee3cf736f4ca4c04809f35184b499ed8a11590"
arxiv_abs_html_sha256: "9c46125a6d1a4834293ea4ecddf17c120b10c54d00c5895de905def25310d2b8"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Concentration, Not Uncertainty: Why Targeted Synthetic Data Doesn't Help Camouflaged Object Detection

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

- `Digest: October 7–8`; ledger line 410; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Concentration, Not Uncertainty: Why Targeted Synthetic Data Doesn't Help Camouflaged Object Detection** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: October 7–8` finding cell (verbatim): Across 103 training runs, uncertainty-targeted synthetic-data allocation does not beat random allocation (decisive gap +0.0024 at eight seeds against a 2sigma bar of 0.0069), while the real signal contributes only +0.0073 of a Cohen's d over a concentration-matched shuffle and -0.0649 against an arbitrary cluster. The separation that makes targeting look effective is reproduced by concentration alone, including an anti-targeted reversal, and 50 of CHAMELEON's 76 images are re-encoded training copies that exact hashing reports as zero overlap. ([full text](https://arxiv.org/pdf/2610.09807v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): A high-value comparator for data-selection studies: any targeted-versus-random comparison must control for concentration, and a null on the endpoint does not license a null on the acquisition signal. The result is bound to LAKE-RED-style COD generation on SINet/SINet-v2 and to a design that could only resolve effects near +0.014. ([full text](https://arxiv.org/pdf/2610.09807v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Uncertainty-based targeting does not outperform random allocation across all runs — 103 training runs (p. 1): "Across 103 training runs,
uncertainty-based targeting does not outperform random allocation."
- The decisive targeting-vs-random gap at eight seeds is about a third of its bar — +0.0024 vs 2sigma = 0.0069 (p. 5): "the gap between the targeted allocation and a random one is +0.0024, about a third of the spread"
- The separation that makes targeting look effective is reproduced by concentration, not direction — real +0.0073 vs arbitrary cluster -0.0649 Cohen's d (p. 7): "the real signal contributes +0.0073 of a
Cohen’s d over its own shuffle"
- The effect size the design had to resolve is the reproduced reference effect — 0.7030 to 0.7172 (+0.0142) (p. 3): "0.7030 → 0.7172, or +0.0142"
- CHAMELEON is mostly training data while the standard overlap check reports none — 50 of 76 images (p. 1): "50 of its 76
images duplicated from training data despite the standard overlap check reporting zero overlap"

- Boundary (search pipeline): Does not show uncertainty guidance cannot work or that targeted selection is never better; the null is bound to LAKE-RED-style COD generation on SINet/SINet-v2 under a pinned schedule, and the study never measured the boundary quantity its acquisition signal was built to move except post hoc. The CHAMELEON contamination is a benchmark-integrity finding, not a claim about the generator or other datasets.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.09807v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.09807
- Versioned PDF: https://arxiv.org/pdf/2610.09807v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-15.xml` (SHA-256 `60cac9ceec15b0e994d3ac5b152535139f0230e6185af73129e3d631fdec481f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09807 (captured bytes SHA-256 `50f321f10a879e5d357d4a97b6ee3cf736f4ca4c04809f35184b499ed8a11590`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 410

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

