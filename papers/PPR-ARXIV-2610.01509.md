---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2610.01509
title: "Sharpening Tax in Post-Training"
authors: ["Changdae Oh", "Qi Zeng", "Qi Qi", "Andrey Zhmoginov", "Deren Lei", "Yun He", "Hoang Phan", "Hangoo Kang", "Azalia Mirhoseini", "Sharon Li"]
year: 2026
doi: null
arxiv: "2610.01509v1"
url: "https://arxiv.org/abs/2610.01509v1"
latest_url: "https://arxiv.org/abs/2610.01509"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
source_paths: ["https://export.arxiv.org/api/query?id_list=2610.01509", "https://arxiv.org/abs/2610.01509v1", "https://arxiv.org/pdf/2610.01509v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
nominated_by: user
nominated_on: 2026-10-03
local_candidate_registry: absent
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
tags: [paper, external-literature, user-nominated, post-training, test-time-scaling]
---

# Sharpening Tax in Post-Training

> **Verification boundary:** arXiv identity, version, authors, categories and abstract were checked through the official API on 2026-10-03. The full paper, tables, figures, methods and reported results have not been independently extracted. No atomic claim note has been created.

## Contribution

### Author-reported abstract

> An emerging hypothesis about reinforcement learning (RL) post-training of large language models (LLMs) is that it merely sharpens existing behaviors of a base model, improving single-shot accuracy at the cost of solution coverage. Although this trade-off has been observed in math and coding tasks, it need not extend to agentic tasks, where multi-turn tool use and interaction may require capabilities newly acquired during post-training. Our surprising finding is that pre-trained LLMs, equipped with a light inference harness, can serve as capable agents. Despite far lower accuracy (pass@1), they often surpass their post-trained counterparts in solution coverage (pass@K) given a sufficient test-time budget. We further analyze the underlying mechanism and show that post-training pushes tasks toward two extremes, always solved or never solved, and thereby improves sampling efficiency and consistency at the cost of solution coverage. To measure this cost, we propose Sharpening Tax, a diagnostic metric that quantifies the loss in test-time scalability after post-training. Across 14 base/post-trained model pairs from four families and three agentic benchmarks (42 cases in total), the tax is prevalent in most settings, can be estimated from a few rollouts, and correlates well with other metrics. Finally, we present posterior-tempered group sampling (PTGS), a simple plug-and-play Bayesian sampler that adapts the sampling temperature per prompt to its estimated difficulty. Applied during RL training in two agentic environments, PTGS pays a smaller tax than the fixed-temperature baseline, solving more tasks under repeated sampling while also improving single-shot accuracy.

## System and setting

Not independently extracted beyond the arXiv abstract. From the abstract alone: 14 base/post-trained model pairs across four model families, three agentic benchmarks, 42 cases; a diagnostic metric (Sharpening Tax); and a training-time sampler (posterior-tempered group sampling, PTGS) evaluated in two agentic environments.

## Empirical findings

No atomic external claim note has been created. Every quantitative and causal statement in the abstract — the pass@1 versus pass@K reversal, the "two extremes" mechanism, the prevalence of the tax over 42 cases, and the PTGS improvement — remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction. Relevant control questions for a later audit: which base/post-trained pairings are matched (checkpoint lineage, tokenizer, harness), whether pass@K comparisons are budget-matched, and whether the PTGS comparison isolates the sampler from any other training change.

## Boundary conditions

The claims concern LLM post-training and test-time sampling over agentic benchmarks. They do not establish anything about robot policy post-training, closed-loop manipulation success, or demonstration-level data valuation; any cross-domain use must first establish comparability of intervention, comparator and metric.

## Limitations

This record verifies identity and preserves the author abstract; it does not verify effect sizes, comparators, uncertainty, rollout budgets, or model/dataset lineage. The agentic benchmarks and model pairs are named only as counts in the abstract, so the eligible study set is not yet enumerated.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2610.01509v1
- Versioned PDF: https://arxiv.org/pdf/2610.01509v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2610.01509
- Published: `2026-10-01T11:46:00Z`; updated: `2026-10-01T11:46:00Z`; version `v1` only at verification time

## Related work

- Vault lanes: [[Literature Map]] — training-response learnability and post-training effects; the C2C and data-attribution lanes are topically adjacent but use different endpoints.

## Extraction audit

- [x] Metadata verified against the arXiv source
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
