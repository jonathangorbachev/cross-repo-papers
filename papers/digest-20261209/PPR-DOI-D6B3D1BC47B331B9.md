---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D6B3D1BC47B331B9
title: "Newer Is Not Always Better: The Joint Role of AdamW Moment Histories"
authors: ["Mingyu Gao", "Changhong Cai", "Yijun Liu", "Qingfu Zhu", "Wanxiang Che"]
year: 2026
doi: "10.48550/arxiv.2612.11735"
doi_type: arxiv-repository-doi
arxiv: "2612.11735v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11735"
latest_url: "https://arxiv.org/abs/2612.11735"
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
digest_date: 2026-12-09
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a"
datacite_json_sha256: "5554402a2a1a0e3aed3864b45f7d642fd89ccae654501e83ce7b8f51dfbb40bd"
arxiv_abs_html_sha256: "8cb78af78c69e53c6ebf2dc489ba5c68a05ec1b2c1f46b3d8cc4a9873a3e3190"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Newer Is Not Always Better: The Joint Role of AdamW Moment Histories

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

- `Digest: December 9`; ledger line 150; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: December 9` paper/priority cell (verbatim): **Newer Is Not Always Better: The Joint Role of AdamW Moment Histories** · P1 †
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Controlled AdamW moment transplants find that pairing a newer first moment with an older second moment causes far larger excess validation NLL than restoring an older coherent pair—raising 128-step mean excess NLL from 0.0053 to 2.54 at 16-step age in a 34M model (averaged over eight stages), preserving positive coherent-pair benefit across all 16 Pythia-1B/6.9B and six Mistral-7B comparisons (Bd = 0.139–0.229 across four new Mistral comparisons), and persisting after 1,024 updates on 70M (median 0.1068). On four native OLMo-2-0425-1B recovery states over 512 updates, retaining only parameters and the second moment while zeroing the first (REBUILD_M) cuts checkpoint payload by one third from 17.819 to 11.879 GB with late excess NLL of −0.000435 to −0.000062 relative to FULL, outperforming zeroing the second moment (+0.09791 to +0.53638) and envelope reconstruction V_FROM_M (+0.00091 to +0.00479) and composing with BF16 storage (8.910 to 5.940 GB, late difference −0.000619 to −0.000118 vs. FULL_BF16). ([full text](https://arxiv.org/pdf/2612.11735v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Directly relevant to pretraining and mid-training checkpointing infrastructure and optimizer dynamics, showing that AdamW recovery depends on joint moment-history coverage (with q = beta_1^2 / beta_2 governing sensitivity inside the covered region) rather than freshness alone and enabling a one-third checkpoint payload reduction that composes with BF16 storage. Bounded by short local-history continuations from pretrained weights in Pythia/Mistral (128 updates), 1–2 trajectory replication, shared training ancestry and a 512-update validation-only horizon without warmup or downstream benchmarks in OLMo-1B, and omitted middle appendix pages in the available text. ([full text](https://arxiv.org/pdf/2612.11735v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Age-16 mismatch response persists after 1,024 continuation updates across eight stages nested in two 70M trajectories, whereas covered-order controls end near zero. — 0.1068 median endpoint excess NLL (range 0.0297–0.1965) (p. 6): "Median endpoint excess NLL is 0.1068
(range 0.0297–0.1965); all 8/8 stage curves remain outside ±0.001."
- In the Pythia-1B step 512, age 64 new-m/old-v corner, a tiny fraction of envelope-violating coordinates accounts for virtually all of the squared stored-moment ratio before repair. — 2.619%/2.722% of coordinates account for 99.9985%/99.9989% of ratio (p. 7): "Before repair, only 2.619%/2.722% of coordinates violate the
envelope, but they account for 99.9985%/99.9989% of the squared stored-moment ratio."
- On native OLMo-2-0425-1B recovery states at equal 11.879 GB payload, envelope-based V_FROM_M sharply cuts zero-v damage but still trails retaining actual v in REBUILD_M (−0.000435 to −0.000062). — +0.09791 to +0.53638 (REBUILD_V) vs. +0.00091 to +0.00479 (V_FROM_M) (p. 8): "Zeroing v in REBUILD_V yields late excess NLL +0.09791 to +0.53638; V_FROM_M reduces
this to +0.00091 to +0.00479."
- Selective retention of weights and v composes with BF16 checkpoint storage to reduce payload by a further one third while preserving near-FULL_BF16 late validation NLL. — 8.910 to 5.940 GB (−0.000619 to −0.000118 late excess NLL) (p. 9): "When parameters and retained moments are
stored in BF16, REBUILD_M_BF16 reduces the FULL_BF16 payload from 8.910 to 5.940 GB:
a further one-third saving, with late differences −0.000619 to −0.000118 relative to the matched
FULL_BF16 reference."

- Boundary (search pipeline): Pythia-1B/6.9B and Mistral-7B scale profiles build local moment histories from pretrained weights over short windows (stages 512 and 2048, 128 updates) rather than full from-scratch pretraining; multi-seed runs are limited to 1 or 2 independent trajectories per setting with nested stages/cells; OLMo recovery stops at 512 updates on 512 validation documents without downstream benchmark evaluations; and pages 13–30 of the appendix are omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11735v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11735
- Versioned PDF: https://arxiv.org/pdf/2612.11735v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-01.xml` (SHA-256 `58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11735 (captured bytes SHA-256 `5554402a2a1a0e3aed3864b45f7d642fd89ccae654501e83ce7b8f51dfbb40bd`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.11735.html` (SHA-256 `8cb78af78c69e53c6ebf2dc489ba5c68a05ec1b2c1f46b3d8cc4a9873a3e3190`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 150

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
