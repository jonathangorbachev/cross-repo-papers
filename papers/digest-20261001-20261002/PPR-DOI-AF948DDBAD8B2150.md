---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AF948DDBAD8B2150
title: "Persistent Context Graphs for Efficient Memory Compaction in LLM Agents"
authors: ["Jingbo Yang", "Kwei-Herng Lai", "Xiaowen Wang", "Zhaoxuan Tan", "Pei Zhou", "Mengting Wan", "Yaar Harari", "Evgeniy Gabrilovich", "Shiyu Chang"]
year: 2026
doi: "10.48550/arxiv.2609.40118"
doi_type: arxiv-repository-doi
arxiv: "2609.40118v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.40118"
latest_url: "https://arxiv.org/abs/2609.40118"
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
digest_date: October 1
digest_section: "Memory and continual learning"
digest_priority: P2
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "0983d9456c134e1dd912f030c67d2b408d0582e44dbd7df627a5c02819436ff0"
datacite_json_sha256: "f14a38a553ed97d14f9c622057a5ec04924725cdd8e72402630903961d3185b7"
arxiv_abs_html_sha256: "89b740fbab535efeb37bd958b884f5e64acdeb15fbac0d891394e549dec4e40e"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# Persistent Context Graphs for Efficient Memory Compaction in LLM Agents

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

- Digest date: October 1; section: Memory and continual learning; priority: P2; review depth: abstract level by digest author
- Digest title: Persistent Context Graphs for Efficient Memory Compaction in LLM Agents
- Version/evidence cell: v1; abstract
- Digest finding: ReCAP preserves attention-derived importance and dependency links in a persistent context graph, then combines them with new-request relevance without model calls for selection. ([arXiv abstract](https://arxiv.org/abs/2609.40118)) Its abstract reports roughly halved historical context on SWE-Together at comparable quality and reduced estimated compaction/cold-restoration latency versus summarization. ([arXiv abstract](https://arxiv.org/abs/2609.40118))
- Digest relevance and boundary: Useful read/write separation when expired KV state makes re-encoding expensive. ([arXiv abstract](https://arxiv.org/abs/2609.40118)) Estimated latency and attention-derived importance should be tested against measured lifetime cost and request-distribution shifts, not treated as causal memory value. ([arXiv abstract](https://arxiv.org/abs/2609.40118))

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

- Current record page: https://arxiv.org/abs/2609.40118
- Versioned PDF: https://arxiv.org/pdf/2609.40118v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `0983d9456c134e1dd912f030c67d2b408d0582e44dbd7df627a5c02819436ff0`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.40118 (captured bytes SHA-256 `f14a38a553ed97d14f9c622057a5ec04924725cdd8e72402630903961d3185b7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 221

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

