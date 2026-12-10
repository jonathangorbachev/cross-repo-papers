---
type: paper
provenance: external-literature
paper_id: PPR-DOI-82F6D3BC7A2B8E18
title: "Depth Is Not Enough: Compositional Generalization in Looped Transformers"
authors: ["Quentin Guilhot", "Hugh Blayney", "Xiaowen Dong"]
year: 2026
doi: "10.48550/arxiv.2612.12889"
doi_type: arxiv-repository-doi
arxiv: "2612.12889v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.12889"
latest_url: "https://arxiv.org/abs/2612.12889"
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
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc"
datacite_json_sha256: "c0133f8c199f2b2c48e72523d7cdd0492ff12b3a4f1fd59cdc0590d13f1a198b"
arxiv_abs_html_sha256: "293c5c6063a40e95104f9cb979a6ea6fbbcf1c5c9fd318cfa2439979940b7cbb"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Depth Is Not Enough: Compositional Generalization in Looped Transformers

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

- `Digest: December 9`; ledger line 154; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Depth Is Not Enough: Compositional Generalization in Looped Transformers** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Across a synthetic DAG task ladder trained on prefix scans up to depth 8 and postfix arithmetic trees at depths 1–4, looped Transformers fit in-distribution but extrapolate only with fixed operand offsets, dropping at maximum test depth to 0.53 on XOR (chance 0.5), 0.20 on S3, 0.43 on decoys (chance 0.17), and 0.15 on ragged trees (chance 0.09), while LoRA-adapted 3.5B Huginn and CoT trace average 0.31 and 0.23 over tree depths 5–8 (vs. 0.23 for base). Supplying the true operand mask to the frozen base model raises depth-32 scan accuracy from 0.21 to 0.95 on B1 and 0.47 to 0.71 on B2 (0.98 after 50 adaptation steps; top-k stays at 0.21 on B1 and drops to 0.29 on B2) and depth-5 right-caterpillar and complete-tree accuracy from 0.14 to 0.47 and 0.10 to 0.63, whereas up to 128 iterations fail to restore extrapolation and depth-8 error decomposition attributes 78% of complete-tree operators (59% on right caterpillars) to missing operand access vs. under 1% execution errors. ([full text](https://arxiv.org/pdf/2612.12889v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Directly relevant to recurrent-depth pre/post-training and mechanistic interpretability, demonstrating that scaling test-time iterations or CoT compute cannot overcome a failure to learn length-invariant operand addressing (syntax inference). Sharp scope limits: evaluated on synthetic finite-group and mod-11 arithmetic tasks where the tree oracle baseline also adds operand-role biases and removes RoPE, frozen operand masking collapses by depth 8 on complete trees (near 0.12) and disrupts aggregation-solved XOR (1.00 to 0.56), the DAG perturbation check degrades on depth-8 complete trees (state swap 86% vs 45%), and Huginn LoRA uses 2 early-stopped seeds (16,750 and 17,500 of 20,000 steps). ([full text](https://arxiv.org/pdf/2612.12889v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Base looped Transformer fits training range but collapses toward chance at largest test depths across all ladder tasks. — 0.53 (A), 0.20 (B1), 0.43 (B2), 0.15 (ragged trees) (p. 6): "The base model fits every task within the training range but deteriorates beyond it: at the largest tested depth it reaches approximately 0.53 on A (chance 0.5), 0.20 on B1 and 0.43 on B2 (chance 0.17), and 0.15 on ragged trees (chance 0.09)."
- CoT trace and 3.5B LoRA-adapted Huginn fail to close the tree extrapolation gap despite higher test-time FLOPs. — 0.23 (CoT trace), 0.31 (Huginn LoRA), 0.23 (base) over depths 5–8 (p. 7): "On trees, averaged over depths 5–8, the trace model and Huginn reach 0.23 and 0.31, against 0.23 for the base model (Figures D.6 and D.7)."
- Supplying the true operand mask at test time repairs scan extrapolation, whereas top-k attention of equal size does not. — B1: 0.21 -> 0.95 (frozen) -> 0.98 (50 steps); B2: 0.47 -> 0.71 (frozen) -> 0.98 (50 steps) (p. 7): "At scan depth 32, frozen insertion raises accuracy from approximately 0.21 to 0.95 on B1 and from 0.47 to 0.71 on B2. Furthermore, after 50 adaptation steps, both reach approximately 0.98, close to the oracle model."
- Per-operation error decomposition traces most out-of-distribution tree operator errors at depth 8 to missing operand access rather than execution. — 78% (complete), 59% (right caterpillar) missing access vs <1% execution errors (p. 9): "Beyond the training range, almost every error is a missing operand access: at depth 8, 78% of operators on complete trees and 59% on right caterpillars, against less than 1% execution errors."

- Boundary (search pipeline): Synthetic finite-alphabet tasks only (bits, S3, mod-11 arithmetic); frozen operand masking drops XOR depth-8 accuracy from 1.00 to 0.56 because the model solved XOR via aggregation, and yields diminishing returns on trees at unseen distances (depth-8 complete trees remain near 0.12 frozen and reach only 0.29 after 5,000 adaptation steps vs 0.43 for mask+RoPE trained from the outset). Additionally, pages 10–19 (containing Appendices A–D.3) were omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.12889v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.12889
- Versioned PDF: https://arxiv.org/pdf/2612.12889v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-02.xml` (SHA-256 `d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.12889 (captured bytes SHA-256 `c0133f8c199f2b2c48e72523d7cdd0492ff12b3a4f1fd59cdc0590d13f1a198b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.12889.html` (SHA-256 `293c5c6063a40e95104f9cb979a6ea6fbbcf1c5c9fd318cfa2439979940b7cbb`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 154

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
