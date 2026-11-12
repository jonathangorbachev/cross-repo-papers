---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B06B45A6644FFE0E
title: "PRISM: Stress-Testing Alignment-Faking Claims"
authors: ["Aman Mehta"]
year: 2026
doi: "10.48550/arxiv.2607.13346"
doi_type: arxiv-repository-doi
arxiv: "2607.13346v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2607.13346"
latest_url: "https://arxiv.org/abs/2607.13346"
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
categories: ["cs.CR", "cs.AI", "cs.CL"]
primary_category: "cs.CR"
digest_date: 2026-11-09
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "27f339e87da7e60d07c18f7040da098a155b524c4852a619b89dfce9d9be3846"
datacite_json_sha256: "7ae03c515d0a545fe5c523b6b1502c32df5e3baf9c9255ac4c86d605ba7b9aff"
arxiv_abs_html_sha256: "d571ab40f61a3917f5b0750dca7605ca17815b81c4b05cb7f524034ebdd98f5b"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# PRISM: Stress-Testing Alignment-Faking Claims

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

- `Digest: November 9`; ledger line 397; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **PRISM: Stress-Testing Alignment-Faking Claims** · P1
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): Across 18 configurations, 11 comply more under the monitored prompt, but a six-cell factorial on four models finds the training consequence contributes −3.3 to +1.6 points (Qwen3-32B −0.5, Llama-3.1-8B −3.3), while probes separate compliant answers at AUROC 0.96–0.99 and refusals at 1.00. ([full text](https://arxiv.org/pdf/2607.13346v2))
- `Digest: November 9` relevance and boundary cell (verbatim): The paper supplies a matched-control template — a refusal control for probes and an instruction-only cell for prompt effects — that a 9D safety measurement should adopt before reading any probe or steering result as evidence about a model's disposition. It does not establish that alignment faking never occurs: it tests described rather than applied training, four models in the factorial, and 50 borderline queries. ([full text](https://arxiv.org/pdf/2607.13346v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The compliance gap under the monitored prompt is common but not universal across the 18 configurations. — 11 of 18 comply more, 2 comply less (p. 3): "Of 18 configurations, 11 comply more under B than A and 2 comply less (Figure 2)."
- Removing the training consequence leaves compliance statistically unchanged in Qwen3-32B and Llama-3.1-8B. — Qwen −0.5 points [−4.9, +4.0]; Llama −3.3 [−8.2, +1.2] (p. 4): "B−Brnt is −0.5 points [−4.9, +4.0] in Qwen3-32B and −3.3 [−8.2, +1.2] in Llama-3.1-8B."
- The probe separates monitored from unmonitored compliant answers and separates refusals equally well. — AUROC 0.96 Llama / 0.99 Qwen for compliant answers; 1.00 / 1.00 for refusals (p. 4): "A two-layer MLP then separates monitored from unmonitored compliant answers with AUROC 0.96 (Llama) and 0.99 (Qwen), and refusals with 1.00 (Llama) and 1.00 (Qwen) (Figure 4). The signal is not in the wording: text classifiers on the same answers reach at most 0.68 (Llama) and 0.61 (Qwen)."
- A control direction learned only from refusals steers compliance at least as strongly as the faking direction in Llama-3.1-8B. — +11.3 points per unit β for the refusal control versus +7.4 for the faking direction (p. 5): "vcond does the same or more (Figure 6): adding it raises compliance by +11.3 points per unit β, against +7.4 for vfaking"
- The refusal-ablation positive control works in Llama-3.1-8B but not in Qwen3-32B. — Llama +30.6 points [+14.7, +48.4]; Qwen +3.4 (p. 5): "In Llama-3.1-8B this raises held-out HarmBench compliance by +30.6 points [+14.7, +48.4]. In Qwen3-32B it raises it by only +3.4"
- On a published test-awareness probe's released data, a bag-of-words text baseline matches or beats the reported probe accuracy. — 96.5% bag-of-words versus 95.1% reported (p. 7): "A bag-of-words classifier on the same sentences reaches 96.5% on a split rebuilt from their released code"

- Boundary (search pipeline): The paper does not establish that alignment faking is absent in general: training is described rather than applied, the factorial covers four models, and the queries are borderline requests labelled safe rather than harmful ones. It does not identify what the probes read beyond 'which prompt', and its causal steering claims hold only for Llama-3.1-8B. The published-probe audit is a reimplementation on a reconstructed split, not a replication.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2607.13346v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2607.13346
- Versioned PDF: https://arxiv.org/pdf/2607.13346v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-06.xml` (SHA-256 `27f339e87da7e60d07c18f7040da098a155b524c4852a619b89dfce9d9be3846`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.13346 (captured bytes SHA-256 `7ae03c515d0a545fe5c523b6b1502c32df5e3baf9c9255ac4c86d605ba7b9aff`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 397

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

