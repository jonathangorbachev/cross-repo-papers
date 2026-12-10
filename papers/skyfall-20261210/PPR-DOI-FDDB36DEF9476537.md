---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FDDB36DEF9476537
title: "Robust agents learn causal world models"
authors: ["Jonathan Richens", "Tom Everitt"]
year: 2024
doi: "10.48550/arxiv.2402.10877"
doi_type: arxiv-repository-doi
arxiv: "2402.10877v7"
arxiv_version: v7
url: "https://doi.org/10.48550/arxiv.2402.10877"
latest_url: "https://arxiv.org/abs/2402.10877"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-first-party-sweep-extraction
scientific_claim_eligibility: not-assessed
publication_status: arxiv-preprint
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
arxiv_comment: "ICLR 2024 (oral). Updated agents section, new corollary"
openreview_id: "pOoKI3ouv1"
sweep_id: skyfall-20261210
sweep_group: "Cited on Skyfall Blog (Theoretical Foundation)"
sweep_topic: "Model dynamics and physics / AI safety and alignment"
skyfall_blog_source: "https://skyfall.ai/blog/building-the-foundations-of-an-ai-ceo"
review_depth: full-text-extracted-in-memory-by-first-party-sweep
arxiv_api_bytes_sha256: "d3a914de64d4951e0c5e42cae760b2b2c5fb5d60b0c774193dc9164f4f8d21d6"
datacite_json_sha256: "66ed092b7a7c1a8053dbe0933640958234085865982a715de7d3fc20203cf743"
arxiv_abs_html_sha256: "8e22f2297659a8df7d6a289fe4cf203f95cf9b36d8d838d350eb8a933dc00814"
extracted_full_text_sha256: "afd043d408409732afd028e6ad52a26f597fa620a53b211a638a60883b48efe4"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: skyfall-blog-sweep-20261210
sweep_synthesis: "[[syntheses/skyfall-20261210/SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210|Skyfall AI blog & world-model sweep synthesis (2026-12-10)]]"
tags: [paper, external-literature, skyfall-20261210, full-text-extracted]
---

# Robust agents learn causal world models

> **Verification boundary:** identity, ordered listed authors, year, current version, and landing page were
> re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page
> (exact title, ordered authors, DOI, and landing URL match). Key findings below were extracted by a first-party
> in-memory `pdftotext` read of the current arXiv version (no PDF stored on disk). No experiments or proofs were
> independently reproduced, and repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2402.10877v7` (published 2024-02-16, updated 2024-07-19; live abs label `v7`; primary category `cs.AI`).
- **Canonical DOI:** `10.48550/arxiv.2402.10877` (verified against DataCite JSON and arXiv API).
- **arXiv comment:** ICLR 2024 (oral). Updated agents section, new corollary
- **OpenReview cross-link (cited on Skyfall blog):** `https://openreview.net/forum?id=pOoKI3ouv1`
- **Skyfall blog context:** `https://skyfall.ai/blog/building-the-foundations-of-an-ai-ceo`
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

It has long been hypothesised that causal reasoning plays a fundamental role in robust and general intelligence. However, it is not known if agents must learn causal models in order to generalise to new domains, or if other inductive biases are sufficient. We answer this question, showing that any agent capable of satisfying a regret bound under a large set of distributional shifts must have learned an approximate causal model of the data generating process, which converges to the true causal model for optimal agents. We discuss the implications of this result for several research areas including transfer learning and causal inference.

## Key findings (first-party full-text extraction; NOT reproduced)

- Proves the converse (necessity) to causal sufficiency for robust adaptation in Causal Influence Diagrams (CIDs) `M = (G, P)` (published at ICLR 2024; linked on Skyfall's blog via OpenReview `pOoKI3ouv1`).
- **Theorem 1 (Optimal-policy L2-completeness):** For almost all CIDs satisfying Assumptions 1 and 2 (up to a Lebesgue measure-zero set of fine-tuned parameters), the full DAG `G` and joint distribution `P` over all ancestors of utility `Anc_U` can be reconstructed from an oracle of optimal policies `{π*_σ(d | pa_D)}_{σ ∈ Σ}` across mixtures of local interventions `Σ`; thus optimal policies under domain shifts are **L2-complete** (`Π*_C = L2` in Pearl's causal hierarchy), which also implies `Π*_U ⊆ Π*_C` (domain-shift robustness suffices for task-shift optimality).
- **Theorems 2 & 3 (Relaxed optimality & equivalence):** Extends identifiability to regret-bounded (suboptimal) policies, yielding an approximate causal model whose fidelity scales with the regret bound, establishing a formal equivalence between generalizing under domain shifts and learning a causal model of the data-generating process.
- Connects directly to mechanistic interpretability and world-model debates (e.g., Othello-GPT linear board representations), providing theoretical justification for causal representation learning and safety-critical world-model elicitation.

## Boundaries and limitations (explicit)

- Authors explicitly note three formal limitations: (1) Theorems 1–2 require robustness across local interventions on a causally sufficient set of all environment variables; (2) loosening regret bounds leaves some causal relations unidentifiable; and (3) proofs are restricted to unmediated single-step decision tasks (Assumption 1), with extension to active sequential tasks conjectured.
- The theorem is an existential/identifiability necessity result for arbitrary policies under rich shift sets, not a finite-sample algorithm showing how neural networks actually learn causal graphs under SGD.
- First-party full-text extraction performed in memory from arXiv v7 (`118,684` extracted characters); proofs were read for theorem statements/assumptions, not independently re-proved line by line.

## Relevance to vault scope

- **Topic lane:** Model dynamics and physics / AI safety and alignment
- Foundational theoretical bridge across AI safety, mechanistic interpretability, and model dynamics: proves why strong OOD robustness implies internal causal world models (and motivates Skyfall's entire thesis that robust enterprise agents cannot rely on surface-statistics LLMs alone).
- **Collection index:** [[papers/skyfall-20261210/README|Skyfall AI blog & nominated papers collection (2026-12-10)]]
- **Sweep synthesis:** [[syntheses/skyfall-20261210/SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210|Skyfall AI blog & world-model sweep synthesis (2026-12-10)]]
