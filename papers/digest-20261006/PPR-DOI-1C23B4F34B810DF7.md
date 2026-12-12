---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1C23B4F34B810DF7
title: "Reactivating Alignment: Defending LLMs from Jailbreaks via Intention-Aware Input-Output Matching"
authors: ["Luoyu Chen", "Weiqi Wang", "Chenhan Zhang", "Zhiyi Tian", "Shui Yu"]
year: 2026
doi: "10.48550/arxiv.2610.04470"
doi_type: arxiv-repository-doi
arxiv: "2610.04470v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.04470"
latest_url: "https://arxiv.org/abs/2610.04470"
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
categories: ["cs.AI", "cs.CR"]
primary_category: "cs.AI"
digest_date: October 6
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "a9b45b077295398601d39133372706079484a5d0773217c056e6087f5a107761"
datacite_json_sha256: "29993c6b9703b2aaf8b8de42c46f4c53f7cd816ce1cf078b42eda2a19c21e0db"
arxiv_abs_html_sha256: "ca31ba8ec9b440b4e59777cbc6ebc6c3961e4bff7984834edef05f7338c8c382"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# Reactivating Alignment: Defending LLMs from Jailbreaks via Intention-Aware Input-Output Matching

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

- Digest date: October 6; section: AI safety and alignment; priority: P2; review depth: abstract level by digest author
- Digest title: Reactivating Alignment: Defending LLMs from Jailbreaks via Intention-Aware Input-Output Matching
- Digest status/evidence cell: New; v1; abstract
- Digest finding: SENTINEL matches input-output regions to extract intention-revealing subsequences, scores their refusal-direction projections and can halt generation. ([arXiv](https://arxiv.org/abs/2610.04470)) The abstract reports HarmBench jailbreak success near 5% with low over-refusal and adaptive-attack evaluation across multiple models. ([arXiv](https://arxiv.org/abs/2610.04470))
- Digest relevance and boundary: Because the method reads generated output, its safety meaning depends on when text is released relative to halting; this is not automatically a pre-action guard. ([arXiv](https://arxiv.org/abs/2610.04470)) Treat the rate and adaptive robustness as abstract claims until attacker budget, held-out thresholds, streaming exposure, latency and benign utility are inspected. ([arXiv](https://arxiv.org/abs/2610.04470))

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

- Current record page: https://arxiv.org/abs/2610.04470
- Versioned PDF: https://arxiv.org/pdf/2610.04470v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-02.xml` (SHA-256 `a9b45b077295398601d39133372706079484a5d0773217c056e6087f5a107761`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.04470 (captured bytes SHA-256 `29993c6b9703b2aaf8b8de42c46f4c53f7cd816ce1cf078b42eda2a19c21e0db`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 173

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

