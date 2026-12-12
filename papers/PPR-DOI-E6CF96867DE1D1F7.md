---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E6CF96867DE1D1F7
title: "CAFE: Self-Improving Search Agents Need Co-Evolving Feedback"
authors: ["Boyang Liu", "Senjie Jin", "Peixin Wang", "Zhangyue Yin", "Yibo Wang", "Yuhao Zhou", "Zhihao Zhang", "Xinbing Liang", "Shizheng Zhu", "Yuhui Wang", "Jingqi Tong", "Dingwei Zhu", "Zhiheng Xi", "Jiazheng Zhang", "Clive Bai", "Clarenceai", "Blaze Chen", "Tao Gui", "Qi Zhang", "Xuanjing Huang"]
year: 2026
doi: "10.48550/arxiv.2608.24794"
doi_type: arxiv-repository-doi
arxiv: "2608.24794v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.24794"
latest_url: "https://arxiv.org/abs/2608.24794"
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
digest_dates: ["2026-09-16"]
source_paths: ["https://arxiv.org/abs/2608.24794v2", "https://arxiv.org/pdf/2608.24794v2", "https://api.datacite.org/dois/10.48550/arxiv.2608.24794"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "e6a6c2c0ab47305ceb02693339a8469d9091edb1ee87c830df45811e87201bd7"
datacite_json_sha256: "18b16c876ea5871118a915f9a8f19b15c9cbc82f04762da642b3b317b6eb1ea9"
folded_digest_sha256: "164d13f1097ce5d51a6e382e32ed1fa3b272e76499c8a00ee17c5113c5e94061"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-19
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-folded-arxiv-digest
tags: [paper, external-literature, folded-arxiv-digest, metadata-only]
---

# CAFE: Self-Improving Search Agents Need Co-Evolving Feedback

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Reliable search requires more than acquiring external evidence. An agent must also recognize and recover from errors as its trajectory unfolds. In-trajectory feedback provides a mechanism for such recovery by diagnosing where the search has drifted and redirecting subsequent reasoning steps. This is particularly important in long-horizon search, where an early directional error may receive no immediate corrective signal and can compound across later steps. Making such feedback learnable, however, creates a coupled problem: the agent must learn when to request and use feedback, while the critic must learn corrections from outcome-confounded rollouts as the agent's failure patterns evolve. We introduce CAFE (Coupled Agent--Feedback Evolution), a framework in which a shared-parameter model alternates between search-agent and critic roles. CAFE initializes feedback-conditioned recovery from trajectories built around the base agent's own failures, then couples online and offline optimization. During online RL, a comparative feedback estimate uses a prompt-level call--skip success gap to shape request returns, while feedback-aware advantage shaping reweights token advantages before and after feedback. Offline, rollout-derived preference optimization learns feedback from matched successful and unsuccessful trajectories. On seven agentic search benchmarks, CAFE outperforms the evaluated RL-based search agents on average, retains its gains across all six out-of-domain benchmarks, and reduces answer-level hallucinations. One-sided ablations show that improving only the agent or only the critic eventually plateaus, whereas alternating the two updates continues to improve performance. These findings suggest that a self-improving search agent needs feedback that co-evolves with the policy it guides.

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

- Versioned abstract: https://arxiv.org/abs/2608.24794v2
- Versioned PDF: https://arxiv.org/pdf/2608.24794v2
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.24794
- Published: `2026-08-25`; latest revision: `2026-09-15`
- Retrieved arXiv HTML SHA-256: `e6a6c2c0ab47305ceb02693339a8469d9091edb1ee87c830df45811e87201bd7`
- Retrieved DataCite JSON SHA-256: `18b16c876ea5871118a915f9a8f19b15c9cbc82f04762da642b3b317b6eb1ea9`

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
