---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FF968FAE8C2363F6
title: "Strong Post-Training from Permissive, Reasoning-Dominant, Web-Scale Pretraining"
authors: ["Ali Elganzory", "Harsh Raj", "Marianna Nezhurina", "Victor May", "Van Khue Nguyen", "David Salinas", "Huu Nguyen", "Jenia Jitsev"]
year: 2026
doi: "10.48550/arxiv.2612.10296"
doi_type: arxiv-repository-doi
arxiv: "2612.10296v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.10296"
latest_url: "https://arxiv.org/abs/2612.10296"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-08
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59"
datacite_json_sha256: "cdeec0111270e18dd70e524d954e7a738ec5b490e6352aa4facde54d49b3dba7"
arxiv_abs_html_sha256: "6c62043af1030f02cfbe6271288a529352ccd96a641f0c05ab382045e2b3dd65"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Strong Post-Training from Permissive, Reasoning-Dominant, Web-Scale Pretraining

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

- `Digest: December 8`; ledger line 161; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Strong Post-Training from Permissive, Reasoning-Dominant, Web-Scale Pretraining** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Across 1.7B models pretrained on 300B tokens under a fixed recipe, front-loading a 175B-token instruction and reasoning subset (42.1% and 45.0% of tokens) raises the 11-task reasoning suite average across all twenty-four dataset, context-length, and stage (base, Tulu3 SFT, and DPO) combinations by 9.8 to 20.1 points (q < 0.001), with enriched permissive mixtures (MixtureVitae, Comma0.1) leading enriched non-permissive ones (Nemotron-CC-HQ, FineWeb-Edu) by 3.0 to 5.1 points at 16K after SFT and DPO while trailing by 5.5 to 9.6 points on 16K base language understanding. After 30K-sample OpenThoughts3 reasoning SFT from Tulu3 SFT checkpoints, MixtureVitae gains +10.7 points (23.4 to 34.1) and enriched references gain +13.3 to +15.8 points whereas unenriched references drop by -4.0 to -1.3 points, and excluding OpenThoughts3 from MixtureVitae pretraining cuts direct 16K reasoning SFT gains by +5.9 suite points (+1.7 vs. +7.6) and +14.5 MATH500 points. ([full text](https://arxiv.org/pdf/2612.10296v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Establishes at 300B-token pretraining scale that pretraining composition—specifically front-loading reasoning and instruction traces—governs whether subsequent SFT and reasoning SFT succeed and enables permissive corpora to match or exceed non-permissive references on post-trained reasoning. Sharp boundaries: every comparison uses single pretraining checkpoints (three decoding seeds measure evaluation variance only), omits RLVR, tests 1.7B scale (plus a 0.4B crosscheck), leaves a 5.5 to 9.6 point general language gap on permissive mixtures, and suffers substantial benchmark overlap (211/500 MATH500, 199/369 LiveCodeBench in MixtureVitae's reasoning pool, and 46.0 to 66.4% question overlap in alternative SFT corpora) plus 62.4% target truncation in OpenThoughts3. ([full text](https://arxiv.org/pdf/2612.10296v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Front-loading the instruction and reasoning subset improves post-training reasoning suite average across all 24 factorial combinations — +9.8 to +20.1 points (q < 0.001) (p. 6): "Adding the instruction and reasoning subset to the pretraining mixture raises the reasoning suite average in all twenty-four combinations of pre-training dataset, context length and stage, by 9.8 to 20.1 points, with every interval excluding zero"
- At matched front-loading, permissive mixtures lead non-permissive ones on 16K reasoning after SFT and DPO — +3.0 to +5.1 points (q < 0.001) (p. 7): "With the subset in every mixture, both permissive pre-training datasets lead both non-permissive ones at 16K after SFT and after DPO, by 3.0 to 5.1 points (q < 0.001)"
- OpenThoughts3 reasoning SFT yields large gains on all three enriched reference mixtures while unenriched mixtures decline — +13.3 to +15.8 points (p. 7): "Starting from the factorial’s Tulu3 SFT checkpoints, reasoning SFT on OpenThoughts3 raises the suite average of all three enriched reference mixtures, by +13.3 to +15.8 points with every interval above zero (Table 2)."
- Excluding OpenThoughts3 from MixtureVitae pretraining substantially reduces subsequent 16K reasoning SFT gains — -5.9 suite points; -14.5 MATH500 points (p. 8): "Excluding OpenThoughts3 reduces the suite average gain by +5.9 points [+2.2, +9.9] and the MATH500 gain by +14.5 [+10.9, +18.4]."

- Boundary (search pipeline): Single pretraining checkpoint per factorial cell prevents separating mixture effects from pretraining run-to-run variance; unenriched reference declines under OT3 coincide with 53.2% to 100.0% hitting the generation limit alongside 62.4% OT3 target truncation; and heavy overlap between MV's pretraining reasoning pool and alternative reasoning SFT corpora (46.0% to 66.4%) plus un-removed overlap in aggregate coding scores prevents isolating pure unseen-question generalization.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.10296v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.10296
- Versioned PDF: https://arxiv.org/pdf/2612.10296v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-07.xml` (SHA-256 `6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.10296 (captured bytes SHA-256 `cdeec0111270e18dd70e524d954e7a738ec5b490e6352aa4facde54d49b3dba7`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.10296.html` (SHA-256 `6c62043af1030f02cfbe6271288a529352ccd96a641f0c05ab382045e2b3dd65`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 161

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
