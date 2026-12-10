---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CC9C56F36419FC41
title: "UpLoop: Upcycling Large Language Models with Gated Loop"
authors: ["Tieyuan Chen", "Huabin Liu", "Yingtao Zhang", "Shijie Li", "Tengyu Pan", "Weiyao Lin", "Jianguo Li"]
year: 2026
doi: "10.48550/arxiv.2610.25004"
doi_type: arxiv-repository-doi
arxiv: "2610.25004v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.25004"
latest_url: "https://arxiv.org/abs/2610.25004"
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
digest_date: 2026-12-03
digest_section: "Mid-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "2bda8bed44f095f5971faeae94f0953be7f0c2f450530de8c2fc0d80fb5d8c30"
datacite_json_sha256: "efcde69ffcb21f412b261e63ca42b20d4410308f6b7d33abf0447cebf7db2ac2"
arxiv_abs_html_sha256: "abf061cb8fcb58dd15b75bf7aa398630e6890a0ef7acdda8e9498f1664bb4ea6"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# UpLoop: Upcycling Large Language Models with Gated Loop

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

- `Digest: November 30–December 3`; ledger line 164; section: Mid-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **UpLoop: Upcycling Large Language Models with Gated Loop** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): UpLoop upcycles pretrained non-looped LLMs via SFT using local layer-wise recurrence and hidden-wise gates on attention and MLP residual branches, overcoming the R=2 saturation of prior looped architectures. On Qwen3-4B Base it raises the 20-benchmark average by 6.17% at R=3 (with further gains at native and extrapolated R=4), improves the MoE backbone Ling-3.0 Tiny by 4.54% across 17 benchmarks, and enables over 2x inference speedup via self-speculative decoding and state sharing. ([abstract](https://arxiv.org/abs/2610.25004))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Practical post-training architecture conversion trading extra recurrent compute for capability without from-scratch looped pretraining. Abstract-only: lacks FLOPs-matched baselines against standard non-looped SFT, per-benchmark breakdowns, and clarification of whether the 2x speedup is relative to standard R=3 execution or the non-looped base model. ([abstract](https://arxiv.org/abs/2610.25004))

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

- Current record page: https://arxiv.org/abs/2610.25004
- Versioned PDF: https://arxiv.org/pdf/2610.25004v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-04.xml` (SHA-256 `2bda8bed44f095f5971faeae94f0953be7f0c2f450530de8c2fc0d80fb5d8c30`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.25004 (captured bytes SHA-256 `efcde69ffcb21f412b261e63ca42b20d4410308f6b7d33abf0447cebf7db2ac2`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2610.25004.html` (SHA-256 `abf061cb8fcb58dd15b75bf7aa398630e6890a0ef7acdda8e9498f1664bb4ea6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 164

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
