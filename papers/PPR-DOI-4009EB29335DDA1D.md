---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4009EB29335DDA1D
title: "SeeQ: Training Generalist Value Functions for Long-Horizon Robotic Manipulation"
authors: ["Saksham Singh", "Zheyuan Hu", "Max Sobol Mark", "Jeffrey Yu", "Zackory Erickson", "Aviral Kumar"]
year: 2026
doi: "10.48550/arxiv.2609.22085"
doi_type: arxiv-repository-doi
arxiv: "2609.22085v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.22085"
latest_url: "https://arxiv.org/abs/2609.22085"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_dates: ["2026-09-21"]
digest_status: "promote/watch"
digest_lane: "generalist value functions / long-horizon manipulation"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.22085", "https://arxiv.org/abs/2609.22085", "https://arxiv.org/pdf/2609.22085", "https://api.datacite.org/dois/10.48550/arxiv.2609.22085"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "3bd401bccaf8797cffcdecea6075dbceba456e419283e70206c0f00619e86d38"
arxiv_export_xml_sha256: "7261636806bf856b2c0576eee108fa2ad8cb15e6227d03f14afc15fa1649c40f"
datacite_json_sha256: "e5fc852c30a0c9dd4fffc5816ce6056e3337aa0f1a2062285df214d3f5748965"
digest_artifact_sha256: "a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# SeeQ: Training Generalist Value Functions for Long-Horizon Robotic Manipulation

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Despite rapid progress, generalist robot policies remain brittle on complex, long-horizon tasks that comprise multiple stages or require repeated attempts and deliberation on the same underlying stage before success. Q-value functions can improve these policies by ranking candidate actions or guiding policy improvement, but learning from sparse task-level rewards entails long credit-assignment horizons, difficult Bellman backups, and broad data-coverage requirements. We introduce SeeQ (Subtask-elicited Q-functions), which instead learns Q-values for the currently active subtask. This shortens the value-prediction horizon and enables effective learning with temporal-difference (TD) objectives. During training, subtask-level annotations present in offline robot data provide the decomposition and enable learning from broad, potentially suboptimal robot datasets. To eliminate the need for human annotations or modular subtask prediction systems at test time, our Q-function architecture is trained to autoregressively predict the active subtask in natural language before estimating its value. We instantiate SeeQ using a base vision-language backbone, pretrain it on diverse open-source robot manipulation data, and finetune it on downstream tasks. Across four real-world manipulation tasks on two bimanual robot platforms, the SeeQ value function substantially improves best-of-N policy steering.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-21 (digest artifact SHA-256 `a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613`). The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

### Digest classification

- Digest verdict: **promote/watch**
- Lane: **generalist value functions / long-horizon manipulation**
- Digest section: promote/watch list

### Digest-provided relevance

The following interpretation came from the user-supplied Sep 21 digest; it is not a verified quotation or full-text finding.

**What it adds:** Trains generalist value functions for long-horizon robotic manipulation, directly relevant to \(Q\).

**9D read:** Watch closely because a learned value function is a plausible \(Q\) component, but it is not itself data valuation.

**Caveat:** Value functions can be biased and need calibration.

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
- Exact-ID FTS phrase hits: `0`.
- Full-body substring scan of the indexed corpus (4,320 documents): `0`.
- This paper was nominated by the user-provided Sep 21 digest and is absent from the bound Sep 4 source snapshot.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.22085
- Latest versioned abstract: https://arxiv.org/abs/2609.22085v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.22085v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.22085
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.22085
- Published: `2026-09-18`; latest revision (v1): `2026-09-18`
- Version history: v1 (2026-09-18)
- arXiv comment field: Website: : https://saksham002.github.io/seeq/
- Retrieved arXiv HTML SHA-256: `3bd401bccaf8797cffcdecea6075dbceba456e419283e70206c0f00619e86d38`
- Retrieved export API XML SHA-256: `7261636806bf856b2c0576eee108fa2ad8cb15e6227d03f14afc15fa1649c40f`
- Retrieved DataCite JSON SHA-256: `e5fc852c30a0c9dd4fffc5816ce6056e3337aa0f1a2062285df214d3f5748965`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921|All-Topics arXiv Digest for 9D Lanes, 2026-09-21]]
- [[Literature Map]]

## Extraction audit

- [x] Metadata and submission history verified against the live official arXiv page
- [x] DOI/arXiv title, author order, year, and landing-page agreement checked through DataCite
- [x] Latest arXiv version and withdrawal status recorded
- [x] Author abstract copied from official page metadata
- [x] Exact-ID source-index occurrence recorded (corpus snapshot bound)
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
