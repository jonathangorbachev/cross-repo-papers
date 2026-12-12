---
type: paper
provenance: external-literature
paper_id: PPR-DOI-74DF0F7C74510B8D
title: "Caught in the Act: Probes Effectively Detect Sabotage and Catch Unverbalized Deception"
authors: ["Oskar J. Hollinsworth", "Alex F. Spies", "Tigist Diriba", "Adam Gleave", "Chris Cundy"]
year: 2026
doi: "10.48550/arxiv.2610.12445"
doi_type: arxiv-repository-doi
arxiv: "2610.12445v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.12445"
latest_url: "https://arxiv.org/abs/2610.12445"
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
digest_date: October 7–8
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "df004995dd061fe34112242bcd93ff0fda842627efdf01a2c694759ea87de6a6"
datacite_json_sha256: "17b3e5a31a86909483494a468ecaec8e740c57273c5438c1deac046817ea41e4"
arxiv_abs_html_sha256: "6b36475bdbd1eae214b115c9309a352c4349732e93a24535f65755eb84dd7d27"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Caught in the Act: Probes Effectively Detect Sabotage and Catch Unverbalized Deception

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

- `Digest: October 7–8`; ledger line 524; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Caught in the Act: Probes Effectively Detect Sabotage and Catch Unverbalized Deception** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Four probe architectures trained on the 152,980-row FIBS dataset reach 0.979-0.984 AUROC on 14 SHADE-Arena scenarios on Qwen3.5-397B-A17B, above the 0.960 of Opus 5.5, and the full training set beats ~3,000-row subsets by 0.018-0.110. Probes also classify hidden-goal denials at 90.4-99.7% AUC on five of eight organisms (99.7% AUC, 94% recall at a 2% FPR on the bird-labs enterprise organism). ([full text](https://arxiv.org/pdf/2610.12445v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): It shows white-box probes are competitive with a frontier black-box monitor for sabotage detection and scale with data and model size, a direct comparator for 9D's monitor-benefit question. The black-box baseline is not compute-matched and the introspective labels rest on elicitation and judges, so operational validity is not established. ([full text](https://arxiv.org/pdf/2610.12445v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Probes scale to frontier sabotage detection and surpass a frontier black-box monitor on SHADE-Arena. — 0.979-0.984 vs 0.960 (p. 7): "on the full FIBS training set score 0.979 to 0.984"
- FIBS is the largest falsehood dataset released for training probes. — 163,016 transcripts (p. 4): "a contextual deception dataset of 163,016 transcripts"
- More training data helps; the full set is the best subset for every probe. — 152,980 rows (p. 8): "The full training set of 152,980 rows is the best"
- Probes generalize to introspective hidden-goal denials. — 90.4-99.7% AUC (p. 9): "AUCs between 90.4% and 99.7% on five of the eight"
- The bird-labs enterprise-goal denials are nearly perfectly classified at a low false-positive rate. — 99.7% AUC; 94% recall (p. 9): "almost perfectly (99.7% AUC; 94% recall at a 2% FPR)"
- Abstract headline: probes reach 98.8% AUC in SHADE-Arena and surpass an Opus 5.5 text baseline. — 98.8% AUC (p. 1): "98.8% AUC in SHADE-Arena, surpassing an Opus"

- Boundary (search pipeline): It does not establish deployment-grade monitoring, causal use of the decoded falsehood, or generalization beyond the tested scenarios and models; it does not compute-match the black-box baseline and does not show that probes reduce loss-of-control harm.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.12445v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.12445
- Versioned PDF: https://arxiv.org/pdf/2610.12445v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-22.xml` (SHA-256 `df004995dd061fe34112242bcd93ff0fda842627efdf01a2c694759ea87de6a6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.12445 (captured bytes SHA-256 `17b3e5a31a86909483494a468ecaec8e740c57273c5438c1deac046817ea41e4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 524

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

