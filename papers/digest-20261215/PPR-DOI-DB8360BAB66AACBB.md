---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DB8360BAB66AACBB
title: "Drift and Distance: When Is Score Centering Enough in Asynchronous RL?"
authors: ["Shu Liu", "Qi Fang", "Shubham Agarwal"]
year: 2026
doi: "10.48550/arxiv.2612.21267"
doi_type: arxiv-repository-doi
arxiv: "2612.21267v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21267"
latest_url: "https://arxiv.org/abs/2612.21267"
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
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a"
datacite_json_sha256: "7615c752f221deaa83b2ab6bf1c01599df9e108b1292fef4cf4f0177ecd97887"
arxiv_abs_html_sha256: "0d34b624b1538155f8c0e2cbb498b5b1c9bc52920ef79e5882791b9dbd57b5f0"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Drift and Distance: When Is Score Centering Enough in Asynchronous RL?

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

- `Digest: December 15`; ledger line 169; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Drift and Distance: When Is Score Centering Enough in Asynchronous RL?** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Testing Qwen3.5-0.8B-Base on GSM8K and Qwen3.5-4B-Base on DAPO-Math-17k under emulated staleness with plain SGD, the authors report that score centering (SC) removes off-policy drift—training to the end at 0.8B staleness 15 and batch 64 (78% end reward vs. collapse without SC)—while remaining stability depends on trainer–sampler KL distance, which decomposes into a batch-averaged noise term (1/B) and an accumulating learning-signal term. Across nine high-distance runs each (three seeds in 0.8B staleness 63 at batches 32 and 64, and 4B staleness 15 at batch 16), SC alone is unstable in 7, SC + TIS (C = 2) in 5, and SC + MIS ([0.2, 5]) in 7; KL penalties prevent collapse, yet at 0.8B staleness 63 and batch 32 even a tuned penalty (β = 0.075, ending at 68%) or decaying penalty (68.1) only approaches cutting the learning rate to one-third (70%), while at 4B batch 16 β = 0.01 stalls AIME average at 21.3% (vs. 15.4% base and 34–37% at batch 128). ([full text](https://arxiv.org/pdf/2612.21267v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Clarifies why asynchronous RL recipes using SC + TIS succeed in large-batch or low-staleness regimes yet fail under small batches and high staleness, offering a diagnostic decomposition (noise vs. signal KL) and showing why lowering the learning rate can outperform KL penalties without forgetting earlier mini-batches. Uses plain SGD rather than Adam (to isolate batch-size noise from adaptive step-size scaling), emulates staleness via a synchronous loop, approximates SC over the top-32 sampler log-probabilities, and evaluates only two Qwen3.5-Base models on math benchmarks with at most 3 seeds per high-distance cell and 1 evaluated seed per 4B batch-128 checkpoint. ([full text](https://arxiv.org/pdf/2612.21267v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- At 0.8B staleness 15 and batch 64, all variants without SC collapse while SC alone, SC + TIS, and SC + MIS train to the end. — 0/4 stable without SC; 3/4 stable with SC (except SC + vanilla IS) (p. 5): "Without SC, all four runs collapse. No IS keeps all of the drift, TIS and MIS leave residual drift on the tokens they truncate or mask, and vanilla IS fails from extreme weights instead (Section 5.2)."
- In high-distance regimes, neither TIS nor MIS prevents frequent instability when added to SC. — Unstable in 7/9 (SC alone), 5/9 (SC + TIS), and 7/9 (SC + MIS) (p. 11): "Across nine runs each (three seeds in each of 0.8B at staleness 63 with batch 32 and 64, and 4B at batch 16), SC alone is unstable in 7, SC + TIS in 5, and SC + MIS in 7 (Figure 15, Figure 13, with per-seed details in Section G)."
- At 0.8B staleness 63 and batch 32, default and overly strong KL penalties underperform cutting the learning rate to one-third. — 60% (β = 0.01) vs. 70% (lower learning rate) (p. 13): "Starting from Tinker’s default (β = 0.01, tuned for Adam rather than SGD), the penalty is too weak here: it leaves the KL high and ends at 60%, against 70% for the lower learning rate."
- At 4B staleness 15, batch 16 fails without a KL penalty whereas batch 128 matches on-policy and roughly doubles base AIME average. — Batch 128 reaches 34–37% AIME Avg vs. 15.4% base (p. 7): "At batch 16, every run without a KL penalty collapses or degrades after a sharp KL spike (Table 6 in Section G). At batch 128, all variants keep up with on-policy and roughly double the base AIME average (34–37% vs. 15.4%, Table 2)."

- Boundary (search pipeline): All runs use plain SGD rather than Adam/AdamW (so default Adam-tuned hyperparameters like Tinker's β = 0.01 are mismatched), staleness is emulated synchronously with fixed mini-batch step budgets (meaning larger batches see proportionally more total samples over 640 or 320 steps), 4B batch-128 checkpoint evaluations use a single training seed per method, and SC is approximated over top-32 sampler log-probabilities.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.21267v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.21267
- Versioned PDF: https://arxiv.org/pdf/2612.21267v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-05.xml` (SHA-256 `153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.21267 (captured bytes SHA-256 `7615c752f221deaa83b2ab6bf1c01599df9e108b1292fef4cf4f0177ecd97887`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.21267.html` (SHA-256 `0d34b624b1538155f8c0e2cbb498b5b1c9bc52920ef79e5882791b9dbd57b5f0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 169

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
