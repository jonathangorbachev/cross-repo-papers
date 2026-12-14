---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CB5A2806A1723E1B
title: "Reasoning and learning about injected concepts in language models"
authors: ["Samarth Bhargav", "Mirko Bronzi", "Damiano Fornasiere"]
year: 2026
doi: "10.48550/arxiv.2612.17471"
doi_type: arxiv-repository-doi
arxiv: "2612.17471v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17471"
latest_url: "https://arxiv.org/abs/2612.17471"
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
digest_date: 2026-12-14
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c"
datacite_json_sha256: "fbeefa7d065aa7063d00dafce4ce9c4ce1c0bf661a346911f0729f41adc2d2bc"
arxiv_abs_html_sha256: "d7c34fffebf7a211f9c31cdaa2882d6b8bf7c41f32364085dd52f6440822a9d8"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Reasoning and learning about injected concepts in language models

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

- `Digest: December 14`; ledger line 141; section: Mechanistic interpretability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: December 14` paper/priority cell (verbatim): **Reasoning and learning about injected concepts in language models** · P2 †
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): Across five open-weight models given in-context examples of residual-stream steering injections, the paper reports peak held-out-concept 3-class p(correct) of approximately 0.98 (Gemma4-31B), 0.92 (Qwen3-32B), and 0.85 (Qwen3-8B) on magnitude classification versus 0.5–0.6 for Olmo3-7B and Olmo3.1-32B, and 1.00 (Qwen3-32B), 0.79 (Gemma4-31B), and 0.80 (Qwen3-8B) on layer classification (while Olmo3.1-32B had zero selected strength and Olmo3-7B peaked at 0.44), with Gemma4-31B and Qwen3-32B generalizing to unseen magnitudes and Qwen3-32B generalizing across unseen layers. On emotion-gated arithmetic across six emotions, Qwen3-32B and Gemma4-31B reach ≈ 0.95 and ≈ 0.89 accuracy (vs ≈ 0.74 for Olmo3.1-32B and ≈ 0.66 for Qwen3-8B), whereas on amendment successor only Gemma4-31B clears the 0.5 baseline (≈ 0.72 at k = 0 to ≈ 0.74 peak) unless conditioned specifically on anger, where Gemma4-31B reaches approximately 0.98 (and approximately 1.0 on arithmetic). ([full text](https://arxiv.org/pdf/2612.17471v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Relevant to safety auditing and model self-report/introspection research: shows few-shot ICL can elicit generalization to unseen injection magnitudes and depths and conditionally gate downstream behavior on internal steering vectors without explicitly verbalizing them, highlighting both calibration potential and oversight-evasion risks. Sharp boundaries: behavioral gating strengths were calibrated solely on anger, all tests use synthetic one-vs-rest steering injections (zero strength selected for Olmo3.1-32B in layer detection, amendment ICL capped at k = 10, Qwen3-8B used as LLM judge) without testing unperturbed natural activations or mechanistic causes. ([full text](https://arxiv.org/pdf/2612.17471v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Gemma4-31B, Qwen3-32B, and Qwen3-8B reach high peak p(correct) on 3-class magnitude classification while Olmo models remain near chance. — 0.98 (Gemma4-31B), 0.92 (Qwen3-32B), 0.85 (Qwen3-8B) vs. 0.5–0.6 (Olmo) (p. 6): "Peak mean p(correct) is approximately 0.98 for Gemma4-31B, 0.92 for Qwen3-32B, and 0.85 for Qwen3-8B. The Olmo models peak around 0.5–0.6, with Olmo3.1-32B remaining near chance at larger k."
- Qwen3-32B reaches near-perfect layer classification on early/middle/late injections, outperforming Gemma4-31B, Qwen3-8B, and both Olmo models. — 1.00 (Qwen3-32B), 0.79 (Gemma4-31B), 0.80 (Qwen3-8B) (p. 7): "Peak mean p(correct) is approximately 1.00 for Qwen3-32B, 0.79 for Gemma4-31B, and 0.80 for Qwen3-8B. The Olmo models peak at approximately 0.50 and 0.44 for Olmo3.1-32B and Olmo3-7B, respectively."
- On emotion-gated arithmetic pooled across six emotions, Qwen3-32B and Gemma4-31B lead with Olmo3-7B failing to learn the behavior. — ≈ 0.95 (Qwen3-32B), ≈ 0.89 (Gemma4-31B), ≈ 0.74 (Olmo3.1-32B), ≈ 0.66 (Qwen3-8B) (p. 8): "Gemma4-31B and Qwen3-32B lead, reaching ≈ 0.89 and ≈ 0.95 respectively, with Olmo3.1-32B following at ≈ 0.74 and Qwen3-8B at ≈ 0.66. Only Olmo3-7B completely fails to learn the behavior."
- Gemma4-31B achieves much higher amendment-successor accuracy when gating on anger than when averaged across all six emotions. — 0.81 to 0.98 (anger) vs. 0.74 (6-emotion average) (p. 9): "On amendment successor, Gemma4-31B improves from approximately 0.81 zero-shot to a peak of approximately 0.98 with in-context examples, compared with a peak of approximately 0.74 when averaged across all six emotions."

- Boundary (search pipeline): Pages 11–13 (containing part of References and Appendices A–B, including Table 1 of selected injection strengths) were omitted from the excerpt; behavioral tasks rely on an LLM judge (Qwen3-8B, itself an evaluated model) rather than exact-match scoring for amendment summaries; calibrating behavioral injection strengths solely on anger confounds anger vs. six-emotion comparisons; and no control tests whether ICL reports remain faithful on unperturbed natural activations.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17471v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17471
- Versioned PDF: https://arxiv.org/pdf/2612.17471v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-00.xml` (SHA-256 `4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17471 (captured bytes SHA-256 `fbeefa7d065aa7063d00dafce4ce9c4ce1c0bf661a346911f0729f41adc2d2bc`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.17471.html` (SHA-256 `d7c34fffebf7a211f9c31cdaa2882d6b8bf7c41f32364085dd52f6440822a9d8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 141

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
