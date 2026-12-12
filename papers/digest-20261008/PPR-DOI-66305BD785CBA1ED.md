---
type: paper
provenance: external-literature
paper_id: PPR-DOI-66305BD785CBA1ED
title: "How Much Do Circuits Tell Us? Measuring the Consistency and Specificity of Language Model Circuits"
authors: ["Michael Li", "Nishant Subramani"]
year: 2026
doi: "10.48550/arxiv.2605.08348"
doi_type: arxiv-repository-doi
arxiv: "2605.08348v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.08348"
latest_url: "https://arxiv.org/abs/2605.08348"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: October 7–8
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "82d78e545dd09e75ea56ee554dc287c240ce8987c95243ba2bce5b8291822ee5"
datacite_json_sha256: "1a778661bfbd5b4377eb57129198fe0822cbab765059e11cf9aba4304be56b49"
arxiv_abs_html_sha256: "7fd72fa335c504c26f6e4b00043c92a13ddb4b394cc2ce0e988469232345f907"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# How Much Do Circuits Tell Us? Measuring the Consistency and Specificity of Language Model Circuits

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

- `Digest: October 7–8`; ledger line 443; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **How Much Do Circuits Tell Us? Measuring the Consistency and Specificity of Language Model Circuits** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v3; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Across six tasks and five models, component-level circuits are consistent but not specific (median Reuse@P 88.6% under EAP-IG, specificity gap 0.7 points) while neuron-level circuits are specific but not consistent (Reuse@P 3.9%, specificity gap 29.4 points). EAP-IG and RelP circuits for the same task overlap at only Jaccard 0.23 (component) and 0.16 (neuron). ([full text](https://arxiv.org/pdf/2605.08348v3))
- `Digest: October 7–8` relevance and boundary cell (verbatim): It supplies a direct consistency-and-specificity comparator that a 9D circuit- or feature-based handle must clear, showing necessity tests alone do not license targeted intervention. It tests no intervention itself, so it bounds the description, not a specific downstream method. ([full text](https://arxiv.org/pdf/2605.08348v3))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Component-level circuits reuse the same components across inputs — median Reuse@P 88.6% (EAP-IG) (p. 6): "component-level circuits show high reuse across inputs, with a median Reuse@P of 88.6%"
- Neuron-level circuits mostly do not reuse neurons across inputs — median Reuse@P 3.9% (EAP-IG) (p. 6): "neuron-level circuits show little reuse across inputs, with a median Reuse@P of 3.9%"
- Component-level circuits are not specific to their task — specificity gap 0.7 points (EAP-IG) (p. 8): "along the diagonal (specificity gap of 0.7 points), and just above it for RelP (specificity
gap of 5.4 points)."
- Neuron-level circuits are task-specific — specificity gaps 29.4 and 26.8 points (p. 8): "specificity gaps of 29.4 points for EAP-IG and 26.8 points for RelP"
- The two attribution methods recover largely different circuits — Jaccard 0.23 component / 0.16 neuron (p. 6): "index of only 0.23 at the component level and 0.16 at the neuron level"
- Shared components in Llama-3.2-3B are mostly MLP blocks — 14 of 17 shared components (p. 8): "of which 14 are MLP
blocks and three are attention heads"

- Boundary (search pipeline): It does not test any downstream intervention, so it establishes that circuits are poor descriptions of task-specific computation, not that a given editing, steering or data-selection method fails; it covers models up to 4B and non-generative tasks, so scale and task-complexity extrapolation is unproven; and it does not show an alternative unit that is both consistent and specific.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2605.08348v3` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2605.08348
- Versioned PDF: https://arxiv.org/pdf/2605.08348v3
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-09.xml` (SHA-256 `82d78e545dd09e75ea56ee554dc287c240ce8987c95243ba2bce5b8291822ee5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.08348 (captured bytes SHA-256 `1a778661bfbd5b4377eb57129198fe0822cbab765059e11cf9aba4304be56b49`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 443

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

