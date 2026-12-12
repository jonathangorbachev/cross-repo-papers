---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.30122
title: "Aligning Multi-Trajectory Supervision with Policy Optimization for VLA Driving"
authors: ["Tian Zhang", "Zhuo Huang", "Hongrui Ye", "Yu Wu", "Zengmao Wang", "Kaixuan Zhou"]
year: 2026
doi: null
arxiv: "2608.30122v1"
url: "https://arxiv.org/abs/2608.30122v1"
latest_url: "https://arxiv.org/abs/2608.30122"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CV", "cs.AI", "cs.LG"]
primary_category: "cs.CV"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.30122", "https://arxiv.org/abs/2608.30122v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_lane: "trajectory supervision / VLA driving"
local_candidate_registry: absent
metadata_verified_on: 2026-09-01
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
tags: [paper, external-literature, arxiv-digest]
---

# Aligning Multi-Trajectory Supervision with Policy Optimization for VLA Driving

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Vision-language-action (VLA) driving methods increasingly combine multi-trajectory imitation learning with group-relative policy optimization (GRPO), making trajectory selection critical to final performance. However, some high-scoring trajectories that improve imitation can degrade subsequent GRPO by inducing advantage estimates misaligned with the current policy's feasible behavior distribution, driving updates away from safe and compliant behaviors. To address this, we propose a novel framework that aligns multi-trajectory supervision with policy optimization. To address the policy gradient bias induced by infeasible noisy trajectories outside the feasible region, augmented trajectories are constrained to a neighboring manifold of the ground-truth feasible region, and a Pareto-optimality criterion is adopted in place of the conventional aggregate score, retaining only non-dominated candidates and thereby filtering out conflicting samples at the source. To ensure that expanded trajectory supervision is effectively absorbed during policy optimization, we introduce two complementary mechanisms: feasibility-first advantage assignment and dynamic distillation. The former adapts Pareto credit to the feasibility composition of each rollout group and guides fully infeasible groups toward safe references. The latter updates teacher trajectories across refinement rounds to continually transfer useful supervision. Together, they progressively translate the benefits of expanded supervision into policy improvement. On NAVSIM v1 and v2, our method achieves 91.4 PDMS and 89.1 EPDMS, respectively, under single-trajectory inference, and recovers 440 of 658 initially failed scenes, 11.1\% higher than the original GRPO baseline.

## Digest classification

- Digest role: **promote**
- Lane: **trajectory supervision / VLA driving**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Filters multi-trajectory supervision using neighboring-manifold and Pareto criteria; the digest reports 91.4 PDMS, 89.1 EPDMS, and recovery of 440/658 failed scenes.

**9D read:** Reinforces optimizer/observable mismatch: a trajectory useful for imitation may be harmful for policy optimization.

**Caveat:** Driving rather than general robot-demonstration valuation; numbers require full-text checking.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Driving rather than general robot-demonstration valuation; numbers require full-text checking.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2608.30122v1
- PDF: https://arxiv.org/pdf/2608.30122v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.30122
- Published: `2026-08-31T01:17:18Z`; updated: `2026-08-31T01:17:18Z`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901|All-Topics arXiv Digest for 9D Lanes, 2026-09-01]]

## Extraction audit

- [x] Metadata verified against the arXiv source
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
