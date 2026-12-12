---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2CAF1271793CACB1
title: "Proxy Policy Steering"
authors: ["Chuanruo Ning", "Tianrui Wang", "Wei-Chiu Ma", "Kuan Fang"]
year: 2026
doi: "10.48550/arxiv.2609.09148"
doi_type: arxiv-repository-doi
arxiv: "2609.09148v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2609.09148"
latest_url: "https://arxiv.org/abs/2609.09148"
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
digest_dates: ["2026-09-15"]
source_paths: ["https://arxiv.org/abs/2609.09148v3", "https://arxiv.org/pdf/2609.09148v3", "https://api.datacite.org/dois/10.48550/arxiv.2609.09148"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "9af7a4864198598501d0919caa79a1b15d0a399f7b237f65029f018d636dc9c7"
datacite_json_sha256: "1d87511e1f87b78845a5656f60a95cf52288432f0d797873c519f1e2fc293e31"
folded_digest_sha256: "164d13f1097ce5d51a6e382e32ed1fa3b272e76499c8a00ee17c5113c5e94061"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-19
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-folded-arxiv-digest
tags: [paper, external-literature, folded-arxiv-digest, metadata-only]
---

# Proxy Policy Steering

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Generalist robot policies carry broad manipulation priors from large-scale data, but specializing them to a new task remains the deployment bottleneck. This requires eliciting task-specific behavior from limited demonstrations without degrading their broad capabilities. We introduce Proxy Policy Steering (PPS), an inference-time adaptation method that resolves this challenge by training two lightweight proxy policies whose calibrated velocity-space difference steers the frozen base sampler. A reference proxy models the frozen base's behavior on target-task observations, and a task proxy, initialized from the reference, captures how this behavior changes under task supervision. Their difference forms a calibrated velocity-space residual that steers the frozen base sampler at every denoising step. We identify the conditions under which this residual isolates the change induced by task supervision, and validate them empirically. Because the base is never directly modified, its broad capabilities remain available at inference, including behaviors such as recovery from failure that the demonstrations themselves do not exercise. Adaptation requires only forward velocity predictions from the base, making PPS lightweight to train and applicable even without access to the base's parameters. On 8 real-world and 4 simulation manipulation tasks, PPS lifts the state-of-the-art pi 0.5 base policy by 53% absolute success rate on average, with zero-to-one gains on tasks the base never solves, while preserving the base's broad capabilities. PPS outperforms LoRA fine-tuning, from-scratch specialists, residual policies, and prior inference-time steering methods.

## Folded-digest context

This identity was nominated by the user-provided folded Sep 14–18 all-topics digest on: 2026-09-15. The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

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

- Versioned abstract: https://arxiv.org/abs/2609.09148v3
- Versioned PDF: https://arxiv.org/pdf/2609.09148v3
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.09148
- Published: `2026-09-08`; latest revision: `2026-09-13`
- Retrieved arXiv HTML SHA-256: `9af7a4864198598501d0919caa79a1b15d0a399f7b237f65029f018d636dc9c7`
- Retrieved DataCite JSON SHA-256: `1d87511e1f87b78845a5656f60a95cf52288432f0d797873c519f1e2fc293e31`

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
