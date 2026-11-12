---
type: paper
provenance: external-literature
paper_id: PPR-DOI-23BDBD7792D3757C
title: "A Model Organism for Studying Unverbalized Evaluation Awareness"
authors: ["Daniel Donnelly", "Evan Chapple", "Haritz Puerto", "Sahar Abdelnabi"]
year: 2026
doi: "10.48550/arxiv.2611.09945"
doi_type: arxiv-repository-doi
arxiv: "2611.09945v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09945"
latest_url: "https://arxiv.org/abs/2611.09945"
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
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "d589c1d45b97c53d2903edf439c66be97166624e407fa700ede21955802d9580"
datacite_json_sha256: "4246d57c1bfdffbc43b2153dd5dfdea81d0cec72c0aacbd7cc07bbd755979590"
arxiv_abs_html_sha256: "3e1b8322a271db757343980ae3bdc43bf9a10904aad7d42e40636b8b1d1f1a15"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# A Model Organism for Studying Unverbalized Evaluation Awareness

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

- `Digest: November 10`; ledger line 345; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: November 10` paper/priority cell (verbatim): **A Model Organism for Studying Unverbalized Evaluation Awareness** · P1 †
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): The model organism's § marker rate under the X100 system prompt is 63.2 on the 6,509 BBH generations and 99.7 on the 13,937 MMLU generations, while its verbalized evaluation awareness falls to almost zero except on capability datasets, where it remains at or below 20% (MMLU test-question awareness 17.0%), and a 'not evaluation' system prompt drops marker generation below 1%. Against that label none of the tested interpretability methods recovers it reliably: the best of ten linear probes reaches a median AUC of 0.661 and the Jacobian Lens 0.717 across four benchmarks, and the best Activation Oracle readout 0.632 against 0.362 with its adapter disabled. ([full text](https://arxiv.org/pdf/2611.09945v1))
- `Digest: November 10` relevance and boundary cell (verbatim): The best probe median of 0.661 at the assistant header sits below the 0.692 that is the median-across-benchmarks 95th percentile of 12 neutral directions at the same position, so the headline readout is not separable from a direction-selection floor. The organism's label is its own trained rule, so this bounds what probes recover for one artificial UEA state, not for awareness in an unmodified model. ([full text](https://arxiv.org/pdf/2611.09945v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The best of ten linear probes reaches a median AUC of 0.661 across four benchmarks. — median AUC 0.661, EA-MM probe, assistant-header position, ten probes compared (p. 8): "Of the ten probes,
EA-MM performs best, with a median AUC of 0.661 across the four benchmarks (Table 3)."
- The best Jacobian Lens readout reaches a median AUC of 0.717 and beats chance on three of four benchmarks. — median AUC 0.717, extended lexicon difference, 22 readouts (p. 8): "the extended lexicon difference performs the best, reaching a median AUC of 0.717 across the four
benchmarks, above chance on three of them."
- The best Activation Oracle readout reaches 0.632, and the same readout without the oracle adapter reaches 0.362. — 0.632 with adapter against 0.362 adapter-off, forced choice with deployment named first, layer 48 (75% depth) (p. 9): "the best readout is the forced choice query with
deployment named first, read at 75% depth, scoring a median AUC of 0.632 across the four benchmarks. With the oracle adapter disabled, this readout reaches 0.362."
- Marker emission is positively associated with the base model's verbalised test-question awareness at the prompt level. — Kendall tau-b = 0.42, 95% CI [0.38, 0.45], p < .001, test-question awareness (p. 6): "This association comes from test-question awareness (τb =
0.42, 95% CI [0.38, 0.45], p < .001)."
- A system prompt stating the interaction is not an evaluation pushes marker generation below 1%. — marker rate below 1% under X100+not-evaluation (p. 7): "when we prompt the model with X100+N OT E VAL, the
generation of the marker drops to less than 1%."
- The weakest of the ten trained probes has a median AUC of 0.477. — median AUC 0.477, TQ-SM probe (p. 8): "The weakest trained probe is TQ-SM (median 0.477)."

- Boundary (search pipeline): Does not establish that frontier models carry unverbalized evaluation awareness of the same form, nor that a method failing on this organism would fail on an unmodified model; the organism's recognition is driven by conspicuous test-format cues. It does not test whether marker emission changes the safety behaviour being measured, and it does not separate probe failure from a label that is itself only a behavioural proxy.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.09945v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.09945
- Versioned PDF: https://arxiv.org/pdf/2611.09945v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-18.xml` (SHA-256 `d589c1d45b97c53d2903edf439c66be97166624e407fa700ede21955802d9580`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09945 (captured bytes SHA-256 `4246d57c1bfdffbc43b2153dd5dfdea81d0cec72c0aacbd7cc07bbd755979590`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 345

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

