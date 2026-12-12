---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0AF31812DB81C3C6
title: "Let Training Guide Selection: Online Synthetic Data Filtering via Real-Anchored Utility"
authors: ["Wu, Yanran", "Lakdawala, Sana", "Miller, Renzo Tassara", "Bai, Chongyang", "Ciddu, Sharath", "Singh, Shivendra Pratap", "Li, Kungang", "Pandey, Sandeep", "Liu, Chunwei"]
year: 2026
doi: "10.48550/arxiv.2609.29988"
doi_type: arxiv-repository-doi
arxiv: "2609.29988v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.29988"
latest_url: "https://arxiv.org/abs/2609.29988"
identity_status: verified-arxiv+datacite-doi-identity
doi_identity_verified: true
doi_identity_failures: []
record_status: active
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: arxiv-preprint
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-09-25
digest_priority: "Read first"
digest_section: "Data valuation, learnability, curriculum, and intervention effects"
review_depth: targeted-full-text-by-digest-author
query_relevance: Read now
reading_rank: 1
arxiv_abs_html_sha256: "3ff0f8b49b81696e525d70b545a13f7134587a10adc8733f15646d2fbff4a3e3"
datacite_json_sha256: "00fe7f41a992c00b863dfdf29dfdb6572c802d06906838ee8a916c010a021f76"
digest_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-20260925
digest_source: "[[syntheses/digest-20260925/SYN-GRADIENT-SELECTION-DIGEST-20260925|September 25 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only, digest-20260925]
---

# Let Training Guide Selection: Online Synthetic Data Filtering via Real-Anchored Utility

> **Verification boundary:** identity, ordered listed authors, year and current version/status were re-derived by the publisher from the retrieved official arXiv abstract-page bytes and DataCite bytes as retrieved. The copies durable under `attachments/arxiv-digest-20260925-173008/` are extracted metadata only: `official-abs-<id>.txt` carries the extracted identity fields (the full raw arXiv HTML is not reproduced there) and `datacite-<id>.json` is byte-identical to the retrieved DataCite bytes. This note's own raw arXiv source bytes are not copied into the curated paper collection or the durable attachment bundle either; they stay at the absolute path `/Users/jonathangorbachev/dev/cross-repo-papers/.cache/arxiv-digest-20260925-173008/prep/raw/abs_2609.29988.html`. DOI title, ordered listed authors, year, DOI id and landing page were compared against the retrieved DataCite bytes and **agreed**; the DOI is the arXiv repository DOI. HTTP 200 alone is not identity verification. The repository DOI establishes no journal publication and no peer review. The paper text, tables, figures, methods, proofs and results have NOT been audited here, and no comparative efficacy, replication or consensus eligibility is asserted. The downloaded abstract is deliberately not reproduced in this note.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved abstract-page bytes).
- Positive-evidence eligibility: **not assessed**. Active metadata is not a proof audit, a comparative efficacy result, or consensus eligibility. Scientific claim eligibility: **not assessed**.

## User-supplied triage (NOT verified by this note)

The row below is frozen user-supplied digest text, preserved verbatim for provenance. It is triage, not a quotation from the paper and not independently extracted evidence.

- Digest priority: Read first
- Listing status: New; v1; targeted full text
- Digest finding: FROST scores synthetic examples by alignment with a bias-corrected EMA of real training gradients, using batch-history calibration before selective filtering; no held-out validation set is used. ([arXiv](https://arxiv.org/html/2609.29988v1))
- Recorded limitation / boundary: Closest new online selection baseline. Local first-order real-loss utility is not exact retraining value, and public gains lack reported confidence intervals.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version, identifiers, categories above); no author abstract is reproduced and no paper-reported result is restated as verified here.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative claims stay ineligible for load-bearing synthesis until checked against immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Query relevance for this digest: **Read now**, reading rank 1 within Read now. Reason recorded by the digest analyst: Closest online gradient-selection comparator; real-gradient EMA, conditional batch filtering, matched-drop random controls, Spider executable evaluation.

Changed-estimand / mismatch limit: Full fine-tuning of Qwen2.5-Coder-0.5B-Instruct with LM-head scoring, real-plus-SynSQL data; not fixed-initialization all-LoRA-B Tulu selection. Do not silently add a ninth method.

Relevance tier is a reading judgment, not study eligibility, generality, or proof.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, effect sizes, implementation details, or research-group and dataset lineage. Independence group: unresolved.

## Exact source locations

- Current record page: https://arxiv.org/abs/2609.29988
- Latest versioned PDF: https://arxiv.org/pdf/2609.29988v1
- Official export API batches: https://export.arxiv.org/api/query?id_list=2609.29988,2609.30185,2609.30264,2609.29546,2609.29499,2609.28782,2609.29551,2609.29144,2609.29545,2609.29278,2609.28609,2609.30063,2609.29109,2609.29166,2609.29000,2609.28807,2609.29060,2609.29409,2609.29951,2609.30198&max_results=20
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.29988
- Retrieved arXiv abstract-page bytes (absolute raw source path kept by preparation inside this vault's `.cache` operation, outside the curated paper collection and the durable attachment bundle; operation-relative `raw/abs_2609.29988.html`, not republished): `/Users/jonathangorbachev/dev/cross-repo-papers/.cache/arxiv-digest-20260925-173008/prep/raw/abs_2609.29988.html` SHA-256 `3ff0f8b49b81696e525d70b545a13f7134587a10adc8733f15646d2fbff4a3e3` (HTTP status from retrieval index; hash re-checked here)
- Retrieved DataCite bytes: `raw/datacite_2609.29988.json` SHA-256 `00fe7f41a992c00b863dfdf29dfdb6572c802d06906838ee8a916c010a021f76`
- Frozen digest artifact: `attachments/arxiv-digest-20260925-173008/digest.md` SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`
- Version history recorded: v1

## Related work

- [[syntheses/digest-20260925/SYN-GRADIENT-SELECTION-DIGEST-20260925|September 25 digest import and gradient-selection relevance]]
- [[papers/digest-20260925/README|September 25 digest paper collection]]
- [[maps/ARXIV-20260925-READING-MAP|September 25 arXiv reading map]]

## Extraction audit

- [x] Identity re-derived from retrieved official bytes (preparation status labels not used)
- [x] Title compared across API bytes and abstract-page bytes
- [x] Ordered listed authors compared across abstract-page, API and DataCite bytes
- [x] Year, DOI id and arXiv landing identity compared against DataCite bytes
- [x] Current version and withdrawal status recorded
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
