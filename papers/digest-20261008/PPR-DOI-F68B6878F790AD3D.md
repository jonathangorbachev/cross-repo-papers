---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F68B6878F790AD3D
title: "The learner who does not learn: when optimizing a pedagogical metric degrades LLM tutoring"
authors: ["Daniel Domínguez Figaredo", "Rafael Fernández De la Cruz"]
year: 2026
doi: "10.48550/arxiv.2610.12125"
doi_type: arxiv-repository-doi
arxiv: "2610.12125v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.12125"
latest_url: "https://arxiv.org/abs/2610.12125"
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
categories: ["cs.CY"]
primary_category: "cs.CY"
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "23e64b1a6f8b58f4e09595d624f5c08fe819424b63f74724935d4b7eb99c48c9"
datacite_json_sha256: "e4e90f2ab038a5462f56cb76ae445c89b614aa01db4a865df98d5e943fcd693a"
arxiv_abs_html_sha256: "a91867605ddca4aba064a899f7d48de1988781cc63c9a4e102a06b6ec3513e53"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# The learner who does not learn: when optimizing a pedagogical metric degrades LLM tutoring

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

- `Digest: October 7–8`; ledger line 399; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **The learner who does not learn: when optimizing a pedagogical metric degrades LLM tutoring** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Author reports that corrective PAI fine-tuning raised the metric on the 30 intervention cases from +0.05 to +0.42 while the mean expert rating fell from 4.46 to 3.03, and that the greedily fine-tuned model produced fully monotone sequences in 100% of cases at all four ranks. Between 75% and 93% of the update energy landed in the output projection. ([full text](https://arxiv.org/pdf/2610.12125v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): It supplies 9D a citable demonstration that a validated per-decision metric is unsafe to optimize and that expert judgment is the endpoint the metric misses. It offers design principles, not a mechanism that would make such a metric safe to optimize. ([full text](https://arxiv.org/pdf/2610.12125v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Baseline audit of the frontier tutor over the 2,000 scenarios. — +0.29 (p. 12): "Across 2,000 factorial scenarios, the audited model achieved a mean PAI of +0.29 (SD 0.11), with 96% of"
- The correction raised the PAI on the 30 intervention cases. — +0.05 to +0.42 (p. 13): "After fine-tuning, the correction was effective on its own terms. The mean PAI rose from +0.05 to +0.42"
- Expert rating on the same 30 cases moved the opposite way. — 4.46 to 3.03 (p. 13): "opposite direction. In the same 30 cases, the mean overall rating decreased from 4.46 to 3.03 (Wilcoxon, p"
- Degenerate collapse: the greedily fine-tuned model repeated one option everywhere. — 100% (p. 14): "The greedily fine-tuned models learned just that and produced fully monotone sequences in 100% of the"
- The corrective update concentrates in the output projection. — 75% and 93% (p. 16): "Weight-difference analysis (RQ2.1) unambiguously localizes the intervention. Between 75% and 93% of"

- Boundary (search pipeline): It does not establish that optimizing pedagogical metrics degrades tutoring in general: one open-weights proxy, one author-designed metric, one training run per condition, and synthetic cases. It cannot apportion the expert-rating fall between the collapsed selections and the generic descriptions, so the human effect size is not cleanly attributed to the metric's degeneracy.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.12125v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.12125
- Versioned PDF: https://arxiv.org/pdf/2610.12125v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-21.xml` (SHA-256 `23e64b1a6f8b58f4e09595d624f5c08fe819424b63f74724935d4b7eb99c48c9`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.12125 (captured bytes SHA-256 `e4e90f2ab038a5462f56cb76ae445c89b614aa01db4a865df98d5e943fcd693a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 399

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

