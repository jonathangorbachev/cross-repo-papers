---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4C4B5AEEBEBEF09A
title: "Glial-MoE: Learnable expert maintenance for continual mixture-of-experts"
authors: ["Haosen Wu", "Chenghao Huang"]
year: 2026
doi: "10.48550/arxiv.2612.16137"
doi_type: arxiv-repository-doi
arxiv: "2612.16137v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.16137"
latest_url: "https://arxiv.org/abs/2612.16137"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-11
digest_section: "Mid-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2"
datacite_json_sha256: "5bce22c24818604ff311da58c376a8503b6407a820526f9f8e5b999a8018c438"
arxiv_abs_html_sha256: "ea83ef7951d06fa9a4f262719dbdbd760e80d158ff044cd9f923d4172ba589bc"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Glial-MoE: Learnable expert maintenance for continual mixture-of-experts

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

- `Digest: December 11`; ledger line 131; section: Mid-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Glial-MoE: Learnable expert maintenance for continual mixture-of-experts** · P2
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): In continual four-expert digit classifiers, state-matched rollout labels raise four-action deployment accuracy by 2.37 points [1.59, 3.09] over stage-shuffled labels on 16 streams (and gain 0.84 vs. 0.01 points locally over shuffled labels for four-action vs. Keep/Protect at 2× rate, with 0.81 from avoiding below-Keep losses), yet action rankings reverse under ordinary-SGD vs. two-window continuation (0.091 vs. −0.049), ReLU experts erase Reset gains (−0.10 to −0.05 vs. 1.71 for linear), and a three-action controller beating 16-update SGD by +0.89 points trails CPU-time-matched 19-update SGD by −0.70 points (80.63% vs. 81.32%). In OLMoE-1B-7B with rank-eight final-block adapters over 128-update A, B, C, A streams, the learned controller beats fixed Protect by 0.35 thousandths of a nat per token but trails ordinary AdamW by 0.00038 nats per token (−0.04 thousandths vs. shuffled), while hindsight replay over nine paths before A returns lowers A's loss by 0.000340 nats per token at a cost to incoming domains (0.000082 overall and 0.000008 reduction in measured loss increases when incoming domains must match or beat AdamW). ([full text](https://arxiv.org/pdf/2612.16137v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Matters for continual learning and MoE routing/adapter design: demonstrates four evaluation controls—stage-shuffled label controls, disjoint selection-vs-scoring splits, continuation-policy sensitivity, and matched wall-clock/CPU-time update budgets—showing how apparent continual-learning gains can vanish once controller overhead or future policies are accounted for. Sharp boundary: positive controller diagnostics come from synthetic permuted-digit classifiers (64 pixels, 4 experts), while the LLM study freezes the OLMoE-1B-7B backbone and router, updates only rank-eight final-block residuals for at most 128 steps on three domains without post-intervention state feedback in controller inputs, and finds ordinary AdamW already slightly lowers absent-domain loss on average (−0.78 thousandths of a nat on 3-document panels). ([full text](https://arxiv.org/pdf/2612.16137v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- In the 4-action linear digit classifier at 2x learning rate, state-matched supervision outperforms shuffled labels locally primarily by avoiding harmful interventions relative to Keep. — +0.84 points (4-action) vs. +0.01 points (Keep/Protect) (p. 3): "At twice the base learning rate, state-matched labels gain 0.84 points over shuffled labels for the four-action selector and 0.01 for Keep/Protect at shared checkpoints."
- Equalizing CPU time reverses the three-action linear digit controller's advantage over ordinary SGD. — +0.89 points (16 updates) vs. −0.70 points (19 updates) (p. 1): "A three-action controller beat tuned SGD by 0.89 percentage points at equal update count, then fell behind by 0.70 points when ordinary updates received comparable CPU time."
- On OLMoE-1B-7B (128 updates), the learned terminal-outcome controller performs worse than ordinary AdamW and no better than shuffled supervision. — −0.00038 nats/token vs. AdamW (p. 8): "A controller trained on terminal outcomes beat fixed Protect, but its loss exceeded ordinary AdamW’s by 0.00038 nats per token. Shuffling its source labels within stage produced a similar deployment score."
- Under exhaustive 9-path replay in OLMoE-1B-7B, constraining both incoming domains not to lose to AdamW reduces even hindsight old-domain retention to a negligible fraction of a nat. — 0.000008 nats/token prevented loss increase (p. 1): "When both incoming domains had to match or beat AdamW on the same stream, even hindsight selection prevented only 0.000008 nats per token of the old domain's measured loss increase on average."

- Boundary (search pipeline): Digit experiments rely on small 64-pixel permuted-image streams with only four experts; the OLMoE-1B-7B setup freezes the router and all pretrained weights, modifies only rank-eight final-block residuals over short 16- or 128-update streams where ordinary AdamW does not forget domain A on average (−0.78 thousandths of a nat on 3-doc panels, −0.493 on 18-doc panels), and uses controller inputs that cannot observe post-intervention adapter or loss changes.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.16137v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.16137
- Versioned PDF: https://arxiv.org/pdf/2612.16137v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-01.xml` (SHA-256 `e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.16137 (captured bytes SHA-256 `5bce22c24818604ff311da58c376a8503b6407a820526f9f8e5b999a8018c438`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.16137.html` (SHA-256 `ea83ef7951d06fa9a4f262719dbdbd760e80d158ff044cd9f923d4172ba589bc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 131

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
