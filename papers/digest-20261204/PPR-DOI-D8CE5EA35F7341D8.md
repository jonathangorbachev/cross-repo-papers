---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D8CE5EA35F7341D8
title: "Linear? Representation? Hypothesis?"
authors: ["Benjamin Heinzerling", "Kentaro Inui"]
year: 2026
doi: "10.48550/arxiv.2612.06321"
doi_type: arxiv-repository-doi
arxiv: "2612.06321v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06321"
latest_url: "https://arxiv.org/abs/2612.06321"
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
digest_date: 2026-12-04
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "39958dc30ceb1b9d9beaaa64a554883dc617a23579c897c3915df4638cf56ea4"
datacite_json_sha256: "02614a5325c6f4bb901888be07c14b384b1a6033d8067864fde468b173fc20b6"
arxiv_abs_html_sha256: "dbb95b96112bfd241397438f8d4308d61636768e318788bd4da76358abb6e84b"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Linear? Representation? Hypothesis?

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

- `Digest: December 4`; ledger line 218; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Linear? Representation? Hypothesis?** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): Organizing linear representation hypothesis (LRH) evidence into seven observational and causal claims, the authors find that on Llama-3.1-8B layer-10 addition activations (100 test centroids), scalar and circular probes both reach R2 > .99 (MAE 9.0–9.9 vs. 1.1–1.6), yet across six models and eleven relative layers PLS magnitude probes show 0.53–0.78 mean cosine similarity and about four times higher MAE when transferred across five prompt variants. For causal interventions on Llama-3.1-8B, ablating a rank-41 number-property subspace cuts addition accuracy from 100% to 1.4% (vs. 78% for a shuffled-label control) and parity-question parity edits induce 93/100 contradictions on classification queries (vs. 3/100 random; none for addition-fitted directions), whereas scalar/circular probe edits yield 0% correct counterfactual sums compared with 99.8% for centroid shifts and joint linear prediction outperforms summed per-property edits (77% vs. 0% when targets may recur; 61.9% vs. 51.4% at matched norms on held-out targets). ([full text](https://arxiv.org/pdf/2612.06321v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Methodological framework and warning for mechanistic interpretability and activation steering: high linear decodability neither constrains underlying geometry nor guarantees cross-prompt invariance or causal control, and even a causally necessary subspace requires modeling property interactions rather than summing independent per-property probe edits. Within this excerpt (truncated after §4.2), empirical demonstrations are restricted to synthetic 0–999 integer tasks on Llama-3.1-8B, Qwen3.6-27B, and six models in the prompt-transfer sweep, while Table 1 covers 20 of 30 reviewed studies. ([full text](https://arxiv.org/pdf/2612.06321v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Scalar and circular probes both achieve R2 > .99 on Llama-3.1-8B layer-10 addition activations, while circular probes achieve much lower MAE (1.1–1.6 vs. 9.0–9.9) on unseen integers. — R2 > .99; circular MAE 1.1–1.6 vs. scalar MAE 9.0–9.9 (p. 4): "All four attain R2 > .99, yet mean absolute error (MAE) is 1.1–1.6 for circular probes and 9.0–9.9 for scalar probes (Figure 3c)."
- PLS magnitude probe directions show moderate cross-prompt cosine similarity (0.53–0.78) across six models and eleven relative layers, with roughly 4x higher transfer MAE. — 0.53–0.78 mean cosine similarity (p. 5): "The mean cosine similarities between probe directions range from 0.53 to 0.78 across pairs of prompt variants, with each mean taken over six models and eleven relative layers (Figure 4b, top)."
- Ablating a rank-41 number-property subspace reduces Llama-3.1-8B addition accuracy from 100% to 1.4%, far below the 78% accuracy after removing a shuffled-label control subspace. — 1.4% vs. 78% control accuracy (p. 6): "On addition formulas, accuracy falls from 100% to 1.4% after removing the property subspace, compared with 78% after removing the control."
- Predicting counterfactual addition edits jointly across properties raises exact steering accuracy over summing independent per-property edits from 0% to 77% (recurrent targets) and from 51.4% to 61.9% at matched norms on held-out targets. — 0% to 77%; 51.4% to 61.9% (matched norm, held-out targets) (p. 8): "Exact accuracy rises from 0% to 77% in the comparison in Section 4.2 and from 51.4% to 61.9% at matched edit norms on held-out target values (Appendix G.2)."

- Boundary (search pipeline): Middle sections and appendices (pages 10–25, including the full 30-study survey table, formal definitions, MDL analysis, and full setup details) are omitted from the provided excerpt; number experiments examine synthetic 0–999 tasks mostly on Llama-3.1-8B and Qwen3.6-27B (where Llama's list baseline failed across all properties and Qwen's copying parity edits yielded zero successes); and the 0% vs. 77% joint-predictor comparison did not match edit norms and allowed target values to recur across splits.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.06321v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.06321
- Versioned PDF: https://arxiv.org/pdf/2612.06321v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-03.xml` (SHA-256 `39958dc30ceb1b9d9beaaa64a554883dc617a23579c897c3915df4638cf56ea4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06321 (captured bytes SHA-256 `02614a5325c6f4bb901888be07c14b384b1a6033d8067864fde468b173fc20b6`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.06321.html` (SHA-256 `dbb95b96112bfd241397438f8d4308d61636768e318788bd4da76358abb6e84b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 218

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
