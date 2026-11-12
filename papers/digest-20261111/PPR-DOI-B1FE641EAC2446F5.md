---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B1FE641EAC2446F5
title: "How Post-Training Influences Verbalized Algorithmic Computation in Language Models"
authors: ["Niall Dalton"]
year: 2026
doi: "10.48550/arxiv.2611.13552"
doi_type: arxiv-repository-doi
arxiv: "2611.13552v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13552"
latest_url: "https://arxiv.org/abs/2611.13552"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5"
datacite_json_sha256: "4fa096a55e3e0669a3617b3c883ba2f5d1928e3e474617feb1e8aa55adb32a1d"
arxiv_abs_html_sha256: "e27dbc838523b14f2c94e8268fb1f055c46708987c06354782f8af7d5ba95b5f"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# How Post-Training Influences Verbalized Algorithmic Computation in Language Models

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

- `Digest: November 11`; ledger line 294; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **How Post-Training Influences Verbalized Algorithmic Computation in Language Models** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): Across Olmo-3-7B-Instruct SFT, DPO and Full (RLVR) checkpoints on multi-digit addition, carry probes are similarly accurate (incoming carry 71.1% for SFT vs 73.8% for Full at the final prompt token, averaged over layers, with the largest carry difference 3.9 percentage points) while probe-direction steering moves the counterfactual preference by only 0.004 nats for SFT and −0.002 for Full, both intervals including zero. Traces written by Full raise exact accuracy at the final location by 7 percentage points for the SFT receiver and 4 points for the Full receiver. ([full text](https://arxiv.org/pdf/2611.13552v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The three checkpoints differ in data and schedule as well as objective, so the paper cannot attribute the change in CoT usefulness to RLVR, and its carry interventions are null rather than evidence that carry is unused. For 9D the value is a comparator showing that probe accuracy and downstream usefulness can move independently, not a method for choosing data. ([full text](https://arxiv.org/pdf/2611.13552v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Carry decodability is similar at the SFT and RLVR checkpoints, not improved by later post-training. — 3.9 percentage points (largest SFT–Full difference across the carry entries, averaged over layers) (p. 18): "Averaged over layers, the largest SFT–Full difference among the carry entries in the table is 3.9 percentage points."
- Steering along the incoming-carry probe direction does not move the counterfactual answer relative to norm-matched orthogonal controls. — 0.004 nats (SFT) and −0.002 nats (Full), both problem-bootstrap intervals include zero (p. 19): "The mean contrast is 0.004 for SFT and −0.002 for Full, and both problembootstrap intervals include zero (Table 7)."
- A learned multidimensional carry subspace also fails to transfer to held-out controlled pairs. — 1.6% (SFT) vs 12.5% (Full) exact counterfactual answers on 64 held-out pairs (p. 5): "On 64 held-out controlled pairs, DAS produced the predicted complete answer in 1.6% of cases for SFT and 12.5% for Full, and did not consistently preserve the other digits (see Section F.2)."
- A reasoning trace written by Full is more useful to every receiver than an SFT or DPO trace of the same problem. — +7 percentage points (SFT receiver) and +4 points (Full receiver) at the final location (p. 20): "At the final location, replacing an SFT trace with a Full trace improves exact accuracy by 7 percentage points for the SFT receiver and by 4 points for the Full receiver."
- Suppressing the two-unit carry episode lowers exact-answer accuracy far below the matched random-pair condition in both SFT and Full. — SFT 92.9% to 57.1% under carry-episode suppression vs 89.3% for random pairs; Full 92.9% to 53.6% vs 78.6% (p. 27): "For SFT, exact-answer accuracy falls from 92.9% without suppression to 57.1% under carry-episode suppression, while the matched random-pair condition reaches 89.3%. For Full, the corresponding rates are 92.9%, 53.6%, and 78.6%."
- In the paired completed-response comparison, Full gains accuracy from using its chain of thought. — +6.2 percentage points; Holm-adjusted p = .034 (p. 4): "Full gains 6.2 percentage points over its Answer Only baseline (adjusted p = .034);"

- Boundary (search pipeline): Does not establish that RLVR causes the change in CoT usefulness, that carry information is causally unused (only that the tested interventions failed), or that probe accuracy predicts accuracy on other tasks; the setting is one model family on addition and subtraction.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13552v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13552
- Versioned PDF: https://arxiv.org/pdf/2611.13552v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-29.xml` (SHA-256 `15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13552 (captured bytes SHA-256 `4fa096a55e3e0669a3617b3c883ba2f5d1928e3e474617feb1e8aa55adb32a1d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 294

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

