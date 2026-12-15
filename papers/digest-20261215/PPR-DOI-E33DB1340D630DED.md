---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E33DB1340D630DED
title: "Diagonal State Space Models Are Rational Dictionaries: Closed-Form Orthogonalization Removes Kernel-Bank Collapse"
authors: ["Xiao Liu", "Jiaxiang Liu", "Junbin Gao", "Yujie Wu", "Changshuo Wang", "Prayag Tiwari", "Liming Zhang", "Mingkun Xu"]
year: 2026
doi: "10.48550/arxiv.2612.21828"
doi_type: arxiv-repository-doi
arxiv: "2612.21828v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21828"
latest_url: "https://arxiv.org/abs/2612.21828"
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
digest_date: 2026-12-15
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c"
datacite_json_sha256: "7ad025ea5c673bad8843f1f812a544be511425e250c48218bd8065c430be2871"
arxiv_abs_html_sha256: "cc4aec124d8aaaf79a40359d01f543c8fb5c8b7e21f97dd5642ba95d2b5e601e"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Diagonal State Space Models Are Rational Dictionaries: Closed-Form Orthogonalization Removes Kernel-Bank Collapse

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

- `Digest: December 15`; ledger line 127; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Diagonal State Space Models Are Rational Dictionaries: Closed-Form Orthogonalization Removes Kernel-Bank Collapse** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Identifying normalized diagonal SSM modes as Hardy-space H^2(D) Szego kernels, the authors report severe kernel-bank collapse—a ring-initialized N = 64 bank has Gram effective rank about 5.0/64 (persisting across N = 64 to N = 1024 and 16× pole learning rates) and released 130M–2.8B Mamba-1 checkpoints exhibit only 9–12% instantaneous effective rank (1.46–1.85 of 16 states)—while finite-budget linear-readout residuals match pre-training Gram predictions within 0.002 mean NRMSE across eleven variants. Replacing the raw basis with Takenaka–Malmquist (TM) orthonormalization on the same ordered poles adds no learned parameters and reduces k = 64 linear-identification NRMSE from 0.763 to about 0.001 (solving approximately 30 vs. approximately 8 of 32 nonlinear delays) and improves five-seed ring-pole accuracy on psMNIST (+0.98), sCIFAR (+3.82), and SC35 (+4.97), whereas it degrades data-limited IMDB (−11.28 at N = 64) and its two-run screening heuristic fails on one of two prospective Fashion-MNIST tasks (+0.07 miss vs. +0.59 hit). ([full text](https://arxiv.org/pdf/2612.21828v1))
- `Digest: December 15` relevance and boundary cell (verbatim): High-value sequence-model insight giving a parameter-free O(N) coordinate repair that complements Muon (+0.29 on psMNIST and +1.00 on sCIFAR over Muon alone) and cleanly separates basis conditioning from rational span. Boundaries: TM targets time-invariant diagonal banks rather than selectivity, Proposition 2 covers fixed-pole linear readouts, finite-window truncation perturbs H^2(D) orthonormality, de-collapsing hurts data-limited tasks (IMDB, enwik8, Pathfinder), and most of the appendix between Page 8 and Page 22 (leaving only Sections R–T and References) is omitted. ([full text](https://arxiv.org/pdf/2612.21828v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Released Mamba-1 checkpoints exhibit severe instantaneous kernel-bank collapse across 130M-2.8B scale — 1.46-1.85 of 16 states (9-12% effective rank) instantaneous mean across 5 checkpoints (p. 5): "The three measurements agree. Out of 16 states per channel, the per-model means are 1.49–1.75 for the static bank, 1.46–1.85 for the instantaneous bank, and 1.80–2.30 for the union bank."
- Pre-training Gram spectrum and target projection accurately predict finite-budget linear-readout residuals — 0.763 measured vs. 0.763 predicted at k=64; <0.002 mean difference across 11 variants (p. 6): "At k = 64, the raw-ring residual is 0.763 measured versus 0.763 predicted. Across the eleven tested bank variants, predicted and measured NRMSE differ by less than 0.002 on average."
- TM repair solves nearly four times as many nonlinear delays as the raw ring bank — ~30 vs. ~8 of 32 delays solved (92.8% vs. 25.9% in Table 1) (p. 6): "The raw ring bank solves approximately 8 of 32 delays, the real-axis bank solves none, and TM on ring poles solves approximately 30 (Figure 3b)."
- Two-run screening heuristic hits on permuted Fashion-MNIST but misses on sequential Fashion-MNIST — +0.07 [-0.17, 0.30] miss (sFMNIST) and +0.59 [0.32, 0.79] hit (psFMNIST) (p. 7): "Fixed before two new Fashion-MNIST tasks, it predicts helps for both: TM gives +0.07 [−0.17, 0.30] on sequential Fashion-MNIST (a miss) and +0.59 [0.32, 0.79] on its permuted version (a hit), using five paired seeds and the unchanged recipe."

- Boundary (search pipeline): Middle appendices (pages 9-21) are omitted from the provided excerpt; empirical deep-network evidence is confined to small/medium classification and LRA benchmarks (4x128 or 6x384, N=64) rather than large-scale selective language modeling, and byte-LM enwik8 runs are single-seed only; selective Mamba-1/2 models are diagnosed via pole-bank proxies rather than trained with TM.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.21828v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.21828
- Versioned PDF: https://arxiv.org/pdf/2612.21828v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-06.xml` (SHA-256 `c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.21828 (captured bytes SHA-256 `7ad025ea5c673bad8843f1f812a544be511425e250c48218bd8065c430be2871`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.21828.html` (SHA-256 `cc4aec124d8aaaf79a40359d01f543c8fb5c8b7e21f97dd5642ba95d2b5e601e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 127

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
