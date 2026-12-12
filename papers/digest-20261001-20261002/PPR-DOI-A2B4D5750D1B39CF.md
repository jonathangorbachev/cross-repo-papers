---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A2B4D5750D1B39CF
title: "Refusal Localizes, the Damage Relocates: Safety Layers Under Few-Sample Fine-Tuning"
authors: ["Jungseob Lee", "Dongyub Jude Lee", "Sugyeong Eo", "Seongtae Hong", "Seungyoon Lee", "Heuiseok Lim"]
year: 2026
doi: "10.48550/arxiv.2610.00320"
doi_type: arxiv-repository-doi
arxiv: "2610.00320v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.00320"
latest_url: "https://arxiv.org/abs/2610.00320"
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
categories: ["cs.CL", "cs.CR", "cs.LG"]
primary_category: "cs.CL"
digest_date: October 2
digest_section: "AI safety and alignment"
digest_priority: P1
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "569175d601c0582a7f1682a06296a0381bc2dfc280737b5f44b63be727ba9230"
datacite_json_sha256: "8cf801ec3cd0360ddcdb3413c28d057c8876a9c22b3193ab8f48f7a5b34c0995"
arxiv_abs_html_sha256: "3af12282cebd4ccd0853b00052cfd05e3c8a1939836b2554163f2036926936fe"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# Refusal Localizes, the Damage Relocates: Safety Layers Under Few-Sample Fine-Tuning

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
- Digest title: Refusal Localizes, the Damage Relocates: Safety Layers Under Few-Sample Fine-Tuning
- Version/evidence cell: v1; targeted full text
- Digest finding: Clean-state patching localizes refusal recovery, yet freezing that prefix still leaves refusal near zero after one hundred harmful examples across six checkpoints. [arXiv full text](https://arxiv.org/html/2610.00320v1) Top-two singular-direction repair can work in a narrow regime but fails against a spread-update attacker, while a benign-calibrated spectral warning flags only 3 of 14 Llama repair failures. [arXiv full text](https://arxiv.org/html/2610.00320v1)
- Digest relevance and boundary: Treat this as a direct falsification test for converting localized features or low-rank edits into robust safety claims. The adaptive spectral-repair study is concentrated on Llama-3.1-8B, and random-direction controls are not matched for removed energy; preserve both boundaries. [arXiv full text](https://arxiv.org/html/2610.00320v1)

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

- Current record page: https://arxiv.org/abs/2610.00320
- Versioned PDF: https://arxiv.org/pdf/2610.00320v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `569175d601c0582a7f1682a06296a0381bc2dfc280737b5f44b63be727ba9230`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.00320 (captured bytes SHA-256 `8cf801ec3cd0360ddcdb3413c28d057c8876a9c22b3193ab8f48f7a5b34c0995`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 320

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

