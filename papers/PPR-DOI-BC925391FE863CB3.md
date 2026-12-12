---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BC925391FE863CB3
title: "Schema-Adaptive Action-Conditioned JEPA for Cross-Machine CNC Transfer under Partial Sensor Overlap"
authors: ["Ayoub Louaye Bouaziz", "Matthieu Ostertag", "Anton Demasles"]
year: 2026
doi: "10.48550/arxiv.2609.16071"
doi_type: arxiv-repository-doi
arxiv: "2609.16071v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.16071"
latest_url: "https://arxiv.org/abs/2609.16071"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_dates: ["2026-09-16"]
source_paths: ["https://arxiv.org/abs/2609.16071v1", "https://arxiv.org/pdf/2609.16071v1", "https://api.datacite.org/dois/10.48550/arxiv.2609.16071"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "044fc5666e176697e64930e84620ff412e57669ab7504d992a9310d8efaf01a3"
datacite_json_sha256: "37579e56e6fa907ae604d15697cf217c0ee6a79754872baa3abcb0353eec569e"
folded_digest_sha256: "164d13f1097ce5d51a6e382e32ed1fa3b272e76499c8a00ee17c5113c5e94061"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-19
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-folded-arxiv-digest
tags: [paper, external-literature, folded-arxiv-digest, metadata-only]
---

# Schema-Adaptive Action-Conditioned JEPA for Cross-Machine CNC Transfer under Partial Sensor Overlap

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Cross-machine deployment of industrial world models requires transfer across changes in dynamics, sensing interfaces, sampling regimes, and control units. We study a schema-adaptive action-conditioned Joint-Embedding Predictive Architecture (SAAC-JEPA) for CNC dynamics, where the source machine has 17 canonical sensor channels and the target shares only 10. Evaluation uses group-disjoint source splits, source-only normalization, held-out self-supervised validation, unit audits, and a sealed target test after model locking. Across five seeds, JEPA pretraining gives no clean-source forecasting gain: scratch and pretrained-body models obtain \(\mathrm{RMSE}=0.811\pm0.022\) and \(0.813\pm0.022\). A source-only search over 20 candidates selects a schema-consistent action-conditioned JEPA after seven-seed stability checks. On the confirmatory target pass, the locked model reaches zero-shot \(\mathrm{RMSE}=0.546\), \(R^2=0.012\), and \(\mathrm{NLL}=0.52\), outperforming persistence but not RevIN-equipped PatchTST and iTransformer baselines (\(0.503\) and \(0.498\)). A pre-declared paired ablation shows that RevIN in the same architecture improves RMSE to \(0.495\pm0.004\) over three seeds, but degrades target calibration (\(\mathrm{NLL}=20.6\)) on stationary context windows. A pre-lock adaptation sweep further reduces RMSE to \(0.520\) with limited target support. These results show that source-domain forecasting accuracy alone is insufficient to assess industrial predictive representations, and that cross-machine adaptation under partial sensor overlap is a distinct evaluation axis.

## Folded-digest context

This identity was nominated by the user-provided folded Sep 14–18 all-topics digest on: 2026-09-16. The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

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

- Versioned abstract: https://arxiv.org/abs/2609.16071v1
- Versioned PDF: https://arxiv.org/pdf/2609.16071v1
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.16071
- Published: `2026-09-13`; latest revision: `2026-09-13`
- Retrieved arXiv HTML SHA-256: `044fc5666e176697e64930e84620ff412e57669ab7504d992a9310d8efaf01a3`
- Retrieved DataCite JSON SHA-256: `37579e56e6fa907ae604d15697cf217c0ee6a79754872baa3abcb0353eec569e`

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
