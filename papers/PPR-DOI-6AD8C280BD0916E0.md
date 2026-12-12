---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6AD8C280BD0916E0
title: "WorldRoamBench: An Open-World Benchmark for Long-Horizon Stability of Interactive World Models"
authors: ["Ting-Bing Xu", "Jiacheng Sui", "Zhe Gao", "Kewei Shi", "Wenjin Yang", "Zhicheng Liu", "Zhaoxu Sun", "Mingchao Sun", "Hongyu Pan", "Fan Jiang", "Mu Xu", "Qi Fan", "Yang Gao", "Yong Li", "Baoquan Chen"]
year: 2026
doi: "10.48550/arxiv.2606.31672"
doi_type: arxiv-repository-doi
arxiv: "2606.31672v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2606.31672"
latest_url: "https://arxiv.org/abs/2606.31672"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CV", "cs.AI"]
primary_category: "cs.CV"
digest_dates: ["2026-09-18"]
source_paths: ["https://arxiv.org/abs/2606.31672v4", "https://arxiv.org/pdf/2606.31672v4", "https://api.datacite.org/dois/10.48550/arxiv.2606.31672", "/Users/jonathangorbachev/dev/9d-reasoning/world-models/literature.md"]
source_index_hit_count: 1
representative_source_path: "/Users/jonathangorbachev/dev/9d-reasoning/world-models/literature.md"
representative_source_sha256: "6aab914d121ff0258e9ef7e7a01d0a3ebce05e21b6a84fa2e1af51b8cdff39e2"
arxiv_abs_html_sha256: "05a67563628d1a087ceb17fb32849ca5a7a2950bb22364c31307a452bcf0dbe5"
datacite_json_sha256: "4149f0c7a5f094d4b782387204241c344faf0e655fc0ec8cfb56b68ea5e01cd1"
folded_digest_sha256: "164d13f1097ce5d51a6e382e32ed1fa3b272e76499c8a00ee17c5113c5e94061"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-19
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-folded-arxiv-digest
tags: [paper, external-literature, folded-arxiv-digest, metadata-only]
---

# WorldRoamBench: An Open-World Benchmark for Long-Horizon Stability of Interactive World Models

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Despite rapid progress in interactive world models (IWMs), existing benchmarks evaluate action following only at trajectory level and ignore memory and interaction physics. We introduce WorldRoamBench, an open-world benchmark for long-horizon stability across four dimensions, each with tailored innovations: (i) Action: per-frame action metric bypassing cross-model semantic scale disparity and exposing failures hidden by trajectory; (ii) Vision: segment-based drift metric capturing non-monotonic mid-sequence collapse missed by start-vs-end comparisons; (iii) Physics: controllability-gated evaluation over mechanics, optics, and 3D consistency, scoring plausibility under faithful action execution; (iv) Memory: action-decoupled protocol evaluating scene memory via transition-localized 3D point-cloud reconstruction and subject memory via tracking-plus-VLM reasoning. The benchmark comprises 600+ test cases across Nature, Urban, and Indoor scenes in first/third-person views with WASD 10-60s continuous interaction. Evaluating 10+ open/closed-source models reveals none reliably satisfies all dimensions; even the best achieves only moderate scores. Advances on WorldRoamBench are steps toward IWMs that are stable, physically grounded, memory-faithful, and deployable in real-world applications.

## Folded-digest context

This identity was nominated by the user-provided folded Sep 14–18 all-topics digest on: 2026-09-18. The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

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
- Exact-ID FTS hits: `1`.
- Representative original: `/Users/jonathangorbachev/dev/9d-reasoning/world-models/literature.md`
- Newline-inclusive SHA-256: `6aab914d121ff0258e9ef7e7a01d0a3ebce05e21b6a84fa2e1af51b8cdff39e2`
- This indexed mention is discovery context only, not another paper or an independent evidence vote.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2606.31672v4
- Versioned PDF: https://arxiv.org/pdf/2606.31672v4
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.31672
- Published: `2026-06-30`; latest revision: `2026-09-17`
- Retrieved arXiv HTML SHA-256: `05a67563628d1a087ceb17fb32849ca5a7a2950bb22364c31307a452bcf0dbe5`
- Retrieved DataCite JSON SHA-256: `4149f0c7a5f094d4b782387204241c344faf0e655fc0ec8cfb56b68ea5e01cd1`

## Related work

- [[SYN-FOLDED-ALL-TOPICS-ARXIV-DIGEST-20260918|Folded Sep 14–18 arXiv digest index]]
- [[Literature Map]]

## Extraction audit

- [x] Metadata and submission history verified against the live official arXiv page
- [x] DOI/arXiv title, author order, year, and landing-page agreement verified through DataCite
- [x] Latest arXiv version and withdrawal status recorded
- [x] Author abstract copied from official page metadata
- [x] Exact-ID source-index occurrence recorded
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
