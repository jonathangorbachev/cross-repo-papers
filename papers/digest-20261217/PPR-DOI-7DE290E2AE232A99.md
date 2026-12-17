---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7DE290E2AE232A99
title: "The Geometric Origin of Grokking: Accelerating Generalization via Active Structural Reorganization"
authors: ["Kefei Tao", "Zhang Zhang", "Mingze Qi", "Xiaojun Duan"]
year: 2026
doi: "10.48550/arxiv.2612.26251"
doi_type: arxiv-repository-doi
arxiv: "2612.26251v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26251"
latest_url: "https://arxiv.org/abs/2612.26251"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: "arxiv-preprint; journal-ref: Proceedings of the 43rd International Conference on Machine Learning, PMLR 306:119659-119682, 2026"
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-17
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253"
datacite_json_sha256: "0f9c059f925dfaa32063cdc94c06634f859ef26b065328228fe6606fa61c7217"
arxiv_abs_html_sha256: "1de828df6bbc9be957b185413ec85e5a01e9e9b2a596b2d57465ea9afa54ef92"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# The Geometric Origin of Grokking: Accelerating Generalization via Active Structural Reorganization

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

- `Digest: December 17`; ledger line 192; section: Model dynamics and physics; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **The Geometric Origin of Grokking: Accelerating Generalization via Active Structural Reorganization** · P2
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): In a one-layer, 4-head decoder-only Transformer (dmodel = 48) on P = 500 modular addition (26,650 training samples), the authors report that adding reciprocal Value-vector repulsion (R2G Loss) achieves a 73% grokking success rate compared to 60% for Grokfast and 27% for NeuralGrok, while elevating grokking by 80% on P = 499 addition (26,600 samples), 40% and 67% on P = 113 addition (2,650) and multiplication (2,500), 80% on a 2-layer model (3,700), and 67% on 10,000-sample tense inflection. On non-grokking baseline runs, R2G rescues 65% of runs (1882 mean epochs to 90%) versus 55% for Angular-only (2500 epochs) and 45% for Norm-only (2500 epochs), outperforms LayerNorm (60%) and Hyperball (33%) quadratic variants, and preliminary analysis of 9 OLMo-2-1B checkpoints (step 0 to step 1M) finds Layer 0 Pearson correlation between numerical difference and V-vector distance rising from r = -0.006 to 0.453 (step 50K) and 0.750 (step 1M). ([full text](https://arxiv.org/pdf/2612.26251v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Matters for model dynamics and mechanistic interpretability by isolating attention Value-vector angular reorganization—rather than Q/K alignment or radial norm growth—as an actionable geometric bottleneck behind the memorization-to-grokking transition. Sharp boundary: modular arithmetic interventions use 1-to-2-layer models (dmodel = 48) without seed counts or variance reported in Table 1 (with the tense-inflection architecture detailed in Appendix B.1, omitted from the visible excerpt), while the OLMo-2-1B analysis (9 checkpoints across 16 layers) is purely observational without R2G intervention or downstream causal validation. ([full text](https://arxiv.org/pdf/2612.26251v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- R2G promotes non-grokking P = 500 modular addition runs to full grokking under identical data and optimizer conditions. — +73% grokking proportion (40% semi-grokking, 27% memorization, 6% failed) (p. 6): "Under a fixed training dataset of 26,650 samples, R2G loss significantly elevates the proportion of non-grokking runs reaching full grokking by 73%."
- R2G outperforms temporal grokking accelerators Grokfast and NeuralGrok on P = 500 modular addition (26,650 samples). — 73% vs 60% (Grokfast) and 27% (NeuralGrok) (p. 7): "As shown in Figure 8, all three methods improve upon the baseline, yet R2G achieves the highest grokking success rate of 73%, compared to 60% for Grokfast and 27% for NeuralGrok."
- R2G outperforms decoupled Angular-only and Norm-only ablations on rescuing non-grokking runs. — 65% rescue (1882 mean epochs) vs 55% Angular (2500) and 45% Norm (2500) (p. 9): "R2G successfully rescues 65% of the non-grokking runs, outperforming Angular (55%) and Norm (45%)."
- Preliminary OLMo-2-1B checkpoint analysis shows monotonic emergence of numerical V-vector distance correlation during pretraining. — Layer 0 Pearson r: -0.006 (step 0) -> 0.453 (step 50K) -> 0.750 (step 1M) (p. 25): "r = −0.006 (step 0) −→ r = 0.453 (step 50K) −→ r = 0.750 (step 1M)."

- Boundary (search pipeline): Seed counts and uncertainty intervals (standard deviations or CIs) are not reported in the main tables or figures (and Figure 9 axis text is partially illegible); several implementation details (tense-inflection architecture, alpha selection, and perturbation sample sizes in Appendices B and D) are omitted from the provided excerpt; empirical R2G interventions are limited to tiny 1-to-2-layer models, leaving LLM-scale intervention efficacy untested.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.26251v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.26251
- Versioned PDF: https://arxiv.org/pdf/2612.26251v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-02.xml` (SHA-256 `f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.26251 (captured bytes SHA-256 `0f9c059f925dfaa32063cdc94c06634f859ef26b065328228fe6606fa61c7217`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.26251.html` (SHA-256 `1de828df6bbc9be957b185413ec85e5a01e9e9b2a596b2d57465ea9afa54ef92`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 192

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
