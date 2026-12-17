---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E6E5AA2D2CF7AD7C
title: "AuraWorld: An Agent Harness for Self-Evolving Code to World"
authors: ["Yaqi Zhao", "Zeyue Tian", "Lin Wang", "Mingzhe Zheng", "Mengtian Li", "Weijia Chen", "Ziyu Wan", "Qifeng Chen", "Hongyu Liu"]
year: 2026
doi: "10.48550/arxiv.2612.26709"
doi_type: arxiv-repository-doi
arxiv: "2612.26709v1"
arxiv_id: "2612.26709"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26709"
latest_url: "https://arxiv.org/abs/2612.26709"
github_repo: "https://github.com/NoizAI/AuraWorld"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: arxiv-preprint
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
categories: ["cs.CV", "cs.AI"]
primary_category: "cs.CV"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C1"
digest_listing_type: "new"
digest_priority: P3
review_depth: targeted-full-text-in-memory
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, full-text-triage-in-memory]
---

# AuraWorld: An Agent Harness for Self-Evolving Code to World

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.26709v1`, published `2026-12-16T14:52:08Z`, updated `2026-12-16T14:52:08Z`).
- Primary category: `cs.CV` | Categories: `cs.CV, cs.AI`.
- Verified GitHub repository: [NoizAI/AuraWorld](https://github.com/NoizAI/AuraWorld).
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C1` | **Priority:** `P3` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** AuraWorld places the video renderer inside a coding-agent feedback loop to build self-evolving code-driven world models from a single reference image: Scene Builder, Planner, and Proxy Builder agents author a persistent Three.js executable world and validated proxies, a Reviewer and Proposer iteratively repair candidate MiniMax-H3 (Base Ref2VA) videos over up to three attempts, and verified proxy-video pairs train a dedicated rank 128 per-world LoRA adapter across two rounds (200 pairs per round) steered by failure targeting and harder tasks. Across 150 unseen test cases in three worlds (Sunlit Kitchen, Cloud Café, Open Plan Living Area), AuraWorld achieves the highest Overall Score across all three VLM evaluators (91.18 GPT-5.6 Sol, 92.35 GPT-6.1 Sol, 85.39 Claude Opus 5.5), surpassing the strongest code-driven baseline by 2.49 to 5.14 points overall and leading Control Fidelity by 3.99 to 6.77 points (93.20, 92.32, 86.71). On the 30-case camera subset including interactive video world models (HelixWorld, LingBot-World 2.0), AuraWorld maintains top Overall Scores (94.21, 95.35, 88.34) with 100.00 Revisit Consistency on GPT-5.6 Sol and GPT-6.1 Sol, while Sunlit Kitchen ablations lift Control Fidelity from 81.30 (Pretrained H3) to 92.28 (Round 1) and 95.95 (Round 2) and the full proxy harness achieves a 98.6% pass rate across 144 tasks at 0.702 USD per valid proxy.
- **Relevance & boundary:** AuraWorld demonstrates how pairing deterministic programmatic world state with recursive failure-targeted renderer adaptation mitigates visual drift, offering a harness pattern for visual environment synthesis. Its relevance for RL benchmarks and verifiers is constrained because evaluation covers only three synthetic rooms scored exclusively by VLM judges (GPT-5.6 Sol, GPT-6.1 Sol, Claude Opus 5.5) with no downstream policy rollouts or physical verification tasks. Moreover, fine-tuning LoRA adapters on the distilled MiniMax-H3 backbone degrades Visual Quality (dipping from 90.45 to 86.15 on Sunlit Kitchen, motivating stopping after two rounds), and per-world adaptation incurs nontrivial compute and token costs (about 56 GPU hours to generate 200 videos plus about 9 hours on four NVIDIA H800 GPUs per round, alongside GPT6-Astra xhigh, GPT-6.1 Sol, and GPT-Image-2 calls) without a unified multi-world renderer.

### Verbatim anchors (checked against extracted PDF text)

> "On the full test set, AuraWorld achieves the highest Overall Score across all three evaluators, surpassing the strongest baseline by 2.49 to 5.14 points, and leads Control Fidelity by 3.99 to 6.77 points while maintaining strong Appearance Fidelity and Revisit Consistency (Tab. 1)."

> "Successive updates steadily raise Control Fidelity from 81.30 to 95.95 alongside Overall Score."

## Author abstract (official arXiv API)

In code-driven world models, coding agents author a world as an executable program whose coarse proxy videos guide a video diffusion model toward realistic observations. As the creator of this world, the agent should be responsible for observing it, revising it, and making it increasingly realistic and faithful to its intended design. We introduce AuraWorld, an agent harness for self-evolving code world models in which agents leverage their coding and review capabilities to continually improve the video diffusion model that renders code-defined worlds. Specifically, placing the agent at the center of world creation, our harness optimizes a dedicated renderer for each world so that the renderer adapts to the agent's imagination. Starting from a single reference image, agents first build an executable world with validated task proxies, then train a lightweight world-specific adapter over iterative rounds. In each round, the current renderer generates proxy-video pairs, which agents review and repair to curate training data. By tackling increasingly challenging tasks guided by diagnosed weaknesses in each round, the renderer progressively realizes the world as the agent envisions it. Extensive evaluations show that AuraWorld consistently outperforms existing code-driven and interactive video world models in control fidelity, world consistency, and overall quality.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.26709
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.26709v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.26709
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
