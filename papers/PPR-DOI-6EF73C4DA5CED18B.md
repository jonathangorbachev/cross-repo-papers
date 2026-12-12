---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6EF73C4DA5CED18B
title: "StageGuard: Learning Stage Transitions for Long-Horizon Robot Tasks via Agentic Distillation"
authors: ["Jinbang Huang", "Yuanzhao Hu", "Zhiyuan Li", "Ran Qi", "Yixin Xiao", "Yangzheng Wu", "Tengyue Ba", "Zhanguang Zhang", "Yingxue Zhang"]
year: 2026
doi: "10.48550/arxiv.2609.20791"
doi_type: arxiv-repository-doi
arxiv: "2609.20791v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.20791"
latest_url: "https://arxiv.org/abs/2609.20791"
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
digest_dates: ["2026-09-18"]
source_paths: ["https://arxiv.org/abs/2609.20791v1", "https://arxiv.org/pdf/2609.20791v1", "https://api.datacite.org/dois/10.48550/arxiv.2609.20791"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "5f739f7c11a139f375c7eac4c692e07cd8cf4370899523a4e946b5b7e6eb29ed"
datacite_json_sha256: "1f8d0300d841432c31f4a47fb400b98b14be440ae55334ad4d4766420194ecb4"
folded_digest_sha256: "164d13f1097ce5d51a6e382e32ed1fa3b272e76499c8a00ee17c5113c5e94061"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-19
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-folded-arxiv-digest
tags: [paper, external-literature, folded-arxiv-digest, metadata-only]
---

# StageGuard: Learning Stage Transitions for Long-Horizon Robot Tasks via Agentic Distillation

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Hierarchical planning frameworks combine skills from multiple robot control policies for long-horizon task execution, where determining when to terminate the current skill and advance to the next subtask is essential. Existing approaches often rely on pre-designed completion signal checkers that are hard to obtain in real-world execution. Large-scale vision-language models (VLMs) offer strong reasoning capabilities, but their decision boundaries are not inherently aligned with task completion criteria, while cloud deployment and lengthy reasoning introduce substantial latency, limiting real-time monitoring. We propose StageGuard, an agentic distillation framework for accurate and efficient stage-transition decisions. StageGuard combines teacher-model reasoning with demonstration trajectories to generate structured explanations of subtask completion and policy switching. A lightweight student VLM uses these explanations to generate compact self-explanations, which are used for supervised fine-tuning. We evaluate stage-transition prediction on trajectories from two benchmarks and assess closed-loop task success through integration into hierarchical robot control on BEHAVIOR-1K, with further validation on real robots. Results show substantial improvements in stage-transition prediction while supporting efficient online monitoring.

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
- Exact-ID FTS hits: `0`.
- This paper was nominated by the user-provided folded digest and is absent from the bound Sep 4 source snapshot.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2609.20791v1
- Versioned PDF: https://arxiv.org/pdf/2609.20791v1
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.20791
- Published: `2026-09-17`; latest revision: `2026-09-17`
- Retrieved arXiv HTML SHA-256: `5f739f7c11a139f375c7eac4c692e07cd8cf4370899523a4e946b5b7e6eb29ed`
- Retrieved DataCite JSON SHA-256: `1f8d0300d841432c31f4a47fb400b98b14be440ae55334ad4d4766420194ecb4`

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
