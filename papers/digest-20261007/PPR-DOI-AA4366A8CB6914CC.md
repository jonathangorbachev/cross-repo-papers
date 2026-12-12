---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AA4366A8CB6914CC
title: "Will the Judge Flip? Predicting Position-Sensitive LLM Judgments from Residual Stream Activations"
authors: ["Hashmath Shaik", "Gnaneswar Villuri", "Alex Doboli"]
year: 2026
doi: "10.48550/arxiv.2610.07115"
doi_type: arxiv-repository-doi
arxiv: "2610.07115v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07115"
latest_url: "https://arxiv.org/abs/2610.07115"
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
digest_date: October 7
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f"
datacite_json_sha256: "c51ca25ec66c6ac48e33a739d327b30a631d5381350a78369193eb82b917e269"
arxiv_abs_html_sha256: "6a1dd4b03dafbb786a8b61187a3987ecde02f7b21534fdcfe7749bde465306db"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Will the Judge Flip? Predicting Position-Sensitive LLM Judgments from Residual Stream Activations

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

- `Digest: October 7`; ledger line 441; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Will the Judge Flip? Predicting Position-Sensitive LLM Judgments from Residual Stream Activations** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): The authors report that regularized linear probes on residual-stream activations recorded before the initial verdict predict position-induced judge flips with AUROCs of .621 to .850 on 534 JudgeBench pairs for three Qwen3 judges and Llama-3.1-8B, outperforming a combined baseline of verbalized confidence, verdict-label logits, response lengths, and the initial choice by .062 to .113 AUROC. Probes frozen after JudgeBench training achieve .685 to .853 AUROC on 1,802 MT-Bench comparisons without MT-Bench fitting or recalibration. ([abstract](https://arxiv.org/abs/2610.07115))
- `Digest: October 7` relevance and boundary cell (verbatim): It bears on whether internal measurements anticipate a model behavior (susceptibility to candidate order) and on cheap detection of evaluation unreliability, adjacent to 9D's internal-measurement-predicts-outcome questions. Abstract-only: probe training details, flip base rates, and the link to actual judging errors are not reported, so practical value for auditing 9D's own evaluators is unestablished. ([abstract](https://arxiv.org/abs/2610.07115))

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

- Current record page: https://arxiv.org/abs/2610.07115
- Versioned PDF: https://arxiv.org/pdf/2610.07115v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-03.xml` (SHA-256 `cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07115 (captured bytes SHA-256 `c51ca25ec66c6ac48e33a739d327b30a631d5381350a78369193eb82b917e269`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 441

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

