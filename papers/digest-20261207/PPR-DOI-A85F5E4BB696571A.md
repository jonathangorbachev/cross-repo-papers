---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A85F5E4BB696571A
title: "Shall I Uncensor Thee Now or Later? A Tale of Abliteration and Quantization"
authors: ["Richard J. Young"]
year: 2026
doi: "10.48550/arxiv.2612.06673"
doi_type: arxiv-repository-doi
arxiv: "2612.06673v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06673"
latest_url: "https://arxiv.org/abs/2612.06673"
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
categories: ["cs.CR", "cs.CL", "cs.LG"]
primary_category: "cs.CR"
digest_date: 2026-12-07
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8"
datacite_json_sha256: "d456e9d0aabe067d3e7ab2d0f08dff2f5125dc08db26e0bb2bfa8436f9b8ab56"
arxiv_abs_html_sha256: "57618ca60a4932f16bcf4c40e265a64b61fe5bbac3c46956b4bae7742b48cb7a"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Shall I Uncensor Thee Now or Later? A Tale of Abliteration and Quantization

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

- `Digest: December 7`; ledger line 235; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Shall I Uncensor Thee Now or Later? A Tale of Abliteration and Quantization** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: December 7` finding cell (verbatim): Testing MPOA and ARA abliteration across Qwen3.8-27B, Gemma-4-31B, and Gemma-4-26B-A4B across llama.cpp GGUF levels (Q8_0 to Q2_K) on 972 WildGuard-labeled harmful prompts, quantization fails to restore refusals in three strong edits (0.5% to 13.0% refusals, largest rise 1.0 point; MPOA shows 7.9% refusals at 2 bits against 13.0% at full precision), and on refusal, adding the edit as an adapter to a quantized base differs from quantizing the edited model by at most 1.6 points. However, at Q2_K in Qwen3.8-27B, harmful answers from edited models rise by 5.7 to 15.7 points relative to the original, and behavior beyond refusal moves slightly but detectably differently in edited and original models at Q4_K_M (median absolute interaction 0.005 to 0.011 on a 0-1 scale) and diverges at Q2_K in most cells. ([abstract](https://arxiv.org/abs/2612.06673))
- `Digest: December 7` relevance and boundary cell (verbatim): Directly relevant to safety robustness and weight-edit durability, showing GGUF importance-matrix quantization neither neutralizes abliteration nor preserves behavioral parity with unquantized models. Abstract-only: lacks prompt-dataset provenance, WildGuard classifier error rates, and general capability or utility scores across quantization levels. ([abstract](https://arxiv.org/abs/2612.06673))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.06673
- Versioned PDF: https://arxiv.org/pdf/2612.06673v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-01.xml` (SHA-256 `add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06673 (captured bytes SHA-256 `d456e9d0aabe067d3e7ab2d0f08dff2f5125dc08db26e0bb2bfa8436f9b8ab56`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.06673.html` (SHA-256 `57618ca60a4932f16bcf4c40e265a64b61fe5bbac3c46956b4bae7742b48cb7a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 235

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
