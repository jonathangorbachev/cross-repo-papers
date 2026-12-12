---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7DEBF35561BDD437
title: "Do Vision-Language-Action Models Understand Instructions? A Mechanistic Interpretability Study on Language Grounding"
authors: ["Theodor Wulff", "Angelo Cangelosi"]
year: 2026
doi: "10.48550/arxiv.2610.10178"
doi_type: arxiv-repository-doi
arxiv: "2610.10178v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10178"
latest_url: "https://arxiv.org/abs/2610.10178"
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
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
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
datacite_json_sha256: "2d9e29a8e4e14c8cc20b9b7d0ab02fd90f98b2bc4d1a2cc561d1767b12d25804"
arxiv_abs_html_sha256: "690155a38887a3e428cc22d91bff87b1151a0ce2929dd6fee1dd96ba26db4874"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Do Vision-Language-Action Models Understand Instructions? A Mechanistic Interpretability Study on Language Grounding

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

- `Digest: October 7–8`; ledger line 329; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Do Vision-Language-Action Models Understand Instructions? A Mechanistic Interpretability Study on Language Grounding** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: October 7–8` finding cell (verbatim): Attribution and activation patching on the π0.5 and GR00T N1.7 action experts over 10,000 sampled LIBERO-10 steps show directional instruction corruptions drive the largest causal effects while GR00T N1.7's CKA geometry stays comparatively unchanged; attribution patching tracks activation patching for GR00T N1.7 (Pearson r = 0.946) but not for π0.5 (r = 0.089, p = 0.490). ([full text](https://arxiv.org/pdf/2610.10178v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Diagnoses where language enters the action expert but measures flow-matching loss rather than task success or closed-loop benefit, and the two architectures are not matched, so the measurements describe representation rather than improve a decision. ([full text](https://arxiv.org/pdf/2610.10178v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Directional instruction perturbations elicit the largest attribution-patching effects in the early layers of both models — early layers; largest attribution (p. 6): "Directional perturbations elicit the largest attribution effects in the early layers of both π0.5 and GR00T N1.7."
- Attribution patching closely tracks activation patching for GR00T N1.7 — Pearson r = 0.946; Spearman ρ = 0.972 (p. 8): "we observe a strong positive correlation (Pearson r = 0.946, p = 8.26 × 10−49 ; Spearman ρ = 0.972,
p = 2.48 × 10−62 )"
- Attribution patching does not track activation patching for π0.5 — Pearson r = 0.089; Spearman ρ = 0.097 (p. 8): "for π0.5 we find no significant correlation (Pearson r = 0.089,
p = 0.490; Spearman ρ = 0.097, p = 0.448)"
- In GR00T N1.7 directional perturbations give the highest causal effect while CKA geometry is largely unchanged — highest attribution, flat CKA (p. 7): "While directional perturbations yielded the
highest attribution effect, the embedding space remains largely unaffected."
- Size of the LIBERO-10 offline demonstration subset used — 378 episodes; ~101,000 steps (p. 5): "378 episodes, accumulating approximately 101,000 steps across 10 different tasks"

- Boundary (search pipeline): Does not establish any link from these internal measurements to task success, closed-loop benefit or a data/selection decision; the two competing architectures are not separated from each other; and everything is measured on one checkpoint per model under synthetic LIBERO perturbations.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.10178v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.10178
- Versioned PDF: https://arxiv.org/pdf/2610.10178v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-15.xml` (SHA-256 `60cac9ceec15b0e994d3ac5b152535139f0230e6185af73129e3d631fdec481f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10178 (captured bytes SHA-256 `2d9e29a8e4e14c8cc20b9b7d0ab02fd90f98b2bc4d1a2cc561d1767b12d25804`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 329

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

