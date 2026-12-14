---
type: paper
provenance: external-literature
paper_id: PPR-DOI-995AD6FDB858DFA3
title: "Stochastic Rounding Enables End-to-End Low-Precision Asynchronous RL"
authors: ["Lejs Behric"]
year: 2026
doi: "10.48550/arxiv.2612.18291"
doi_type: arxiv-repository-doi
arxiv: "2612.18291v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18291"
latest_url: "https://arxiv.org/abs/2612.18291"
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
digest_section: "Post-training"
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
datacite_json_sha256: "61316fa1608e5e8dffe8b480f09100586d7a7f91b34aa00751579df32d11c8f0"
arxiv_abs_html_sha256: "bae08f227306cb9bb00e7cb8f4c399fac49495222ef51d4b9cd26da3c1d7002d"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Stochastic Rounding Enables End-to-End Low-Precision Asynchronous RL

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

- `Digest: December 14`; ledger line 120; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Stochastic Rounding Enables End-to-End Low-Precision Asynchronous RL** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): On 100 held-out TMax agentic terminal tasks with Inkling 2 Mini (26B MoE, 5.4B active; 250 asynchronous REINFORCE updates at learning rate 1e-6), round-to-nearest in the NVFP4/MXFP8 release format (FP4-RN) changes not one NVFP4 code and averages 3.3 ± 0.7 points over base across steps 50–250, whereas stochastic rounding of master weights (FP4-SR) averages 8.0 ± 1.1 points (paired difference +4.7 ± 0.9), matching BF16 nearest training followed by a final stochastic BF16 cast (7.1 ± 1.5; paired difference +1.0 ± 1.2) while cutting rollout weight memory from 48.6 GiB to 17.7 GiB (2.75×) and raising decode speed from 112 to 244–250 tokens/s. Across 47 comparisons of the same master weights, no nearest export scored higher than the stochastic export (steps 50–250 averages: +5.7 ± 0.9 on FP4-SR masters rounded to the release format and +3.4 ± 0.9 on BF16-RN masters rounded to BF16), and at step 150 stochastic rounding reduces exact KL divergence to the 32-bit masters on BF16-RN and FP4-SR from 77% and 76% (4-bit nearest) and 60% and 63% (16-bit nearest) of the untrained model's distance down to 22% and 26% (4-bit stochastic) and 18% and 22% (16-bit stochastic). ([full text](https://arxiv.org/pdf/2612.18291v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Directly relevant to RL post-training and quantization systems, showing that standard round-to-nearest creates a silent dead zone between FP32 masters and served weights—total at 4-bit and substantial even in BF16—that can be eliminated via a single-line stochastic rounding change at weight sync without changing the optimiser or hyperparameters. Sharp scope limits: tested on a single 26B MoE model, one filtered 952/100 agentic terminal task split, and 250 updates (1–2 training runs per arm; standard errors reflect only task-level variance), while the trainer still decodes weights to BF16 for forward and backward passes rather than executing native 4-bit matrix multiplications. ([full text](https://arxiv.org/pdf/2612.18291v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Round-to-nearest completely freezes all 20.38 billion NVFP4 codes over 250 RL updates due to the dead zone. — 0 changed NVFP4 codes; max r < 0.2 (0.167 at step 250) (p. 5): "With nearest rounding in the release format (arm FP4-RN), not one of the 20.38 × 109 NVFP4 codes differs from the release after 250 updates. The dead zone is total: at step 250 no 4-bit master has moved even a fifth of the way to a rounding boundary (Eq. 2)."
- Stochastic export outperforms nearest export of the exact same master weights in all 47 comparisons. — 47/47 comparisons favor stochastic export (+5.7 ± 0.9 pts on FP4-SR masters) (p. 6): "In none of the 47 comparisons of a stochastic and a nearest export of the same weights, across arms, steps, formats and training runs, did the nearest one score higher (Appendix D.2)."
- Nearest exports remain 60–77% as far in KL from the 32-bit masters as the untrained model, versus 18–26% for stochastic exports. — KL share of untrained distance: 60–77% nearest vs 18–26% stochastic (p. 7): "A nearest export of the trained master weights (step 150) stays 60% (16-bit) to 77% (4-bit) as far from them as the untrained model is (Table 4)."
- Serving in the release format cuts per-engine weight memory by 2.75x and roughly doubles decode throughput. — 17.7 GiB vs 48.6 GiB (2.75×); 244–250 vs 112 tokens/s (p. 7): "Its weights take 17.7 GiB per engine against 48.6 GiB for the BF16 conversion (2.75× less), which leaves more of each GPU for the KV cache, and an engine decodes 244–250 tokens/s per request against 112, about twice as fast."

- Boundary (search pipeline): All runs share one model architecture (looped 26B MoE) and one filtered binary-reward terminal-task distribution where base pass rate is constrained to 1–7 of 8; only 1–2 training runs per arm are performed, and reported standard errors reflect task-level variance rather than training-run variance. In addition, the trainer itself decodes the served weights back to BF16 for forward/backward matrix multiplications and keeps FP32 optimizer/master state, so trainer compute is unchanged.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.18291v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.18291
- Versioned PDF: https://arxiv.org/pdf/2612.18291v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-01.xml` (SHA-256 `1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.18291 (captured bytes SHA-256 `61316fa1608e5e8dffe8b480f09100586d7a7f91b34aa00751579df32d11c8f0`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.18291.html` (SHA-256 `bae08f227306cb9bb00e7cb8f4c399fac49495222ef51d4b9cd26da3c1d7002d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 120

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
