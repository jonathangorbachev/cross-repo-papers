---
type: paper
provenance: external-literature
paper_id: PPR-DOI-37B6A3A26BA2CFF2
title: "Readable Before Actionable: Causal Tracing of Indirect Prompt Injection"
authors: ["Zhe Yu", "Wenpeng Xing", "Xingxing Yang", "Meng Han"]
year: 2026
doi: "10.48550/arxiv.2610.05295"
doi_type: arxiv-repository-doi
arxiv: "2610.05295v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.05295"
latest_url: "https://arxiv.org/abs/2610.05295"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: October 6
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "97981db5581087734985854429ba20e199264dea17d2b436f2b7b383baa8f3e6"
datacite_json_sha256: "488b451ee7fdf1888e4ddffedb87e0d915177016e9ac9d14cd87dd6ac5d45f9b"
arxiv_abs_html_sha256: "12afa65cd8ef55183b828d7fd9eee529ebadefaeab31938d9be44df611f68e25"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# Readable Before Actionable: Causal Tracing of Indirect Prompt Injection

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

- Digest date: October 6; section: AI safety and alignment; priority: P1; review depth: abstract level by digest author
- Digest title: Readable Before Actionable: Causal Tracing of Indirect Prompt Injection
- Digest status/evidence cell: New; v1; abstract
- Digest finding: Counterfactual role probes can decode instruction-versus-data roles before strong tool-choice patch effects emerge in controlled Qwen tests. ([arXiv](https://arxiv.org/abs/2610.05295)) On AgentDojo, learned directions reduce attack success at pre-action or injected-span positions more than random positions, but single-position late-layer edits weaken in longer trajectories and directions transfer poorly across channels. ([arXiv](https://arxiv.org/abs/2610.05295))
- Digest relevance and boundary: This directly separates readable representations from actionable state edits and includes intervention-position controls rather than relying on probe accuracy alone. ([arXiv](https://arxiv.org/abs/2610.05295)) Span-wide and repeated edits are evaluated on the same evaluation set, so the abstract does not establish independently selected prospective policies, matched edit budgets or benign-task selectivity. ([arXiv](https://arxiv.org/abs/2610.05295))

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

- Current record page: https://arxiv.org/abs/2610.05295
- Versioned PDF: https://arxiv.org/pdf/2610.05295v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-04.xml` (SHA-256 `97981db5581087734985854429ba20e199264dea17d2b436f2b7b383baa8f3e6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.05295 (captured bytes SHA-256 `488b451ee7fdf1888e4ddffedb87e0d915177016e9ac9d14cd87dd6ac5d45f9b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 163

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

