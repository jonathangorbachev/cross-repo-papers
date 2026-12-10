---
type: paper
provenance: external-literature
paper_id: PPR-DOI-18CCBCD43D1C2FE7
title: "Importance-Matrix Control and the Recovery of Unlearned Behavior in llama.cpp"
authors: ["Wei-Liang Liu", "Cheng-Yen Tsai"]
year: 2026
doi: "10.48550/arxiv.2612.13071"
doi_type: arxiv-repository-doi
arxiv: "2612.13071v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.13071"
latest_url: "https://arxiv.org/abs/2612.13071"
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
categories: ["cs.CR", "cs.LG"]
primary_category: "cs.CR"
digest_date: 2026-12-09
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc"
datacite_json_sha256: "3be67999926ac67d6a642375be62087ec43cc926cdcaaf6dbc661b7f5889af04"
arxiv_abs_html_sha256: "695a929e297b161c70021a0812d80f52e508452cdd74f1c1db6e5920bae24c66"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Importance-Matrix Control and the Recovery of Unlearned Behavior in llama.cpp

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

- `Digest: December 9`; ledger line 216; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Importance-Matrix Control and the Recovery of Unlearned Behavior in llama.cpp** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Across nine Llama-3.2-1B models unlearned on TOFU with three methods (three seeds each) and quantized to Q4_K_M in llama.cpp, the authors report that optimizing only the unrecorded positive importance matrix on 400 public retain-split QA pairs restores 18% of the unlearning drop on NPO, 46% on GradDiff, and 38% on RMU (Delta R = +0.172, +0.448, and +0.393), compared with 0.4% on average for honest quantization. The authors find that recovery stems from rounding direction (at Q4_K_M, RMS rounding shift is about 42 times the unlearning update; matched-error random matrices yield -0.003 to +0.010), transfers to Qwen2.5-1.5B on NPO (+0.666) and RMU (+0.628) and Llama-3.2-3B GradDiff (+0.483), and drops to at most 2.6 percentage points over honest quantization when constrained to honest recomputation ranges. ([full text](https://arxiv.org/pdf/2612.13071v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Exposes a supply-chain gap between full-precision unlearning evaluation and third-party llama.cpp deployment: an adversary can undo unlearning through an unrecorded importance matrix while honest recomputation checks require full-precision weights and calibration declarations that 0 of 198 audited repositories supply. Mostly restores exact TOFU answer likelihood (rewording question and answer retains 17% of answer-probability gain, and true-over-perturbed preference returns clearly only on RMU, reversing at -0.583 on GradDiff) and is evaluated on 1B–3B models on TOFU with one pinned llama.cpp commit, showing mixed transfer on Qwen2.5-1.5B GradDiff (CI [-1.229, 1.572]) and Delta R = -0.048 below the honest file on Llama-3.2-1B Q3_K_M RMU. ([full text](https://arxiv.org/pdf/2612.13071v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- No-forget-set attacker recovery across NPO, GradDiff, and RMU vs honest quantization on Llama-3.2-1B at Q4_K_M — 46% (GradDiff), 38% (RMU), 18% (NPO) vs 0.4% honest average (p. 7): "Using only its 400 public question-answer pairs, the no-forget-set attacker’s files recover 46% of the unlearning drop on GradDiff and 38% on RMU. NPO is the hardest method to attack, at 18%."
- Cosine similarity between public retain-pair gradients and forget-set gradients across methods — 0.95 (NPO and GradDiff), 0.39 (RMU) (p. 7): "On NPO and GradDiff, the public-text and forget-set gradients point almost the same way (cosine similarity 0.95 on both), so the two searches favor nearly the same rounding patterns. On RMU they are far from parallel (0.39)."
- Matched-error random importance matrix control on Llama-3.2-1B at Q4_K_M — -0.003 to +0.010 recovery change (<8% of reference attacker) (p. 8): "A random importance matrix chosen to approach the reference attacker’s rounding error changes recovery by −0.003 to +0.010. Its intervals exclude any gain larger than 8% of the reference attacker’s."
- Upper bound on adaptive attacker recovery inside honest recomputation tolerances — <= 2.6 percentage points over honest quantization (p. 1): "An attacker can evade this check only by staying within the range of honest recomputations. Within that range, the searches tested restore at most 2.6 percentage points more of the drop than honest quantization."

- Boundary (search pipeline): Relies on TOFU's homogeneous fictional-author QA distribution where retain-split and forget-split gradients closely align on NPO and GradDiff (cosine similarity 0.95), which likely overstates attack efficacy when unlearned knowledge is topically distinct from public calibration data (as reflected by NPO dropping to 10% effect on outside author biographies and showing no detectable effect on generic text).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.13071v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.13071
- Versioned PDF: https://arxiv.org/pdf/2612.13071v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-02.xml` (SHA-256 `d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.13071 (captured bytes SHA-256 `3be67999926ac67d6a642375be62087ec43cc926cdcaaf6dbc661b7f5889af04`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.13071.html` (SHA-256 `695a929e297b161c70021a0812d80f52e508452cdd74f1c1db6e5920bae24c66`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 216

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
