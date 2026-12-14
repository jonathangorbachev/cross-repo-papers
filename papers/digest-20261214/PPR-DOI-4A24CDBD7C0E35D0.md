---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4A24CDBD7C0E35D0
title: "Starved by Attention: Mitigating Silent Expert Death in Sparse MoEs via Transient Language-Modeling Auxiliary Loss"
authors: ["Hongye Jin", "Linwei Li", "Xiaotian Han", "Xin Liu", "Haoyang Wen", "Sha Li", "Chia-Yuan Chang", "Qingyu Yin", "Tuo Zhao", "Binxuan Huang"]
year: 2026
doi: "10.48550/arxiv.2612.17604"
doi_type: arxiv-repository-doi
arxiv: "2612.17604v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17604"
latest_url: "https://arxiv.org/abs/2612.17604"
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
digest_date: 2026-12-14
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1"
datacite_json_sha256: "3d0ea23fac9d757d540fbb4fc49defbf8ce1640075e5bd696a411f5118a94340"
arxiv_abs_html_sha256: "b24c8c61013218e7ec6c2569e050cc07907a4626ea2024e67e66f6a5916e2e93"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Starved by Attention: Mitigating Silent Expert Death in Sparse MoEs via Transient Language-Modeling Auxiliary Loss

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

- `Digest: December 14`; ledger line 101; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Starved by Attention: Mitigating Silent Expert Death in Sparse MoEs via Transient Language-Modeling Auxiliary Loss** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): Across a five-scale top-8/768 sparse MoE scaling law (5.5B–45.3B parameters at TPP = 500), the authors report that attaching a transient next-token cross-entropy loss at the first MoE layer (LLAL, <0.4% extra FLOPs at scale) yields 1.20× computation efficiency (1.18×–1.22× across sensitivity refits) and improves validation loss and 8-task lm-eval means at 60B Standard (−0.0235 nats, +3.34 pp to 41.66%), 60B Overtrained (−0.0299 nats, +2.90 pp to 52.20%), and 180B WSD (−0.0217 nats, +2.76 pp to 52.94%). Sublayer dissections at 60B find that bypassing L1 attention (LLAL-SkipAttn) collapses expert norms while supervising L1 attention alone (LLAL-AttnOnly) rescues all 31 MoE layers (41.63% 8-task mean vs. 38.32% Baseline), and temporary W = 16 L1 sliding-window attention (Early-SWA-16) confirms the attention-starvation mechanism (−0.0249 nats, 39.71% 8-task mean) while at 180B LLAL turns L1–L5 zero-masking from −0.56 pp to −38.73 pp on 5-shot MMLU. ([full text](https://arxiv.org/pdf/2612.17604v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Important pretraining diagnostic and near-zero-cost intervention for fine-grained sparse MoEs, demonstrating that smooth loss curves and balanced routing can hide functional collapse of entire early routed-expert banks (22.6B parameters in L1–L5 at 180B) caused by dispersed early attention on long sequences and Pre-Norm gradient dilution. Boundary: controlled runs use a Pre-Norm MLA backbone with one initial dense layer (L0) and primary top-8/768 routing (plus complementary 5B E = 512 runs in omitted Appendix C), the second scaling-law seed covers only 5.5B–19.4B, and middle pages between page 8 and page 19 (including Appendices A–E.1) are omitted from the excerpt. ([full text](https://arxiv.org/pdf/2612.17604v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Zero-masking all 3,840 routed experts in L1–L5 of the 180B Baseline shifts 5-shot MMLU by only −0.56 pp, showing silent expert death. — −0.56 pp 5-shot MMLU shift across 3,840 routed experts (22.6B parameters) in L1–L5 (p. 1): "In our 180B run, zero-masking all 3,840 routed experts across the first five MoE layers (22.6B parameters, 13% of total capacity) shifts 5-shot MMLU accuracy by just −0.56 percentage points (Figure 2b)."
- Across five top-8/768 MoE scales at TPP = 500, LLAL achieves a 1.20× gain in computation efficiency on held-out validation loss. — 1.20× compute efficiency (1.18×–1.22× sensitivity range) (p. 4): "Comparing compute at the largest baseline’s fitted loss yields a 1.20× gain in computation efficiency (1.18×–1.22× across additional held-out corpora, offset power-law, leave-one-scale-out, and second-seed refits; Appendix E)."
- Both full LLAL and attention-only LLAL rapidly localize top-4 L1 attention heads onto the preceding 16 tokens by step 1k and cascade to dense L0 by 3k–4k. — 86%–93% top-4 L1 local attention mass by step 1k (p. 6): "LLAL and LLAL-AttnOnly localize top-4 L1 heads (86%–93%) by step 1k and cascade to dense L0 by 3k–4k, whereas Baseline remains dispersed."
- Under cross-model Linear CKA, LLAL advances effective depth of L1–L6 across 60B, 60B-2T, and 180B regimes. — +6.4 to +7.9 layers effective-depth gain in L1–L6 (p. 7): "Across model scales and training horizons (Figure 5b), LLAL advances L1–L6 by +7.8 layers at 180B, +7.9 layers at 60B, and +6.4 layers even after 1.88T tokens (60B-2T)."

- Boundary (search pipeline): Middle appendix pages (pages 9–18, Appendices A–E.1) are omitted from the provided excerpt, leaving full optimizer/routing ablation numbers (e.g., Muon and AdamW eps = 10^-12) unobservable; the 5-scale scaling law uses one seed across all five scales and replicates a second seed only on the three smallest scales (5.5B–19.4B), while 60B/180B runs are single-seed and all controlled experiments use a single initial dense layer rather than comparing against 3–4 dense-prefix baselines.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17604v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17604
- Versioned PDF: https://arxiv.org/pdf/2612.17604v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-01.xml` (SHA-256 `1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17604 (captured bytes SHA-256 `3d0ea23fac9d757d540fbb4fc49defbf8ce1640075e5bd696a411f5118a94340`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.17604.html` (SHA-256 `b24c8c61013218e7ec6c2569e050cc07907a4626ea2024e67e66f6a5916e2e93`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 101

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
