---
type: paper
provenance: external-literature
paper_id: PPR-DOI-94FE9CE0198934CB
title: "Memorize Theorems, Not Instances: Probing SFT Generalization through Mathematical Reasoning"
authors: ["Ruiying Peng", "Mengyu Yang", "Jing Lei", "Xiaohui Li", "Xueyu Wu", "Xinlei Chen"]
year: 2026
doi: "10.48550/arxiv.2605.09270"
doi_type: arxiv-repository-doi
arxiv: "2605.09270v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.09270"
latest_url: "https://arxiv.org/abs/2605.09270"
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
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5805dc584e4e5d782c5819c330c8408422673d43ce71f7a0d3f9690b369c4609"
datacite_json_sha256: "087a255262d7ba6ee87254619004b64c70560ded55c49fad3cefca9c3acb32f9"
arxiv_abs_html_sha256: "dcf825589623090a66f1ace0ebff706de44b5ed33cfb1c93a6b60222a592a684"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Memorize Theorems, Not Instances: Probing SFT Generalization through Mathematical Reasoning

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

- `Digest: November 30–December 3`; ledger line 234; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Memorize Theorems, Not Instances: Probing SFT Generalization through Mathematical Reasoning** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v3; abstract; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Theorem-SFT redirects supervised fine-tuning from memorizing problem-solution surface correlations toward explicit theorem application, improving accuracy by +8.8% on MATH (LLaMA3.2-3B-Instruct) and +20.27% on GeoQA (Qwen2.5-VL-7B-Instruct) without modality-specific retraining. Fine-tuning MLP layers alone matches full-model performance, implicating feed-forward layers as the primary locus of learned reasoning rules. ([abstract](https://arxiv.org/abs/2605.09270))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Relevant to post-training SFT design and MLP functional localization in reasoning models, targeting inductive supervision rather than avoiding memorization. Abstract-only: omits absolute baseline SFT accuracies, theorem-supervision construction costs, non-math evaluations, and parameter-matched attention-only controls. ([abstract](https://arxiv.org/abs/2605.09270))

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

- Current record page: https://arxiv.org/abs/2605.09270
- Versioned PDF: https://arxiv.org/pdf/2605.09270v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-02.xml` (SHA-256 `5805dc584e4e5d782c5819c330c8408422673d43ce71f7a0d3f9690b369c4609`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.09270 (captured bytes SHA-256 `087a255262d7ba6ee87254619004b64c70560ded55c49fad3cefca9c3acb32f9`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2605.09270.html` (SHA-256 `dcf825589623090a66f1ace0ebff706de44b5ed33cfb1c93a6b60222a592a684`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 234

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
