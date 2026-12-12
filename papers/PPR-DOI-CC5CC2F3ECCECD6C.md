---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CC5CC2F3ECCECD6C
title: "Complementary Roles of Activation and Parametric Memory in Few-Shot Learning"
authors: ["Miaohe Niu", "Runsong Zhao", "Xinyu Liu", "Bo Jin", "Yucheng Qiao", "Chunliang Zhang", "Jingbo Zhu", "Tong Xiao"]
year: 2026
doi: "10.48550/arxiv.2609.28250"
doi_type: arxiv-repository-doi
arxiv: "2609.28250v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.28250"
latest_url: "https://arxiv.org/abs/2609.28250"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_dates: ["2026-09-24"]
digest_priority: "Promote"
digest_section: "Memory architectures, retention, unlearning, and agent state"
digest_announcement: "New listing"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.28250", "https://arxiv.org/abs/2609.28250", "https://arxiv.org/pdf/2609.28250", "https://api.datacite.org/dois/10.48550/arxiv.2609.28250"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "b55c704350e4656e7c11493c6cb351872d628b28fb5863286ffa573384ce986a"
datacite_json_sha256: "1f34f0eca0d134d34f08d9de1ba5cec33a476b4429a088c47cf20c1bf12bb4b0"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "partial/changed estimand"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Complementary Roles of Activation and Parametric Memory in Few-Shot Learning

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> At test time, large language models (LLMs) can encode historical information in activation memory (i.e., KV caches) and parametric memory (i.e., updated parameters). While activation memory is generally considered effective for factual recall and parametric memory for learning new tasks, their interplay remains unclear. In this work, we systematically investigate the role of memory in few-shot learning through controlled experiments. We find that activation memory is superior for recalling facts, whereas parametric memory does not consistently outperform activation memory in task learning. Moreover, our experiments show that the composite task, Conditional Arithmetic, requires the synergy of both memory types. Through neuron-level analysis, we find that the model activates distinct sets of neurons when accessing the same historical information through activation versus parametric memory. When both memory types are combined, the model recruits neurons from both sets, which is crucial for solving Conditional Arithmetic. These findings suggest that neither memory mechanism alone is sufficient for this composite task, highlighting the importance of their collaboration.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **Memory architectures, retention, unlearning, and agent state**
- Listing status: New listing

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** Controlled few-shot tasks compare KV/activation memory and updated-parameter memory; their combination is needed for the tested Conditional Arithmetic task.

**Digest use / limitation:** Track the storage mechanism as part of state. Complementarity is task-specific rather than a universal preference for parametric memory.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.28250`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.28250
- Latest versioned abstract: https://arxiv.org/abs/2609.28250v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.28250v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.28250
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.28250
- Published: `2026-09-23`; latest update: `2026-09-23`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `b55c704350e4656e7c11493c6cb351872d628b28fb5863286ffa573384ce986a`
- Retrieved DataCite JSON SHA-256: `1f34f0eca0d134d34f08d9de1ba5cec33a476b4429a088c47cf20c1bf12bb4b0`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924|All-Topics arXiv Digest for 9D, 2026-09-24]]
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

## C2C relevance (classified 2026-09-24)

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **partial/changed estimand**.
- Reason: KV-cache 'activation memory' vs parametric memory recruit distinct neuron sets; C2C writes into the receiver's KV cache, so the neuron-level read pathway is the adjacent question. Few-shot task setting, single model, no cross-model write.
- Limit: method or finding transfers; population/intervention differs from the frozen proposition
