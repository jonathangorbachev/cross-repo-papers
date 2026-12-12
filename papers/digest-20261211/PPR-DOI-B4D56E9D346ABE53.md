---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B4D56E9D346ABE53
title: "Optimizer State as Implicit Protection Against Catastrophic Forgetting"
authors: ["Pegah Golestaneh", "Simon Lucey", "Hemanth Saratchandran"]
year: 2026
doi: "10.48550/arxiv.2612.16785"
doi_type: arxiv-repository-doi
arxiv: "2612.16785v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.16785"
latest_url: "https://arxiv.org/abs/2612.16785"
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
categories: ["cs.LG"]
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
datacite_json_sha256: "211d77a2d1f31ca5df08edfc005cfc6eed5da0129d9432115c71ed47866c7f97"
arxiv_abs_html_sha256: "58c52a0fb576e27b8833da4855350c9249608aa2688fa8ad9c393fbaa94a7059"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Optimizer State as Implicit Protection Against Catastrophic Forgetting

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

- `Digest: December 11`; ledger line 119; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Optimizer State as Implicit Protection Against Catastrophic Forgetting** · P1
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): Across three-seed task-incremental runs, Ungrafted Shampoo (summed statistics, no EMA or grafting) forgets 1.3% ± 0.1% on Split CIFAR-10 MLPs (vs. 11.1% ± 1.7% Muon, 18.4% ± 3.1% Grafted Shampoo, and 22.1% ± 1.7% AdamW at 84.9%–85.5% learning accuracy), 1.4% ± 0.8% on Split Fashion-MNIST MLPs (vs. 10.6% Muon to 24.9% AdamW), and 24.6%–31.1% at main stable rates on 20-task Split CIFAR-100 ResNet-18 (vs. 51.4%–56.1% for Grafted Shampoo, AdamW, and Muon, and 42.4% for learning-accuracy-matched Muon). Direct state ablations show removing matrix geometry (isotropic reset) or replacing summed statistics with EMA (which alters both scale and geometry) raises forgetting (1.4 to 17.6 and 1.0 to 7.5 on Fashion-MNIST; 24.6 to 41.0 on CIFAR-100), and on pretrained GPT-2 small (124M) fine-tuned across five text-classification datasets Ungrafted Shampoo forgets 12.5–13.9 points versus 21.7–24.1 for Muon and 29.9 for AdamW (15.3 for Grafted Shampoo). ([full text](https://arxiv.org/pdf/2612.16785v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Demonstrates that practical Shampoo heuristics built for single-task speed (EMA and Adam-norm grafting) discard an implicit cross-task memory in summed matrix preconditioners, directly relevant to continual post-training and optimizer design. Sharp boundaries: tested only in task-incremental classification with frozen per-task heads across three seeds (GPT-2 seeds vary only head initialization and minibatch order on fixed subsamples of 1,000 train and 500 test samples per class), Ungrafted Shampoo learns new CIFAR-100 ResNet-18 tasks worse than Grafted Shampoo and standard-LR Muon (66.9%–70.8% vs. 82.6% and 78.9%–79.6%), GPT-2 shows wide variance with small Ungrafted-vs.-Grafted separation (13.9 ± 4.5 vs. 15.3 ± 3.0), and middle appendix sections were omitted from the source text. ([full text](https://arxiv.org/pdf/2612.16785v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Split CIFAR-10 MLP final forgetting across optimizers (three seeds) — 1.3% ± 0.1% vs. 11.1% ± 1.7% (Muon), 18.4% ± 3.1% (Grafted Shampoo), 22.1% ± 1.7% (AdamW) (p. 9): "On CIFAR-10, Ungrafted Shampoo forgets 1.3% ± 0.1%, compared with 11.1% ± 1.7% for Muon, 18.4% ± 3.1% for Grafted Shampoo, and 22.1% ± 1.7% for AdamW (Figure 3)."
- Split CIFAR-100 ResNet-18 (20 tasks of five classes) final forgetting across optimizers — 24.6%–31.1% (Ungrafted Shampoo) vs. 51.4% (Grafted Shampoo), 53.9% (AdamW), 56.1% (Muon) (p. 10): "At its stable rate with the most forgetting, Ungrafted Shampoo forgets 31.1%, and at its rate with the least forgetting, 24.6%; at their learning rates with the least forgetting, Grafted Shampoo, AdamW, and Muon forget 51.4%, 53.9%, and 56.1%, respectively"
- Pretrained GPT-2 small sequential fine-tuning forgetting on five text-classification datasets — 12.5–13.9 points vs. 21.7–24.1 (Muon) and 29.9 (AdamW) (p. 3): "For a pretrained GPT-2 fine-tuned on five text-classification datasets, it forgets 12.5–13.9 points, compared with 21.7–24.1 for Muon and 29.9 for AdamW (see Appendix C.4)."
- Non-increasing historical protection bound under sum accumulation — κt(J) ≤ κs(J) for 0 < s ≤ t (p. 7): "Moreover, κt (J ) is non-increasing under sum accumulation, so the protection of a fixed historical matrix cannot weaken as later gradients are added."

- Boundary (search pipeline): Only evaluates task-incremental learning with separate frozen linear heads and known task identities; uses only three seeds per condition (with GPT-2 seeds varying only head initialization and minibatch order on fixed subsamples of 1,000 train and 500 test samples per class); on CIFAR-100 ResNet-18 Ungrafted Shampoo attains substantially lower learning accuracy (66.9%–70.8%) than Grafted Shampoo (82.6%), AdamW (80.3%), and standard-LR Muon (78.9%–79.6%); on GPT-2 per-seed forgetting variance is large (up to ± 4.5 for Ungrafted Shampoo and ± 8.9 for AdamW) and Grafted Shampoo (15.3 ± 3.0) nearly matches Ungrafted Shampoo (13.9 ± 4.5) with higher final accuracy (60.8 vs. 59.4); Table 14 caption inconsistently states two classes per task instead of five; middle appendix/discussion pages were omitted from the provided text.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.16785v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.16785
- Versioned PDF: https://arxiv.org/pdf/2612.16785v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-02.xml` (SHA-256 `cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.16785 (captured bytes SHA-256 `211d77a2d1f31ca5df08edfc005cfc6eed5da0129d9432115c71ed47866c7f97`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.16785.html` (SHA-256 `58c52a0fb576e27b8833da4855350c9249608aa2688fa8ad9c393fbaa94a7059`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 119

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
