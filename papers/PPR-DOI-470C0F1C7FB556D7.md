---
type: paper
provenance: external-literature
paper_id: PPR-DOI-470C0F1C7FB556D7
title: "Information Geometric Self-Organization at the Edge of Stability in High-Capacity Kernel Associative Memories"
authors: ["Akira Tamamori"]
year: 2026
doi: "10.48550/arxiv.2609.16827"
doi_type: arxiv-repository-doi
arxiv: "2609.16827v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.16827"
latest_url: "https://arxiv.org/abs/2609.16827"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.NE"]
primary_category: "cs.LG"
digest_dates: ["2026-09-16", "2026-09-24"]
source_paths: ["https://arxiv.org/abs/2609.16827v2", "https://arxiv.org/pdf/2609.16827v2", "https://api.datacite.org/dois/10.48550/arxiv.2609.16827"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "6b0643a7a8b1559128d722025aab334b8891c8ed0071d00ce083fc8ed67b9edd"
datacite_json_sha256: "47a497aedcc89bea2b60e9c291180bef5438e57d63b7c778f37c3b8e27575086"
folded_digest_sha256: "164d13f1097ce5d51a6e382e32ed1fa3b272e76499c8a00ee17c5113c5e94061"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-19
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-folded-arxiv-digest
tags: [paper, external-literature, folded-arxiv-digest, metadata-only]
---

# Information Geometric Self-Organization at the Edge of Stability in High-Capacity Kernel Associative Memories

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> High-capacity associative memories based on Kernel Logistic Regression (KLR) exhibit exceptional storage capabilities and robustness. Previous empirical studies identified a hyperparameter regime, the "Ridge of Optimization," where attractor stability is maximized. However, the geometric nature of this regime and the optimization dynamics required to reach it have remained unclear. In this paper, we investigate the static geometry of the parameter space and the learning trajectory of Gradient Descent (GD) in KLR-trained Hopfield networks. Using the eigenvalue spectrum of the Hessian, we reveal that the Ridge corresponds to a phase boundary located adjacent to a rank-1 spectral collapse, acting as a geometric singularity where the principal curvature is massively amplified. Furthermore, we demonstrate that the learning dynamics exhibit a transient self-stabilizing behavior driven by the Edge of Stability (EoS) phenomenon. Rather than seeking flat regions, the network parameters are driven toward a state where the local curvature dynamically equilibrates near the stability limit dictated by the learning rate, allowing the optimization to survive the initial instability. We provide analytical derivations for both the rank-1 asymptotic collapse and the dynamic feedback loop governing this equilibration. These findings suggest that optimal, high-capacity memory representations are not formed in flat minima, but are dynamically sculpted at the highly curved boundaries of geometric singularities.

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

- Versioned abstract: https://arxiv.org/abs/2609.16827v2
- Versioned PDF: https://arxiv.org/pdf/2609.16827v2
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.16827
- Published: `2026-09-15`; latest revision: `2026-09-16`
- Retrieved arXiv HTML SHA-256: `6b0643a7a8b1559128d722025aab334b8891c8ed0071d00ce083fc8ed67b9edd`
- Retrieved DataCite JSON SHA-256: `47a497aedcc89bea2b60e9c291180bef5438e57d63b7c778f37c3b8e27575086`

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

## Digest context — 2026-09-24 re-nomination (appended)

Re-nominated by the All-Topics arXiv Digest for 2026-09-24 (artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`) as a **replacement** listing under "Energy-based models, statistical mechanics, stochastic dynamics, and spectral learning", priority **Revisit; previously covered**. Live arXiv page re-checked 2026-09-24: still v2, no withdrawal. Digest-supplied finding (user triage, not author claim): KLR-trained associative-memory analysis relates high-capacity regimes to Hessian rank-one collapse and edge-of-stability dynamics. Digest use/limitation: Mechanistically relevant to energy memory, but symmetric Hessian curvature is not a non-normal pseudospectral mechanism; this is a replacement, not a new first posting. Index: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]].
