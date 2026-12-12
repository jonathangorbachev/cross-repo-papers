---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F42DCAA3D9FB0F03
title: "ANCHOR: A Physically Grounded Closed-Loop Framework for Robust Home-Service Mobile Manipulation"
authors: ["Jinhao Jiang", "Shengyu Fang", "Sibo Zuo", "Yujie Tang", "Yirui Li"]
year: 2026
doi: "10.48550/arxiv.2604.25323"
doi_type: arxiv-repository-doi
arxiv: "2604.25323v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2604.25323"
latest_url: "https://arxiv.org/abs/2604.25323"
identity_status: verified-arxiv+datacite-doi
publication_status: withdrawn-preprint
eligibility_status: excluded-withdrawn-current-version
withdrawal_notice: "The authors have identified several errors and inconsistencies in the current manuscript that require further investigation and substantial revision. Therefore, we have decided to withdraw this version"
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_dates: ["2026-09-18"]
source_paths: ["https://arxiv.org/abs/2604.25323v2", "https://arxiv.org/pdf/2604.25323v2", "https://api.datacite.org/dois/10.48550/arxiv.2604.25323"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "4bf3b4cd7d247af29e0c3cd1dcbf6ce2bf3c30f7b8e3a9610a8a947b502ac031"
datacite_json_sha256: "63431857f6dcfe810dfca8021b728751a50942a61381fb3a473e5d0a7bb8e779"
folded_digest_sha256: "164d13f1097ce5d51a6e382e32ed1fa3b272e76499c8a00ee17c5113c5e94061"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-19
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-folded-arxiv-digest
tags: [paper, external-literature, folded-arxiv-digest, metadata-only, withdrawn]
---

# ANCHOR: A Physically Grounded Closed-Loop Framework for Robust Home-Service Mobile Manipulation

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

> **WITHDRAWN:** The authors have identified several errors and inconsistencies in the current manuscript that require further investigation and substantial revision. Therefore, we have decided to withdraw this version

The abstract below is retained only as superseded record metadata. This paper is excluded from claim support while the current arXiv record remains withdrawn.

## Contribution

### Superseded abstract retained in current arXiv metadata

> Recent advances in open-vocabulary mobile manipulation have brought robots into real domestic environments. In such settings, reliable long-horizon execution under open-set object references and frequent disturbances becomes essential. However, many failures persist. These are not caused by semantic misunderstanding but by inconsistencies between symbolic plans and the evolving physical world, manifested as three recurring limitations: (i) existing systems often rely on pre-scanned semantic maps that become inconsistent after scene changes and disturbances; (ii) they select navigation endpoints without considering downstream manipulation feasibility, causing the "arrived but inoperable" problem; and (iii) they handle anomalies through undifferentiated global replanning, which often fails to contain local errors. To address this execution inconsistency, we present ANCHOR, a physically grounded closed-loop framework that aligns symbolic reasoning with verifiable physical state during execution. ANCHOR integrates three mechanisms: (i) physically anchored task planning, which binds symbolic predicates to observable geometric anchors and re-validates them after each action; (ii) operability-aware base alignment, which ensures that navigation endpoints satisfy kinematic reachability and local collision feasibility; and (iii) minimum-responsible-layer hierarchical recovery, which localizes failures across perception, base-arm coordination, and execution layers to prevent cascading retries. Across 60 real-robot trials in previously unseen environments, ANCHOR improves task success from 53.3% to 71.7% and achieves a 71.4% recovery rate under perturbations, demonstrating that explicit physical grounding and structured failure containment are critical for robust mobile manipulation. Our project page is available at https://anchor9178.github.io/ANCHOR/ .

## Folded-digest context

This identity was nominated by the user-provided folded Sep 14–18 all-topics digest on: 2026-09-18. The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

## System and setting

Not independently extracted beyond the author-reported abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative claims remain ineligible for load-bearing synthesis until checked against immutable full text. The withdrawn record is excluded from claim support.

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

- Versioned abstract: https://arxiv.org/abs/2604.25323v2
- Versioned PDF: https://arxiv.org/pdf/2604.25323v2
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2604.25323
- Published: `2026-04-28`; latest revision: `2026-09-17`
- Retrieved arXiv HTML SHA-256: `4bf3b4cd7d247af29e0c3cd1dcbf6ce2bf3c30f7b8e3a9610a8a947b502ac031`
- Retrieved DataCite JSON SHA-256: `63431857f6dcfe810dfca8021b728751a50942a61381fb3a473e5d0a7bb8e779`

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
