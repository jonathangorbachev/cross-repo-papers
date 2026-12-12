---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5F5E35C15E0DD8E7
title: "AutoViewMem: Self-Configuring Orthogonal Views for Conversational Long-Term Memory"
authors: ["Zijie Cao", "Xijun Qu", "Zhicheng Gu", "Xiaoshu Chen", "Duanyang Yuan", "Yanning Hou", "Sihang Zhou", "Jianxing Gong", "Jian Huang", "Yang Mei"]
year: 2026
doi: "10.48550/arxiv.2609.21940"
doi_type: arxiv-repository-doi
arxiv: "2609.21940v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.21940"
latest_url: "https://arxiv.org/abs/2609.21940"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_dates: ["2026-09-21"]
digest_status: "promote/watch"
digest_lane: "orthogonal memory views / long-term memory"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.21940", "https://arxiv.org/abs/2609.21940", "https://arxiv.org/pdf/2609.21940", "https://api.datacite.org/dois/10.48550/arxiv.2609.21940"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "1f2e79c53f8fc6bcc1777937afce34ab81e5d03642659ca231fbde69d49af110"
arxiv_export_xml_sha256: "86d7b94ed60867f096eaadae0cc9c4729e52486d749d3ec0319d60ce4daad4cc"
datacite_json_sha256: "1f337c0a5061aa5f30060c4bbbdf15e138a2644c247886414633fb8d3e1d0d81"
digest_artifact_sha256: "a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# AutoViewMem: Self-Configuring Orthogonal Views for Conversational Long-Term Memory

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Long-term memory is essential for large language model (LLM) agents to maintain consistency and personalization over extended interactions. Existing memory systems typically rely on fixed granularities or static schemas, but these designs struggle when heterogeneous information, such as preferences, events, constraints, and temporal updates, is embedded in a single mixed representation. The resulting semantic interference makes top-K retrieval sensitive to noise and often leaves relevant evidence poorly ranked. We present AutoViewMem, a data-driven framework that organizes long-term conversational memory into self-configuring, low-overlap semantic views before indexing. AutoViewMem discovers candidate views from interaction traces, selects a compact complementary view set, and uses these views to guide write-time structured extraction of provenance-grounded memories. This representation-first design moves semantic disentanglement from retrieval time to write time, allowing standard top-K similarity search to retrieve focused evidence without explicit routing or iterative retrieval. We further apply offline consolidation to improve memory compactness and consistency. Experiments on the LoCoMo and PersonaMem benchmarks, under both Qwen3-8B and Qwen3-14B backbones, show that AutoViewMem improves long-horizon question answering and personalization over strong memory baselines while preserving a simple inference pipeline.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-21 (digest artifact SHA-256 `a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613`). The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

### Digest classification

- Digest verdict: **promote/watch**
- Lane: **orthogonal memory views / long-term memory**
- Digest section: promote/watch list

### Digest-provided relevance

The following interpretation came from the user-supplied Sep 21 digest; it is not a verified quotation or full-text finding.

**What it adds:** Organizes long-term conversational memory into self-configuring low-overlap semantic views before indexing.

**9D read:** Watch for memory-system design; low-overlap orthogonal views are relevant to the user's memory-system question but not robot-specific.

**Caveat:** Conversational memory, not robot policy memory.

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

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.21940
- Latest versioned abstract: https://arxiv.org/abs/2609.21940v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.21940v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.21940
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.21940
- Published: `2026-09-18`; latest revision (v1): `2026-09-18`
- Version history: v1 (2026-09-18)
- Retrieved arXiv HTML SHA-256: `1f2e79c53f8fc6bcc1777937afce34ab81e5d03642659ca231fbde69d49af110`
- Retrieved export API XML SHA-256: `86d7b94ed60867f096eaadae0cc9c4729e52486d749d3ec0319d60ce4daad4cc`
- Retrieved DataCite JSON SHA-256: `1f337c0a5061aa5f30060c4bbbdf15e138a2644c247886414633fb8d3e1d0d81`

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
