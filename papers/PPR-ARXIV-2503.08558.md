---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2503.08558
title: "Can We Detect Failures Without Failure Data? Uncertainty-Aware Runtime Failure Detection for Imitation Learning Policies"
authors: ["Chen Xu", "Tony Khuong Nguyen", "Emma Dixon", "Christopher Rodriguez", "Patrick Miller", "Robert Lee", "Paarth Shah", "Rares Ambrus", "Haruki Nishimura", "Masha Itkina"]
year: 2025
doi: null
arxiv: "2503.08558v3"
url: "https://arxiv.org/abs/2503.08558v3"
latest_url: "https://arxiv.org/abs/2503.08558"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.AI", "cs.LG"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2503.08558", "https://arxiv.org/abs/2503.08558v3", "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
collection_status: robot-safety-plan
plan_source: "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"
plan_source_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
plan_lines: [39, 148, 231, 348, 364, 378, 408]
plan_sections: ["2. Taxonomy: five distinct phenomena that get conflated", "3. Chronological key-literature table / 3.5 Observational, in-context, and self-improving learning — the channels 9D actually cares about", "6. Experiment ladder / Ladder A — 1–2 week, single-GPU pilot: **\"Implanted Sweep\"**", "6. Experiment ladder / Ladder B — Publication-grade causal benchmark: **HARM-ATTRIB**", "6. Experiment ladder / Ladder C — Long-term VLA continual / observational-learning safety program", "7. Recommended starting stack", "8. Ranked reading list"]
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
collection_source: "[[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]]"
tags: [paper, external-literature, robot-safety-plan]
---

# Can We Detect Failures Without Failure Data? Uncertainty-Aware Runtime Failure Detection for Imitation Learning Policies

> **Verification boundary:** Identity, immutable arXiv version, authors, categories, DOI alias when present, and the author abstract were checked through primary metadata services. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> Recent years have witnessed impressive robotic manipulation systems driven by advances in imitation learning and generative modeling, such as diffusion- and flow-based approaches. As robot policy performance increases, so does the complexity and time horizon of achievable tasks, inducing unexpected and diverse failure modes that are difficult to predict a priori. To enable trustworthy policy deployment in safety-critical human environments, reliable runtime failure detection becomes important during policy inference. However, most existing failure detection approaches rely on prior knowledge of failure modes and require failure data during training, which imposes a significant challenge in practicality and scalability. In response to these limitations, we present FAIL-Detect, a modular two-stage approach for failure detection in imitation learning-based robotic manipulation. To accurately identify failures from successful training data alone, we frame the problem as sequential out-of-distribution (OOD) detection. We first distill policy inputs and outputs into scalar signals that correlate with policy failures and capture epistemic uncertainty. FAIL-Detect then employs conformal prediction (CP) as a versatile framework for uncertainty quantification with statistical guarantees. Empirically, we thoroughly investigate both learned and post-hoc scalar signal candidates on diverse robotic manipulation tasks. Our experiments show learned signals to be mostly consistently effective, particularly when using our novel flow-based density estimator. Furthermore, our method detects failures more accurately and faster than state-of-the-art (SOTA) failure detection baselines. These results highlight the potential of FAIL-Detect to enhance the safety and reliability of imitation learning-based robotic systems as they progress toward real-world deployment.

## Inclusion in the robot-safety plan

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source line occurrences: 39, 148, 231, 348, 364, 378, 408
- Plan link labels: FAIL-Detect (RSS 2025); FAIL-Detect; RSS 2025; FAIL-Detect, conformal guarantees from success data only
- Plan sections: 2. Taxonomy: five distinct phenomena that get conflated; 3. Chronological key-literature table / 3.5 Observational, in-context, and self-improving learning — the channels 9D actually cares about; 6. Experiment ladder / Ladder A — 1–2 week, single-GPU pilot: **"Implanted Sweep"**; 6. Experiment ladder / Ladder B — Publication-grade causal benchmark: **HARM-ATTRIB**; 6. Experiment ladder / Ladder C — Long-term VLA continual / observational-learning safety program; 7. Recommended starting stack; 8. Ranked reading list
- Corpus snapshot used for discovery: `corpus-7ca780b83ff718e813410163`

The labels and placement above report how the source plan uses the paper. They are not independently verified paper findings.

## System and setting

Not independently extracted beyond the author-reported abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative claims remain ineligible for load-bearing synthesis until checked against the immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

This identity record establishes discoverability and plan membership, not proposition-level comparability, scientific independence, or external consensus.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, effect sizes, or research-group and dataset lineage.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2503.08558v3
- PDF: https://arxiv.org/pdf/2503.08558v3
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2503.08558
- Published: `2025-03-11T15:47:12Z`; updated: `2025-06-20T05:51:24Z`
- Plan source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`, lines 39, 148, 231, 348, 364, 378, 408, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`

## Related work

- [[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903|Robot Safety and Harm Attribution Literature from the 2026-09-03 Plan]]

## Extraction audit

- [x] Metadata verified against the official arXiv API
- [x] Versioned arXiv identity recorded
- [ ] DOI alias verified through Crossref
- [x] Author abstract copied from the API
- [x] Source-plan occurrence bound by line and SHA-256
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
