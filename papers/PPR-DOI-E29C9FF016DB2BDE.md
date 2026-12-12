---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E29C9FF016DB2BDE
title: "ISOMORPH: A Supply Chain Digital Twin for Simulation, Dataset Generation, and Forecasting Benchmarks"
authors: ["Zhizhen Zhang", "Hyemin Gu", "Benjamin J. Zhang", "Daniel Elenius", "Michael Tyrrell", "Theo J. Bourdais", "Houman Owhadi", "Markos A. Katsoulakis", "Tuhin Sahai"]
year: 2026
doi: "10.48550/arxiv.2605.12768"
doi_type: arxiv-repository-doi
arxiv: "2605.12768v3"
arxiv_version: v3
prior_arxiv_versions: ["2605.12768v1", "2605.12768v2"]
url: "https://doi.org/10.48550/arxiv.2605.12768"
latest_url: "https://arxiv.org/abs/2605.12768"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["stat.ML", "cs.LG"]
primary_category: "stat.ML"
digest_dates: ["2026-09-21"]
digest_status: "lane-audit: false positive / peripheral"
digest_lane: "pseudospectra / non-normality lane audit"
source_paths: ["https://export.arxiv.org/api/query?id_list=2605.12768", "https://arxiv.org/abs/2605.12768", "https://arxiv.org/pdf/2605.12768", "https://api.datacite.org/dois/10.48550/arxiv.2605.12768"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "e325d40f331bfb84c546d2888a4a5a94861fcc80f957e528fc07371d01e95e5f"
arxiv_export_xml_sha256: "ee893313626735601cfaeb0ef60797acb3d5d46288cb0eab752186b3d17782c5"
datacite_json_sha256: "50032817dda5448cdab32c41d60b007fdf518cc80452a746c6b0515053fcdf49"
digest_artifact_sha256: "a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# ISOMORPH: A Supply Chain Digital Twin for Simulation, Dataset Generation, and Forecasting Benchmarks

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Open time-series forecasting (TSF) benchmarks cover retail, energy, weather, and traffic, but supply-chain logistics remains underserved. We introduce ISOMORPH, the first public digital twin of a multi-echelon logistics network with interpretable, user-configurable parameters and modular topology, demand, and control rules. The simulator advances a directed routing graph in discrete time: demand is served from inventory or recorded as backlog and triggers replenishment throughout the network. The state tracks inventory, outstanding orders, in-transit shipments, and a smoothed demand estimate, yielding Markovian dynamics on a tractable state space. The released data reproduces the bullwhip effect at empirically consistent magnitudes, while three conservation laws provide verification tools for simulator extensions. We release datasets at two catalogue scales ($C=50$ and $C=200$), with a 33-rollout scenario library at $C=50$. These datasets exhibit dynamics largely absent from fixed TSF benchmarks, including variance amplification, cascading bottlenecks, regime shifts, and cross-channel coupling through shared macro shocks. Zero-shot evaluation of three foundation models (Chronos, Moirai, TimesFM) against three in-domain-trained baselines (ARIMA, ETS, PatchTST) spans four targets: demand, backlog, fill rate, and edge utilization. Comparison with ETTh1, Electricity, and Weather shows that ISOMORPH introduces forecasting regimes that differ from standard real-world TSF benchmarks, positioning it as a complementary, regenerable logistics-domain benchmark. The same pairing produces forecast confidence bands across scenario configurations, providing forward UQ from parameter uncertainty and demonstrating foundation models as fast surrogates for digital-twin-based UQ. Code (MIT): https://github.com/tuhinsahai/ISOMORPH. Interactive demo: https://huggingface.co/spaces/HyeminGu/ISOMORPH-demo.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-21 (digest artifact SHA-256 `a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613`). The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

### Digest classification

- Lane-audit status: **false positive / peripheral**
- Lane-audit matched term(s): `amplification`
- Digest section: pseudospectra / non-normality lane audit

The Sep 21 digest's new pseudospectra / non-normality lane audit screened this record as **false positive / peripheral** (matched term: amplification). It is retained here for identity completeness only and is not pseudospectra-lane evidence.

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

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2605.12768
- Latest versioned abstract: https://arxiv.org/abs/2605.12768v3
- Latest versioned PDF: https://arxiv.org/pdf/2605.12768v3
- Official export API record: https://export.arxiv.org/api/query?id_list=2605.12768
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.12768
- Published: `2026-05-12`; latest revision (v3): `2026-09-18`
- Version history: v1 (2026-05-12); v2 (2026-05-30); v3 (2026-09-18)
- Retrieved arXiv HTML SHA-256: `e325d40f331bfb84c546d2888a4a5a94861fcc80f957e528fc07371d01e95e5f`
- Retrieved export API XML SHA-256: `ee893313626735601cfaeb0ef60797acb3d5d46288cb0eab752186b3d17782c5`
- Retrieved DataCite JSON SHA-256: `50032817dda5448cdab32c41d60b007fdf518cc80452a746c6b0515053fcdf49`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921|All-Topics arXiv Digest for 9D Lanes, 2026-09-21]]
- [[SYN-PSEUDOSPECTRA-NONNORMAL-HIDDEN-AMPLIFICATION-20260920|Pseudospectra, Non-Normality, and Hidden Amplification]]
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
