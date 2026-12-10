---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D6BD6C4D56AF906D
title: "Represented but misread: Post-training changes how language models read out what they represent"
authors: ["Jochen Laubrock"]
year: 2026
doi: "10.48550/arxiv.2611.26584"
doi_type: arxiv-repository-doi
arxiv: "2611.26584v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.26584"
latest_url: "https://arxiv.org/abs/2611.26584"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-07
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8"
datacite_json_sha256: "f9ef70e22607ad44d5bc79bf959e15a77ed9771bd305c8fb19c2488a1d9da6e6"
arxiv_abs_html_sha256: "c27498fa0fe57ba5a0b1181cb67f6d4dec2fc61dde5bd69f47bb9cc666258f12"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Represented but misread: Post-training changes how language models read out what they represent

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

- `Digest: December 7`; ledger line 208; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Represented but misread: Post-training changes how language models read out what they represent** · P1
- `Digest: December 7` status/evidence cell (verbatim): Revision; v3; abstract; Mon listing; prior digest
- `Digest: December 7` finding cell (verbatim): Using signal detection theory and linear probes across six open-weight base and post-trained models on German human-vs-AI text judgments, shows that post-training lowers answer sensitivity on average (Δd' = -0.34) and alters prior-odds weighting even though probes separate classes, with checkpoints, model stitching, and activation transfers locating the shift to supervised fine-tuning, early layers, and post-text mid-depth positions. On public negated-truth statements post-training instead improves answer readout toward near-ceiling probe decoding via post-statement mid-depth states, and adding 2,000 labeled news authorship examples to fine-tuning improves newspaper and textbook answers while inverting chat answers in line with a base-model news probe. ([abstract](https://arxiv.org/abs/2611.26584))
- `Digest: December 7` relevance and boundary cell (verbatim): Key bridge between post-training and mechanistic interpretability, demonstrating that SFT reshapes how late-position readout pathways consume intact internal representations rather than rewriting the features themselves. Abstract-only: omits model family names, per-model Δd' values, probe accuracies, and the size and composition of the underlying fine-tuning dataset. ([abstract](https://arxiv.org/abs/2611.26584))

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

- Current record page: https://arxiv.org/abs/2611.26584
- Versioned PDF: https://arxiv.org/pdf/2611.26584v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-01.xml` (SHA-256 `add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.26584 (captured bytes SHA-256 `f9ef70e22607ad44d5bc79bf959e15a77ed9771bd305c8fb19c2488a1d9da6e6`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2611.26584.html` (SHA-256 `c27498fa0fe57ba5a0b1181cb67f6d4dec2fc61dde5bd69f47bb9cc666258f12`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 208

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
