---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D81B9C3BB6F73FA6
title: "When Does Fine-Tuning Extract Stored Knowledge? A Relation-Covering Theory for One-Layer Transformers"
authors: ["Ruichen Xu", "Kexin Chen"]
year: 2025
doi: "10.48550/arxiv.2508.00901"
doi_type: arxiv-repository-doi
arxiv: "2508.00901v5"
arxiv_version: v5
url: "https://doi.org/10.48550/arxiv.2508.00901"
latest_url: "https://arxiv.org/abs/2508.00901"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-08
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v5
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "ac29554f3d05b8956b2d8bff220abad65e7fb61caac52366ac577dadf03853f5"
datacite_json_sha256: "a54be9bb5226086441378a9367c475e38f812ee2a2566e16ed125b42edd6ccd7"
arxiv_abs_html_sha256: "1f64aefdbb2dde611baab9b61ab6a2a95a7538b62297cdb304e326a8852da2e2"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# When Does Fine-Tuning Extract Stored Knowledge? A Relation-Covering Theory for One-Layer Transformers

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

- `Digest: December 8`; ledger line 190; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **When Does Fine-Tuning Extract Stored Knowledge? A Relation-Covering Theory for One-Layer Transformers** · P1
- `Digest: December 8` status/evidence cell (verbatim): Revision; v5; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Analyzes a one-layer self-attention plus MLP transformer pre-trained by next-token prediction and fine-tuned (full or low-rank) on Q&A data, proving a relation-covering theory where Q&A prompts trigger pre-trained relation features if fine-tuning covers enough latent relation-template directions. Insufficient coverage induces a hallucination regime where facts are stored but unextracted, with predicted trends in pre-training multiplicity, coverage, and template-universe size supported on synthetic data and PopQA-based GPT-2/Llama models. ([abstract](https://arxiv.org/abs/2508.00901))
- `Digest: December 8` relevance and boundary cell (verbatim): Directly clarifies mid/post-training knowledge extraction and hallucination dynamics, explaining how fine-tuning unlocks pre-trained facts without revisiting every fact. Abstract-only: gives no quantitative extraction accuracies, LoRA ranks, model sizes, relation-template counts, or PopQA baseline comparisons. ([abstract](https://arxiv.org/abs/2508.00901))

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

- Current record page: https://arxiv.org/abs/2508.00901
- Versioned PDF: https://arxiv.org/pdf/2508.00901v5
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-00.xml` (SHA-256 `ac29554f3d05b8956b2d8bff220abad65e7fb61caac52366ac577dadf03853f5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2508.00901 (captured bytes SHA-256 `a54be9bb5226086441378a9367c475e38f812ee2a2566e16ed125b42edd6ccd7`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2508.00901.html` (SHA-256 `1f64aefdbb2dde611baab9b61ab6a2a95a7538b62297cdb304e326a8852da2e2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 190

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
