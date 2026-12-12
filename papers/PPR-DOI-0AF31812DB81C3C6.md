---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0AF31812DB81C3C6
title: "Let Training Guide Selection: Online Synthetic Data Filtering via Real-Anchored Utility"
authors: ["Yanran Wu", "Sana Lakdawala", "Renzo Tassara Miller", "Chongyang Bai", "Sharath Ciddu", "Shivendra Pratap Singh", "Kungang Li", "Sandeep Pandey", "Chunwei Liu"]
year: 2026
doi: "10.48550/arXiv.2609.29988"
doi_type: arxiv-repository-doi
arxiv: "2609.29988v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29988"
latest_url: "https://arxiv.org/abs/2609.29988"
identity_status: verified-arxiv+datacite-doi
datacite_title_agrees: true
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_dates: ["2026-09-25"]
digest_priority: "Read first"
digest_section: "Data valuation, learnability, curriculum, and intervention effects"
digest_announcement: "New; v1; targeted full text"
digest_link_title: "Let Training Guide Selection: Online Synthetic Data Filtering via Real-Anchored Utility"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29988", "https://arxiv.org/abs/2609.29988", "https://arxiv.org/pdf/2609.29988", "https://api.datacite.org/dois/10.48550/arXiv.2609.29988"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "3ff0f8b49b81696e525d70b545a13f7134587a10adc8733f15646d2fbff4a3e3"
datacite_json_sha256: "00fe7f41a992c00b863dfdf29dfdb6572c802d06906838ee8a916c010a021f76"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Let Training Guide Selection: Online Synthetic Data Filtering via Real-Anchored Utility

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Synthetic data can scale training supervision when real-world data are limited, but noise and distribution mismatch can reduce its value. Existing synthetic data selection methods often emphasize fidelity or diversity rather than the learner's evolving needs. We propose FROST, an online framework that estimates synthetic-data utility through gradient feedback anchored in real training data. It calibrates batch utility against recent history to determine when filtering is needed and filters samples only in out-of-band batches to determine what to retain, without an external verifier or held-out validation set. Experiments on two public benchmarks for image classification and LLM fine-tuning for text-to-SQL show that FROST filters out around 20--30% of the synthetic data while improving real-task performance compared with training on the full synthetic data pool. We further apply FROST during training in a large-scale industrial ads re-ranking system, achieving significant performance gains over a highly optimized production baseline, demonstrating its effectiveness and generalizability.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Read first**
- Ledger section: **Data valuation, learnability, curriculum, and intervention effects**
- Listing status: New; v1; targeted full text
- Digest link title: "Let Training Guide Selection: Online Synthetic Data Filtering via Real-Anchored Utility"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** FROST scores synthetic examples by alignment with a bias-corrected EMA of real training gradients, using batch-history calibration before selective filtering; no held-out validation set is used.

**Digest use / limitation:** Closest new online selection baseline. Local first-order real-loss utility is not exact retraining value, and public gains lack reported confidence intervals.

## System and setting

Not independently extracted beyond the author-reported abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative claims remain ineligible for load-bearing synthesis until checked against immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

This record establishes identity and discoverability only. It does not establish proposition-level comparability with a 9D experiment, scientific independence, external consensus, or implementation readiness.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, effect sizes, implementation details, or research-group and dataset lineage.

## Local corpus occurrence

- Corpus snapshot: `[[Corpus Snapshot Receipt|corpus-92b04db81c08890e2d3e26df]]`.
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29988`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29988
- Latest versioned abstract: https://arxiv.org/abs/2609.29988v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29988v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29988
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29988
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `3ff0f8b49b81696e525d70b545a13f7134587a10adc8733f15646d2fbff4a3e3`
- Retrieved DataCite JSON SHA-256: `00fe7f41a992c00b863dfdf29dfdb6572c802d06906838ee8a916c010a021f76`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925|All-Topics arXiv Digest for 9D, 2026-09-25]]
- [[Literature Map]]

## Extraction audit

- [x] Metadata and submission history verified against the live official arXiv page
- [x] DOI/arXiv title, author order, year, and landing-page agreement checked through DataCite
- [x] Latest arXiv version and withdrawal status recorded
- [x] Author abstract copied from official export API metadata
- [x] Exact-ID source-index occurrence recorded (corpus snapshot bound)
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

## C2C relevance (classified 2026-09-26)

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **excluded**.
- Reason: outside the frozen C2C proposition: learnability/data-value lane (belongs to the learner-state program, not the bridge)
