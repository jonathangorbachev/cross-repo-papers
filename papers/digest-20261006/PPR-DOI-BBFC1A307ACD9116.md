---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BBFC1A307ACD9116
title: "When Evidence Changes: Evaluating Memory Repair and Re-reading in Language-Model Agents"
authors: ["Wenhui Chu"]
year: 2026
doi: "10.48550/arxiv.2610.03902"
doi_type: arxiv-repository-doi
arxiv: "2610.03902v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.03902"
latest_url: "https://arxiv.org/abs/2610.03902"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: October 6
digest_section: "Memory and continual learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "cad05812a6baa344d62e0f94e3fa3a9d19ddf3c7a729a88e96601652bfdf92a4"
datacite_json_sha256: "902b7cbe17bde6eede7370d73b9f3e5809d4672ab4ff2be0f9c0771e95cdf7c3"
arxiv_abs_html_sha256: "eeea2a42a80be69946208d1c67052a2b174ac297b11fca5eb8314cdda0c7947d"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# When Evidence Changes: Evaluating Memory Repair and Re-reading in Language-Model Agents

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

- Digest date: October 6; section: Memory and continual learning; priority: P1; review depth: targeted full text by digest author
- Digest title: When Evidence Changes: Evaluating Memory Repair and Re-reading in Language-Model Agents
- Digest status/evidence cell: New; v1; targeted full text
- Digest finding: Graph-local repair saves 5–10 times revision tokens relative to rebuilding, yet its complete held-out pipeline costs 3.5–4.3 times full re-reading on short records. [When Evidence Changes](https://arxiv.org/html/2610.03902v1) At about 10,000 tokens memory can undercut full re-reading after 2–14 uses, but source-filtered re-reading stays cheapest and extraction truncation contributes to memory's apparent saving. [When Evidence Changes](https://arxiv.org/html/2610.03902v1)
- Digest relevance and boundary: This is the clearest prospective-value control: price ingest, revision and every later use, then compare against source-filtered re-reading rather than only exhaustive rebuilding. [When Evidence Changes](https://arxiv.org/html/2610.03902v1) All four primary replacement tests are nonsignificant; small reused patient samples, no retrieval, lexical scoring and jointly changed prompts/representations prevent concluding that repair itself is causally ineffective. [When Evidence Changes](https://arxiv.org/html/2610.03902v1)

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

- Current record page: https://arxiv.org/abs/2610.03902
- Versioned PDF: https://arxiv.org/pdf/2610.03902v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-01.xml` (SHA-256 `cad05812a6baa344d62e0f94e3fa3a9d19ddf3c7a729a88e96601652bfdf92a4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.03902 (captured bytes SHA-256 `902b7cbe17bde6eede7370d73b9f3e5809d4672ab4ff2be0f9c0771e95cdf7c3`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 187

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

