---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4E3AD0F3A40FD428
title: "The Role of Fine-grained Harm Signals in LLM Safety"
authors: ["Soyeon Park", "Seogyeong Jeong", "Sunwoo Kim", "Alice Oh"]
year: 2026
doi: "10.48550/arxiv.2609.19366"
doi_type: arxiv-repository-doi
arxiv: "2609.19366v2"
arxiv_version: v2
prior_arxiv_versions: ["2609.19366v1"]
url: "https://doi.org/10.48550/arxiv.2609.19366"
latest_url: "https://arxiv.org/abs/2609.19366"
identity_status: verified-arxiv+datacite-doi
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
digest_dates: ["2026-09-21"]
digest_status: "amplification-adjacent watch"
digest_lane: "LLM harmfulness representation amplification"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.19366", "https://arxiv.org/abs/2609.19366", "https://arxiv.org/pdf/2609.19366", "https://api.datacite.org/dois/10.48550/arxiv.2609.19366"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "09ca609bd0e077ecf3a5b5577460fbf5f8280a16a0ffb62b72f95a7383089195"
arxiv_export_xml_sha256: "afad0b5576ae4c0b6b08a6049cc5c7dcd41260ddee1791c1fc8e3f1e0fbaed42"
datacite_json_sha256: "b3143becdc3692108208a85c4fd57777d387e528e6ec1bbed052ab729b0f1b21"
digest_artifact_sha256: "a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# The Role of Fine-grained Harm Signals in LLM Safety

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Prior work has shown that internal harmfulness representations in large language models vary across risk categories, while sharing a common general harm representation component. This raises a question about the role of the category-specific component beyond general harm representation in LLM safety. To answer this question, we isolate the category-specific component by removing shared general harmfulness representation from each categorical harmfulness representation, yielding a category residual that is orthogonal to general harmfulness at every layer. Using activation steering with category residuals across 11 risk categories in 3 instruction-tuned LLMs, we find that whether category residuals encode harmfulness varies across categories, and that this category-wise pattern is similar across models. Whether category residuals induce refusal also varies across categories, but this category-wise pattern is more model-dependent. We also find that category residuals increase LLMs' downstream internal alignment with shared general harmfulness representation. Together, these findings demonstrate that more fine-grained category residuals should also be considered beyond shared general harmfulness representation to fully understand LLM safety. More broadly, our findings show that even a direction orthogonal to a concept at one layer can contribute to the concept's downstream amplification.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-21 (digest artifact SHA-256 `a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613`). The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

### Digest classification

- Digest verdict: **amplification-adjacent watch**
- Lane: **LLM harmfulness representation amplification**
- Digest section: promote/watch list
- Lane-audit matched term(s): `amplification`; lane-audit status: **adjacent**

### Digest-provided relevance

The following interpretation came from the user-supplied Sep 21 digest; it is not a verified quotation or full-text finding.

**What it adds:** Tests whether category-specific harmfulness residual directions, orthogonal to general harmfulness at one layer, can induce downstream amplification.

**9D read:** Adjacent to hidden amplification in representation space; useful for mech interp but not resolvent/pseudospectral analysis.

**Caveat:** Activation steering/amplification, not operator pseudospectra.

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

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.19366
- Latest versioned abstract: https://arxiv.org/abs/2609.19366v2
- Latest versioned PDF: https://arxiv.org/pdf/2609.19366v2
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.19366
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.19366
- Published: `2026-09-16`; latest revision (v2): `2026-09-18`
- Version history: v1 (2026-09-16); v2 (2026-09-18)
- arXiv comment field: 9 pages, 6 figures
- Retrieved arXiv HTML SHA-256: `09ca609bd0e077ecf3a5b5577460fbf5f8280a16a0ffb62b72f95a7383089195`
- Retrieved export API XML SHA-256: `afad0b5576ae4c0b6b08a6049cc5c7dcd41260ddee1791c1fc8e3f1e0fbaed42`
- Retrieved DataCite JSON SHA-256: `b3143becdc3692108208a85c4fd57777d387e528e6ec1bbed052ab729b0f1b21`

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
