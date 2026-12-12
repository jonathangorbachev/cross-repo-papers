---
type: paper
provenance: external-literature
paper_id: PPR-DOI-716C3D313E95BAE2
title: "Thinking is Talking: Looped Transformers Natively Support Latent Communication"
authors: ["Jiaheng Chen"]
year: 2026
doi: "10.48550/arxiv.2612.16395"
doi_type: arxiv-repository-doi
arxiv: "2612.16395v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.16395"
latest_url: "https://arxiv.org/abs/2612.16395"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-11
digest_section: "Pre-training"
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
datacite_json_sha256: "6289e78649fe2a83ee18a4774b90892ff149973079778cc95c3c174373c2a80d"
arxiv_abs_html_sha256: "2118dd61272d4ef97fd85db4869ea0a86b2e738a3d08da0bece03474a0719128"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Thinking is Talking: Looped Transformers Natively Support Latent Communication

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

- `Digest: December 11`; ledger line 117; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Thinking is Talking: Looped Transformers Natively Support Latent Communication** · P1
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): Across 256-question private-evidence RACE and MCTest evaluations without additional training or alignment, the author reports that transferring hidden states at native recurrent boundaries allows frozen Ouro-2.6B to reach 89.94% and 97.56% accuracy (vs. 91.41% and 97.66% full-text) with a cross-depth message-gain standard deviation of 1.12 pp on RACE, whereas Qwen3-4B drops to 72.75% and 72.56% with 14.87 pp cross-depth variation on RACE. On 64 ARC-C and GSM8K questions with Ouro-2.6B-Thinking, NLC-Generated achieves top accuracy (95.31% and 98.44% vs. 89.06% and 96.88% single-model), while NLC-Direct matches LatentMAS (90.63% and 96.88%) using 10.62% fewer generated tokens than single-model reasoning and 14.87% less GPU time than LatentMAS. ([full text](https://arxiv.org/pdf/2612.16395v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Establishes an architectural link between recurrent interfaces and zero-shot latent communication: additive recurrence (Dory-4B) transfers via dynamic states (26.76 pp RACE gain) while projective recurrence (Huginn-3.5B) yields 0.00 pp state-only gain and relies on input anchors, and matched suffix-compute controls confirm Ouro-1.4B's depth stability (σG = 1.14 vs. 13.26 pp for Qwen3-1.7B). Key boundaries are that matching post-injection block counts reduces Ouro-1.4B's mean gain to 1.56 pp, state exchange is tested only between identical frozen-weight instances (not heterogeneous models), and collaborative reasoning is evaluated on 64 questions per task on ARC-C and GSM8K. ([full text](https://arxiv.org/pdf/2612.16395v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Controlled two-hop mapping transfer accuracy on 128 held-out queries for Ouro-1.4B — 88.28% vs. 89.84% full-text (p. 4): "On 128 held-out queries, Ouro-1.4B achieves 88.28% accuracy after a single sender iteration, close to the full-text accuracy of 89.84%."
- Cross-depth stability under approximate suffix-compute matching on RACE — σG = 1.14 vs. 13.26 pp; Gmin = 12.50 vs. 0.39 pp (p. 5): "Ouro and Qwen achieve similar mean gains (14.06 vs. 15.43 pp), but markedly different cross-depth standard deviations (1.14 vs. 13.26 pp; paired difference: −12.12 pp, 95% CI [−15.67, −8.32]) and worst-depth gains (12.50 vs. 0.39 pp)."
- Additive recurrence (Dory-4B) supports stable state-only transfer on RACE — G = 26.76 pp, σG = 0.65 pp (p. 6): "Under state-only transfer (Figure 7), Dory’s additive recurrence supports stable communication, achieving a mean gain of 26.76 pp and a cross-depth standard deviation of 0.65 pp on RACE."
- NLC-Direct reduces generated tokens while improving overall reasoning accuracy over single-model baseline — 10.62% fewer tokens (p. 8): "Remarkably, NLC-Direct improves overall reasoning accuracy while generating 10.62% fewer tokens than single-model reasoning, without increasing GPU time."

- Boundary (search pipeline): Only identical frozen-weight instances are tested (no cross-architecture or heterogeneous-model transfer); matching post-injection block counts reduces Ouro-1.4B mean gain to 1.56 pp; collaborative reasoning uses only 64 sampled questions per benchmark (from ARC-C validation and GSM8K training sets) with a single fixed seed and manual extraction-error fixes; HotpotQA/QASPER runs use only 32 questions.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.16395v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.16395
- Versioned PDF: https://arxiv.org/pdf/2612.16395v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-02.xml` (SHA-256 `cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.16395 (captured bytes SHA-256 `6289e78649fe2a83ee18a4774b90892ff149973079778cc95c3c174373c2a80d`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.16395.html` (SHA-256 `2118dd61272d4ef97fd85db4869ea0a86b2e738a3d08da0bece03474a0719128`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 117

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
