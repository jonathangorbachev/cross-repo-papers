---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F03AF444766E24EF
title: "Probe Hygiene: Same Hidden States, Opposite Probe Conclusions"
authors: ["Liming Liu"]
year: 2026
doi: "10.48550/arxiv.2612.16903"
doi_type: arxiv-repository-doi
arxiv: "2612.16903v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.16903"
latest_url: "https://arxiv.org/abs/2612.16903"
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
digest_date: 2026-12-11
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6"
datacite_json_sha256: "9a5dd0001043675f71d48babd5dd1989286025dad24ea125368c7810f4f572ab"
arxiv_abs_html_sha256: "9ef4a5856a7c5ac37c1d36bfe8cb7cca4ed89fee989800bdae2b96583a31efee"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Probe Hygiene: Same Hidden States, Opposite Probe Conclusions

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

- `Digest: December 11`; ledger line 157; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Probe Hygiene: Same Hidden States, Opposite Probe Conclusions** · P1
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): Paired label-balanced prompt reversals collapse planted-shortcut probe accuracy from 0.945/0.967/0.913 (Qwen2.5-1.5B/3B/7B reasoning) and 0.758–0.808/0.787 (Qwen/Llama TruthfulQA) on row-random splits to at most 0.009 and exactly 0.000, exposing template tracking missed by semantic grouping. On 6,666 claim-only FEVER rows with Llama-3.1-8B across identical page-disjoint outer folds, changing only the inner validation rule flips the locked-test shift-selection effect from −1.74 to +1.56 points (four-fold one-shift lowers AUROC from ID-only's 0.919 to 0.907, vs. 0.898 for single-inner), and in a fully nested stacker ID-selected activations add +0.9 AUROC points for Llama (over 0.921) and −0.6 for Qwen2.5-7B (over 0.907) on the unseen prompt while lowering balanced accuracy by 1.6–2.5 points. ([full text](https://arxiv.org/pdf/2612.16903v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Essential methodological warning for safety monitoring, truthfulness probing, and interpretability claims: held-out probe accuracy and semantic grouping alone cannot distinguish internal concept encoding from surface-template shortcuts or pipeline-induced multiplicity in selection, readout, and operating points. Scope is bounded to three classification/truthfulness benchmarks across five 1.5B–8B open instruction models, and its erasure and steering checks test narrow forced-choice true/false proxies rather than open-ended generation. ([full text](https://arxiv.org/pdf/2612.16903v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Paired label-balanced prompt reversals collapse planted-shortcut accuracy despite semantic grouping on reasoning and TruthfulQA benchmarks. — <=0.009 reasoning; 0.000 TruthfulQA (p. 4): "paired label-balanced shifts collapse target accuracy to at most 0.009 across all reasoning models and to exactly 0.000 for all TruthfulQA models."
- On identical outer folds of claim-only FEVER with Llama-3.1-8B, switching only the inner validation rule flips the sign of the locked-test shift-selection effect. — -1.74 vs +1.56 points (p. 2): "on FEVER with Llama-3.1-8B, the locked-test benefit of shift-aware selection is −1.74 points under a single-holdout rule and +1.56 points under four-fold averaging on identical outer folds"
- Four-fold inner averaging on Llama-3.1-8B improves native hard accuracy on locked test while lowering AUROC relative to ID-only selection. — BAcc 0.767->0.782; AUROC 0.919->0.907 (p. 5): "Native hard accuracy improves from 0.767 to 0.782 while AUROC falls from 0.919 to 0.907, so the richer inner rule is not simply a better selector uncovering a true advantage."
- In a fully nested text-plus-output stacker on FEVER, adding the selected activation score yields minimal or negative AUROC gains and lowers balanced accuracy on the unseen prompt. — +0.9 Llama / -0.6 Qwen AUROC; -1.6 to -2.5 BAcc (p. 7): "On the test-only prompt it adds +0.9 AUROC points for Llama [+0.5, +1.3] and -0.6 for Qwen [-1.1, -0.2], while balanced accuracy falls by 1.6–2.5 points for both models and both selection objectives"

- Boundary (search pipeline): Probes are deterministic linear classifiers fit on single-run bfloat16 frozen activations; FEVER's main audit repurposes an evidence-grounded NLI task into evidence-free claim-only true/false classification (and the evidence-present case study on 19,998 rows has 0.944–0.950 class prevalence); Qwen2.5-7B picks the identical L28 Ridge-1000 config across all five folds in the main 3-environment audit, limiting comparator diversity; pages 8–24 (main appendix tables) were omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.16903v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.16903
- Versioned PDF: https://arxiv.org/pdf/2612.16903v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-02.xml` (SHA-256 `cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.16903 (captured bytes SHA-256 `9a5dd0001043675f71d48babd5dd1989286025dad24ea125368c7810f4f572ab`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.16903.html` (SHA-256 `9ef4a5856a7c5ac37c1d36bfe8cb7cca4ed89fee989800bdae2b96583a31efee`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 157

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
