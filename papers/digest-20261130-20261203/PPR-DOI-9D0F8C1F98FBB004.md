---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9D0F8C1F98FBB004
title: "Selective Weight Decay Opens Two Mismatches Between a Language Model and Its Embedding Table"
authors: ["Issa Nakatsuka", "Masayoshi Kubo"]
year: 2026
doi: "10.48550/arxiv.2611.40743"
doi_type: arxiv-repository-doi
arxiv: "2611.40743v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.40743"
latest_url: "https://arxiv.org/abs/2611.40743"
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
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8"
datacite_json_sha256: "b3c03d712f306128a176dd29b04817a8e02007d7a180058bf8d163b3c1b84f24"
arxiv_abs_html_sha256: "722ccde46e34d3fc95486e065766184a277659f177c6c9f6f7fc0e1724603442"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Selective Weight Decay Opens Two Mismatches Between a Language Model and Its Embedding Table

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

- `Digest: November 30–December 3`; ledger line 110; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Selective Weight Decay Opens Two Mismatches Between a Language Model and Its Embedding Table** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): In public OLMo-2-0425-1B checkpoints (frozen trunk, 4 probe seeds, output learning rate 10−3), the standard embedding-relearning lag rises from +0.108 nats at 100k steps to +0.221 nats at 300k steps relative to 40k steps, decomposing into a step term of +0.013 to +0.136 nats, a reading-mismatch rise ΔS of +0.149 to +0.220 nats (after Sctx opens from +0.149 to +0.443 nats as raw-row share τ grows from 0.18 to 0.92 over 40k–100k steps), and a matched comparison where older checkpoints are 0.08 to 0.12 nats ahead at the common step (and +0.004 and +0.008 nats at 100k and 300k steps at each checkpoint's best step with 2 probe seeds and resampled rows). In a 2×2 pretraining intervention on 12-layer Wikipedia models (22,000 updates, 3 pretraining seeds per cell), decaying the input table removes the step term (+0.007 and +0.017 vs. +0.137 and +0.228 nats) and caps the reading term at +0.048 vs. +0.181 nats at context positions, while exempting the table lowers pretraining loss by 0.04 to 0.06 nats. ([full text](https://arxiv.org/pdf/2611.40743v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Crucial mechanistic control for plasticity and cross-lingual vocabulary adaptation studies, showing that optimizer-induced scale and interface drift between an exempt embedding table and decayed sublayer gains can mimic trunk plasticity loss under frozen-trunk relearning probes. Bounded to two public runs of one model family (OLMo 2 1B and 7B) and 12-layer Wikipedia runs (9 × 10^7 tokens, 3 pretraining seeds per cell) probed for 300 updates, and explicitly does not account for relearning lag when the trunk is unfrozen at larger fine-tuning steps (2.6 × 10−3, where old checkpoints fall behind by +0.107 and +0.210 nats even from resampled rows) or for the arrangement mismatch H absent in the small intervention models. ([full text](https://arxiv.org/pdf/2611.40743v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- With matched relative step and resampled old rows, older OLMo-2-0425-1B checkpoints outperform the 40k-step checkpoint at the common step and tie at each checkpoint's best step. — 0.08 to 0.12 nats ahead (matched step); level at best step (p. 2): "And with step and rows matched, old checkpoints are 0.08 to 0.12 nats ahead of the young one (and level with it when each uses its best step), so the standard lag is the two mismatches minus an advantage of age (Figure 1c)."
- In the 2×2 pretraining intervention at 22,000 updates, decaying the embedding table eliminates the scale-mismatch step term. — +0.007 and +0.017 nats (table decayed) vs. +0.137 and +0.228 nats (table exempt) (p. 6): "With the table exempt, a learning rate that is standard for a 3,000-update network is too small for the grown table at 22,000 updates: the step term is +0.137 nats in NEITHER and +0.228 in GAINS - ONLY. With the table decayed it is +0.007 and +0.017."
- Across the constant-LR phase (100k–300k steps) of OLMo-2-0425-1B, the standard isotropic relearning lag increases monotonically with pretraining steps. — +0.108 to +0.221 nats (4 probe seeds); +0.091 ± 0.020 and +0.206 ± 0.012 (8 probe seeds) (p. 7): "Between 100k and 300k steps of the 1B run the standard lag T rises from +0.108 to +0.221 nats in the order of age (Table 5, Figure 1c; the same holds with eight probe seeds at 100k and 300k steps, +0.091 ± 0.020 and +0.206 ± 0.012)."
- Exempting the embedding table from weight decay improves pretraining held-out loss in the small intervention networks. — 0.04 to 0.06 nats lower pretraining loss (p. 7): "Exempting the table lowers the loss by 0.04 to 0.06 nats, in the direction reported by its designers, who also found training with decayed embeddings less stable (Team OLMo et al., 2024; Takase et al., 2025)"

- Boundary (search pipeline): When the trunk is unfrozen and trained at relative step 2.6 × 10−3 in OLMo-2-0425-1B, pre-registered rules 9 and 10 fail: old checkpoints fall behind even from resampled rows (+0.107 and +0.210 nats overall) and the reading term reverses (−0.097 and −0.130 at context positions). In addition, the small intervention networks do not reproduce the arrangement part H of the reading mismatch observed in the public runs (|Hctx| ≤ 0.03), and with moment-matched tables old public checkpoints still trail at context positions.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.40743v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.40743
- Versioned PDF: https://arxiv.org/pdf/2611.40743v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-15.xml` (SHA-256 `e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.40743 (captured bytes SHA-256 `b3c03d712f306128a176dd29b04817a8e02007d7a180058bf8d163b3c1b84f24`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.40743.html` (SHA-256 `722ccde46e34d3fc95486e065766184a277659f177c6c9f6f7fc0e1724603442`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 110

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
