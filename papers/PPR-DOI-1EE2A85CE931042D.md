---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1EE2A85CE931042D
title: "BridgeMem: Causal Dyadic Transition Residuals for Temporal Knowledge Graph Forecasting"
authors: ["Zeyan Li", "Libing Chen", "Shengda Zhuo", "Yin Tang", "Jianfeng Xu"]
year: 2026
doi: "10.48550/arXiv.2609.29268"
doi_type: arxiv-repository-doi
arxiv: "2609.29268v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29268"
latest_url: "https://arxiv.org/abs/2609.29268"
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
digest_priority: "Watch"
digest_section: "Memory systems, persistence, retrieval scope, and retention"
digest_announcement: "New; v1; abstract"
digest_link_title: "BridgeMem: Causal Dyadic Transition Residuals for Temporal Knowledge Graph Forecasting"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29268", "https://arxiv.org/abs/2609.29268", "https://arxiv.org/pdf/2609.29268", "https://api.datacite.org/dois/10.48550/arXiv.2609.29268"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "4066785f30b7f7c697cc8416075e399f8e27a47b0366c38ab4f71b75d3916e54"
datacite_json_sha256: "bf27fc22f9ae7f294c8ba1766c471004d66a41423c7fd27de02d96e5ee773900"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# BridgeMem: Causal Dyadic Transition Residuals for Temporal Knowledge Graph Forecasting

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Temporal knowledge graph forecasting aims to infer future relational facts from the temporal structure of observed events. Existing forecasters mainly summarize history through entity states, relation states, paths, or exact recurrence. These views often miss pair-specific transition evidence, that is, the way prior relations between the query actor and a candidate change the odds of the target relation. We introduce BridgeMem, which estimates this quantity as a residual added to the log scores of a frozen full-vocabulary forecaster. For each candidate, BridgeMem retrieves the pair's events that strictly precede t, encodes their relations, directions, and lags, and converts them into a likelihood-ratio correction. A support-adaptive empirical-Bayes reader trusts exact transition counts where they are abundant and backs off to a learned attention estimator where they are sparse. The backbone's own uncertainty gates the correction, so confident queries and candidates without dyadic history are left unchanged. On five benchmarks, BridgeMem improves on the strongest of nine baselines from 2021--2026 in all 20 filtered MRR and Hits@{1,3,10} comparisons, with MRR gains of 0.0213, 0.0164, 0.0216, 0.0112, and 0.0028 over the best prior result. These results show the value of explicit dyadic transition modeling.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Watch**
- Ledger section: **Memory systems, persistence, retrieval scope, and retention**
- Listing status: New; v1; abstract
- Digest link title: "BridgeMem: Causal Dyadic Transition Residuals for Temporal Knowledge Graph Forecasting"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** BridgeMem adds pair-specific temporal likelihood-ratio corrections to a frozen graph forecaster, backing off under sparse support and gating with uncertainty.

**Digest use / limitation:** Useful residual-memory design; temporal ordering labeled causal does not alone establish intervention-based causal identification.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29268`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29268
- Latest versioned abstract: https://arxiv.org/abs/2609.29268v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29268v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29268
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29268
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `4066785f30b7f7c697cc8416075e399f8e27a47b0366c38ab4f71b75d3916e54`
- Retrieved DataCite JSON SHA-256: `bf27fc22f9ae7f294c8ba1766c471004d66a41423c7fd27de02d96e5ee773900`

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
- Reason: outside the frozen C2C proposition: agent/robot memory lane, text or symbolic channel
