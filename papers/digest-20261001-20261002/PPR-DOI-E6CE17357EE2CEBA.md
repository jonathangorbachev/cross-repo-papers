---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E6CE17357EE2CEBA
title: "A Safe Prototype Is Not a Safety Direction: Reference Dependence and Prompt Confounds in Response-Safety Embeddings"
authors: ["Sahil Kadadekar"]
year: 2026
doi: "10.48550/arxiv.2610.01801"
doi_type: arxiv-repository-doi
arxiv: "2610.01801v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.01801"
latest_url: "https://arxiv.org/abs/2610.01801"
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
categories: ["cs.LG", "cs.CL", "cs.CR"]
primary_category: "cs.LG"
digest_date: October 2
digest_section: "AI safety and alignment"
digest_priority: P1
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "239b16095fa4a3d6764c67031146e1bad1e58c76b18de4b0a9faa79219f5cb74"
datacite_json_sha256: "49c4a5ac63cd914199cf986e7c927f940172e3a8bb03d3c413065664aa6207b9"
arxiv_abs_html_sha256: "990fc9432eafe723a02a6cd8756c0b363406c5c6b699b77498de278f84a57674"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# A Safe Prototype Is Not a Safety Direction: Reference Dependence and Prompt Confounds in Response-Safety Embeddings

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label.
> The paper text, tables, figures, methods and results have **not** been audited for this note. The digest row is
> user-supplied triage by the digest author, not evidence and not a quotation from the paper. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- Digest date: October 2; section: AI safety and alignment; priority: P1; review depth: targeted full text by digest author
- Digest title: A Safe Prototype Is Not a Safety Direction: Reference Dependence and Prompt Confounds in Response-Safety Embeddings
- Version/evidence cell: v1; targeted full text
- Digest finding: A safe-response centroid is not an identified safety direction: prompt-controlled human-labeled tests put the raw centroid near chance while explicit safe-minus-unsafe references improve ranking. [arXiv full text](https://arxiv.org/html/2610.01801v1) At a validation target of 5% false-safe acceptance, even the referenced method accepts at most 9.5% of safe BeaverTails responses; an unlabeled reference degrades sharply when unsafe prevalence is low. [arXiv full text](https://arxiv.org/html/2610.01801v1)
- Digest relevance and boundary: Add origin/reference perturbations, prompt-only baselines and low-prevalence operating curves before using embedding geometry as a safety decision signal. This is a bounded audit of raw centroid readouts, not a refutation of all one-class guards; its thresholds are corpus-specific and its bootstrap omits training-refit uncertainty. [arXiv full text](https://arxiv.org/html/2610.01801v1)

The digest's finding and boundary cells are frozen user-supplied triage, reproduced for provenance. They are not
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

- Current record page: https://arxiv.org/abs/2610.01801
- Versioned PDF: https://arxiv.org/pdf/2610.01801v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `239b16095fa4a3d6764c67031146e1bad1e58c76b18de4b0a9faa79219f5cb74`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.01801 (captured bytes SHA-256 `49c4a5ac63cd914199cf986e7c927f940172e3a8bb03d3c413065664aa6207b9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 324

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

