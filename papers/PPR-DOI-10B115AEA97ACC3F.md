---
type: paper
provenance: external-literature
paper_id: PPR-DOI-10B115AEA97ACC3F
title: "EvoHarnessBench: Can Your Agents Keep Pace with an Evolving Harness?"
authors: ["Zixuan Ke", "Vaidehi Patil", "Haizhou Shi", "Yang Li", "Ye Liu", "Sarath Shekkizhar", "Anurag Koul", "Jiayu Wang", "Xuan Phi Nguyen", "Semih Yavuz", "Mohit Bansal", "Shafiq Joty"]
year: 2026
doi: "10.48550/arxiv.2609.04280"
doi_type: arxiv-repository-doi
arxiv: "2609.04280v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.04280"
latest_url: "https://arxiv.org/abs/2609.04280"
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.MA", "cs.CL"]
primary_category: "cs.MA"
digest_dates: ["2026-09-14"]
source_paths: ["https://arxiv.org/abs/2609.04280v2", "https://arxiv.org/pdf/2609.04280v2", "https://api.datacite.org/dois/10.48550/arxiv.2609.04280"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "ff286b4cd666a330d9b3c1cb50b7d931e7d09e12c71171a69d405fd4758105fd"
datacite_json_sha256: "4bd10b7cfb98ac33b4e728433fefcaa75dc96980475b87dc29c2ce666176bff0"
folded_digest_sha256: "164d13f1097ce5d51a6e382e32ed1fa3b272e76499c8a00ee17c5113c5e94061"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-19
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-folded-arxiv-digest
tags: [paper, external-literature, folded-arxiv-digest, metadata-only]
---

# EvoHarnessBench: Can Your Agents Keep Pace with an Evolving Harness?

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Modern LLM-based agents operate through a harness of tools, reusable skills, and specialist agents that shapes what they observe and what they can do. In practice, this harness continually evolves as new capabilities are added. We introduce EVOHARNESSBENCH, a benchmark for evaluating agents under controlled harness evolution across three axes (tools, skills, and agents). Unlike existing continual-learning benchmarks for agents, which typically place non-stationarity (i.e., what changes over time) in the task stream while keeping the harness fixed, EVOHARNESSBENCH places non-stationarity in the externally supplied harness itself. It contains 17 multi-stage harness streams constructed deterministically from verifier-based benchmarks, comprising 802 tasks, 520 tools, 42 skills, and 62 agents. We evaluate two complementary settings corresponding to the central challenges of harness evolution: deployment evaluation, which isolates retention of previously accessible competence as the harness expands, and self-evolving adaptation evaluation, which tests whether accumulated experience remains useful as new capabilities are introduced. Our results reveal three persistent gaps. First, harness expansion alone can degrade performance on previously solved tasks, producing harness-induced forgetting. Second, gains from self-evolving adaptation remain inconsistent across stages of harness evolution, capability axes, and environments. Third, retention and adaptation can pull in different directions: preserving earlier competence does not necessarily improve adaptation to newly introduced capabilities, and vice versa. These results establish harness evolution as a distinct challenge for building agents that can keep pace with an evolving harness while preserving previously effective behavior.

## Folded-digest context

This identity was nominated by the user-provided folded Sep 14–18 all-topics digest on: 2026-09-14. The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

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

- Versioned abstract: https://arxiv.org/abs/2609.04280v2
- Versioned PDF: https://arxiv.org/pdf/2609.04280v2
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.04280
- Published: `2026-09-03`; latest revision: `2026-09-10`
- Retrieved arXiv HTML SHA-256: `ff286b4cd666a330d9b3c1cb50b7d931e7d09e12c71171a69d405fd4758105fd`
- Retrieved DataCite JSON SHA-256: `4bd10b7cfb98ac33b4e728433fefcaa75dc96980475b87dc29c2ce666176bff0`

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
