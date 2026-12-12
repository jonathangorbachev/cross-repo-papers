---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C8BCBCC8E3464725
title: "OnceSelect: Reusable Data Selection for Efficient Multimodal Instruction Tuning"
authors: ["Mingkang Dong", "Muxin Pu", "Hongyi Cai", " JieLi", "Jiancheng Pan", "Xu Zheng", "Yadan Luo", "Yuqian Fu"]
year: 2026
doi: "10.48550/arxiv.2605.26761"
doi_type: arxiv-repository-doi
arxiv: "2605.26761v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.26761"
latest_url: "https://arxiv.org/abs/2605.26761"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: October 6
digest_section: "Data learnability and training value"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2"
datacite_json_sha256: "6228e5d8bb3e9cc3419554b5161c90fd7c9671dd4e808ab4f77ff11a9e05d23f"
arxiv_abs_html_sha256: "b3a15ff2b1f36617e4055abd3068f7517ff6180af77e8f6cf563b8af530ce24d"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# OnceSelect: Reusable Data Selection for Efficient Multimodal Instruction Tuning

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

- Digest date: October 6; section: Data learnability and training value; priority: P1; review depth: targeted full text by digest author
- Digest title: OnceSelect: Reusable Data Selection for Efficient Multimodal Instruction Tuning
- Digest status/evidence cell: Revision; v3; targeted full text
- Digest finding: A frozen CLIP-based pseudo-label selector with low-confidence pooling and diversity sampling retains 99.2% of the full-data nine-metric aggregate using 15% of LLaVA-625K, and the same subset transfers to Qwen3-VL and InternVL3. ([OnceSelect](https://arxiv.org/html/2605.26761v3)) Selector checkpoint selection uses a pseudo-label validation target of 0.60 rather than downstream answers, but the default 15% budget, 128 clusters, and CLIP backbone are justified by the best observed downstream aggregate. ([OnceSelect](https://arxiv.org/html/2605.26761v3))
- Digest relevance and boundary: This is a serious reusable structural baseline, not proof that sample value is model-invariant: fine-tuning uses one epoch and fixed seed 17, so full and subset runs differ in applied training exposure and lack a multi-seed uncertainty estimate. ([OnceSelect](https://arxiv.org/html/2605.26761v3)) The reported 0.68 GPU-hour initial selection and 0.18-hour reuse costs should be kept separate from complete training economics; test frozen choices on an untouched dataset under both matched-token and matched-epoch budgets. ([OnceSelect](https://arxiv.org/html/2605.26761v3))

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

- Current record page: https://arxiv.org/abs/2605.26761
- Versioned PDF: https://arxiv.org/pdf/2605.26761v3
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-00.xml` (SHA-256 `c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.26761 (captured bytes SHA-256 `6228e5d8bb3e9cc3419554b5161c90fd7c9671dd4e808ab4f77ff11a9e05d23f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 99

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

