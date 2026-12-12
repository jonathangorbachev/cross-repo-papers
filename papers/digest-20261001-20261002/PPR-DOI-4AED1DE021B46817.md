---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4AED1DE021B46817
title: "Safety of Latent Communication in Multi-Agent Systems"
authors: ["Muhammad Huzaifa", "Sina Mavali", "Thorsten Eisenhofer"]
year: 2026
doi: "10.48550/arxiv.2609.39788"
doi_type: arxiv-repository-doi
arxiv: "2609.39788v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.39788"
latest_url: "https://arxiv.org/abs/2609.39788"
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
categories: ["cs.AI", "cs.LG", "cs.MA"]
primary_category: "cs.AI"
digest_date: October 1
digest_section: "AI safety and alignment"
digest_priority: P2
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "5e03f60071c9e7348d564f2e4340103989ea10abe394ea5714dcf968f4c91063"
datacite_json_sha256: "6133aa3b2856fcc575213d74544501899bf1f47126009b9f63d9e89079e11536"
arxiv_abs_html_sha256: "f98273d2c7a538eb1dc96c6a0606d33e4b1d6b9276adf441957827341dc5d974"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# Safety of Latent Communication in Multi-Agent Systems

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

- Digest date: October 1; section: AI safety and alignment; priority: P2; review depth: abstract level by digest author
- Digest title: Safety of Latent Communication in Multi-Agent Systems
- Version/evidence cell: v1; abstract; appears both dates
- Digest finding: Safety of Latent Communication finds that benign training of links between frozen aligned agents can increase harmful compliance relative to textual communication. [arXiv abstract](https://arxiv.org/abs/2609.39788) Optimizing or poisoning those links strengthens the failure, while safety-oriented link repair reduces harmful compliance without changing the agents. [arXiv abstract](https://arxiv.org/abs/2609.39788)
- Digest relevance and boundary: Treat communication adapters and their training data as part of the safety boundary rather than inheriting the backbone's alignment label. The demonstrated threat grants control over trainable communication links; it should not be generalized to every text-only multi-agent deployment. [arXiv abstract](https://arxiv.org/abs/2609.39788)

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

- Current record page: https://arxiv.org/abs/2609.39788
- Versioned PDF: https://arxiv.org/pdf/2609.39788v2
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `5e03f60071c9e7348d564f2e4340103989ea10abe394ea5714dcf968f4c91063`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.39788 (captured bytes SHA-256 `6133aa3b2856fcc575213d74544501899bf1f47126009b9f63d9e89079e11536`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 197

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

