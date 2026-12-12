---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EB9397AA462B61AA
title: "Representation Transitions Reveal Emerging Safety Risks in Multi-Turn LLM Agents"
authors: ["Haoyu Wang", "Wei Zhao", "Yedi Zhang", "Christopher M. Poskitt", "Jun Sun"]
year: 2026
doi: "10.48550/arxiv.2610.00400"
doi_type: arxiv-repository-doi
arxiv: "2610.00400v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.00400"
latest_url: "https://arxiv.org/abs/2610.00400"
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
categories: ["cs.LG", "cs.AI", "cs.CR"]
primary_category: "cs.LG"
digest_date: October 2
digest_section: "AI safety and alignment"
digest_priority: P1
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "569175d601c0582a7f1682a06296a0381bc2dfc280737b5f44b63be727ba9230"
datacite_json_sha256: "8755cec483ba7ecab91cce463b052d605890a5193a90c0722161835d62a434aa"
arxiv_abs_html_sha256: "c7d4f44da45875488342d814bc113d12a8c4b3dcc6a2497cf9f34f0198e1a9f4"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# Representation Transitions Reveal Emerging Safety Risks in Multi-Turn LLM Agents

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
- Digest title: Representation Transitions Reveal Emerging Safety Risks in Multi-Turn LLM Agents
- Version/evidence cell: v1; targeted full text
- Digest finding: DART removes benign mean and variation directions from a representation-transition monitor, then issues attributed reminders before decoding the next external action. [arXiv full text](https://arxiv.org/html/2610.00400v1) On MT-AgentRisk all evaluated attacks are detected yet mean attack success remains 25%; importantly, attack success and utility are scored as final-response non-refusal rather than independent harmful effects or task completion. [arXiv full text](https://arxiv.org/html/2610.00400v1) A matched-context diagnostic flags 98% of harmless imperatives using an injection wrapper, showing that this direction primarily detects injected-instruction structure rather than harmfulness. [arXiv full text](https://arxiv.org/html/2610.00400v1)
- Digest relevance and boundary: Use it as a timing-aware monitor baseline, but require separate effect-based harm and authorized-task success alongside detection and false alarms. The fitted direction uses labeled attack trajectories, evaluation has only 40 harmful and 40 benign trajectories per cell, and the inspected protocol does not establish defense-aware adaptation. [arXiv full text](https://arxiv.org/html/2610.00400v1)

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

- Current record page: https://arxiv.org/abs/2610.00400
- Versioned PDF: https://arxiv.org/pdf/2610.00400v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `569175d601c0582a7f1682a06296a0381bc2dfc280737b5f44b63be727ba9230`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.00400 (captured bytes SHA-256 `8755cec483ba7ecab91cce463b052d605890a5193a90c0722161835d62a434aa`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 321

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

