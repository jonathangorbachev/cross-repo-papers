---
type: paper
provenance: external-literature
paper_id: PPR-DOI-92D6F7C0A755DB2F
title: "Likelihood Is Not Sample Quality: Correcting Generative Model Scores for Local Entropy across Text, Images, and Proteins"
authors: ["Francesco Calvanese", "Jorge Fernandez-de-Cossio-Diaz", "Lorenzo Rosset", "Martin Weigt", "Francesco Zamponi"]
year: 2026
doi: "10.48550/arxiv.2612.07252"
doi_type: arxiv-repository-doi
arxiv: "2612.07252v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07252"
latest_url: "https://arxiv.org/abs/2612.07252"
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
digest_date: 2026-12-07
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "6e219904dda2722509bb23ef280299e01b41485126a3d23ae4a8497a2ae100df"
datacite_json_sha256: "96dc1ad20216ce2f72999bf467c263e1e1f1c7054c70b4a6dad0f26994871600"
arxiv_abs_html_sha256: "0e12cdd0d534dd994977b295b042df63ffef9d9012afd72a0e909cbe3267aa55"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Likelihood Is Not Sample Quality: Correcting Generative Model Scores for Local Entropy across Text, Images, and Proteins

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

- `Digest: December 7`; ledger line 255; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Likelihood Is Not Sample Quality: Correcting Generative Model Scores for Local Entropy across Text, Images, and Proteins** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): Calvanese et al. report that valid samples in an MNIST RBM (r = 0.90), CIFAR-10 DDPM (r = 0.86), 1.1B TinyLlama (r = 0.97 truncated; r = 0.998 across 60 prompt means under ancestral sampling), and beta-lactamase DCA (r = 0.95) lie along linear energy–entropy bands, and subtracting a fitted local-entropy proxy F = E − λS_loc shrinks score interdecile ranges from 46.65 to 19.16 (MNIST), 66,336 to 31,275 (CIFAR-10), and 1.38 to 0.29 (TinyLlama). They find F outperforms raw energy E for detecting MNIST digit 1 pixel flips (AUROC 0.98 vs. 0.60), low- and medium-entropy TinyLlama two-word swaps (0.97 vs. 0.55 and 0.96 vs. 0.80), beta-lactamase k = 2–6 mutants (0.72 to 0.87 vs. 0.06 to 0.61), and CIFAR-10 vs. SVHN (0.88 vs. 0.10, though trailing JPEG size at 0.96), while selecting more in-vivo active chorismate-mutase designs across 771 energy-matched pairs (25.6% vs. 4.3%) and 738 entropy-matched pairs (19.8% vs. 7.6%). ([full text](https://arxiv.org/pdf/2612.07252v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Unifies disparate OOD, typical-sampling, and mutational-effect corrections across EBMs, diffusion models, LLMs, and protein Potts models, explaining why likelihood filtering and low-temperature sampling collapse onto low-entropy modes. Its effectiveness depends on proxy quality and λ calibration, offers no gain when raw energy already separates samples (high-entropy TinyLlama AUROC 0.96 vs. 0.98 for E, with locally typical scoring at 0.99) or when visual complexity alone separates datasets (CIFAR-10 vs. SVHN compressed size 0.96 vs. 0.88 for F), and in the visible text multi-seed runs are only reported for the 10-D Gaussian mixture (3 seeds). ([full text](https://arxiv.org/pdf/2612.07252v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Subtracting context-dependent entropy sharply improves corruption detection on low-entropy MNIST digit 1 images while preserving detection on digit 0. — AUROC 0.98 vs. 0.60 (digit 1); 0.95 vs. 0.94 (digit 0) (p. 4): "For corruptions of the low-energy digit “1”, the
AUROC increases from 0.60 using 𝐸 to 0.98 using 𝐹. For
digit “0”, the corresponding increase is smaller, from 0.94
to 0.95."
- Correcting TinyLlama per-token surprisal by mean token-emission entropy collapses the spread across low-, medium-, and high-entropy prompt regimes. — IDR 1.38 to 0.29 (p. 6): "When the uncorrupted continuations from
all three prompt regimes are considered together, the entropy
correction reduces the interdecile range from 1.38 for 𝐸 to
0.29 for 𝐹 (Table 2)."
- On beta-lactamase sequences, local free energy separates k = 7–20 random mutants from natural sequences better than raw Potts energy. — AUROC 0.98–0.99 vs. 0.32–0.87 (p. 8): "For 𝑘 = 7–20, 𝐹
reaches AUROCs between 0.98 and 0.99, compared
with 0.32–0.87 for raw energy."
- Among 771 energy-matched chorismate-mutase designs assayed in vivo, lower-F sequences have higher enzymatic activity than higher-F sequences. — 25.6% vs. 4.3% active (771 pairs) (p. 25): "This gives 771 pairs at matched 𝐸, where lower-𝐹 designs are
active in 25.6% of cases against 4.3% for higher-𝐹 designs
(difference 21.3 percentage points, 95% CI [18.0, 24.5] from a
bootstrap over pairs; Fig. 6)"

- Boundary (search pipeline): Only the synthetic 10-D Gaussian mixture reports multi-seed variation (3 seeds); image/text quality improvements are evaluated via synthetic pixel flips, two-word swaps, or visual inspection rather than downstream task benchmarks; pages 9–22 (including Tables 1–7 and intermediate appendices) are omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.07252v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.07252
- Versioned PDF: https://arxiv.org/pdf/2612.07252v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-02.xml` (SHA-256 `6e219904dda2722509bb23ef280299e01b41485126a3d23ae4a8497a2ae100df`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.07252 (captured bytes SHA-256 `96dc1ad20216ce2f72999bf467c263e1e1f1c7054c70b4a6dad0f26994871600`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.07252.html` (SHA-256 `0e12cdd0d534dd994977b295b042df63ffef9d9012afd72a0e909cbe3267aa55`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 255

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
