---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CA9453EABAE2A9E8
title: "Safety Handshakes: Bidirectional Assurances for Hierarchical Embodied Systems"
authors: ["Milan Ganai", "Jadelynn Dao", "Finley R. Holt", "Anushka Verma", "John Irvin Alora", "Reza Bosagh Zadeh", "Clark Barrett", "Marco Pavone"]
year: 2026
doi: "10.48550/arxiv.2612.27056"
doi_type: arxiv-repository-doi
arxiv: "2612.27056v1"
arxiv_id: "2612.27056"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.27056"
latest_url: "https://arxiv.org/abs/2612.27056"
github_repo: null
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
categories: ["cs.RO", "cs.AI", "cs.CV"]
primary_category: "cs.RO"
digest_date: 2026-12-17
digest_track: "SafeRL"
digest_subcluster: "Shielding-SafetyFilters"
digest_listing_type: "cross"
digest_priority: P1
review_depth: targeted-full-text-in-memory
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, saferl, full-text-triage-in-memory]
---

# Safety Handshakes: Bidirectional Assurances for Hierarchical Embodied Systems

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.27056v1`, published `2026-12-16T17:50:44Z`, updated `2026-12-16T17:50:44Z`).
- Primary category: `cs.RO` | Categories: `cs.RO, cs.AI, cs.CV`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `SafeRL` / `Shielding-SafetyFilters` | **Priority:** `P1` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** Proposes Safety Handshakes, a dual hierarchical assurance architecture pairing an autonomy graph with a parallel graph of safety guardians (low-level CBF-QP filters G_0, trajectory/track monitors G_1, VLM/LLM semantic reasoners G_2, and cross-robot coordinators G_3) that exchange versioned executable assume-guarantee contracts C = (A, G) governed by formal Refinement (Def. 2), hierarchical Establishment (Def. 3), a deadline allocation rule Δ + L + T_dec + T_comm + T_act + T_rec + δ ≤ T^irr (Eq. 3), PREPARE-ACK-COMMIT intersection updates, and evidence-driven validity. Evaluated across 10,048 simulated episodes (9,120 across 16 ManiSkill manipulation families and 928 CarlaAir multirotor flights across 140 held-out-hazard scenes) and 77 physical hardware trials (63 on Franka FR3, 7 on Neros Archer quadrotor, 7 on crewed Pilatus PC-12 and Cirrus SR22T aircraft), bidirectional coordination cuts safety violations by an order of magnitude in simulation over independent guardians. In ManiSkill, the full handshake stack reduces mean violation rate from 0.34 (independent guardians) and 0.60 (no guardian) to 0.01 while raising mean safe completion from 0.47 to 0.87 (0.93 vs 0.00 on robot-robot tasks); in CarlaAir, it reduces unsafe flights from 34 (0.47) for independent guardians to four (0.06; 0 on dynamic hazards) across 72 communication-ablation scenes and from 0.42–0.44 to 0 (0.89 safe completion) across 36 stale-evidence scenes (≥ 25 s occlusion or link drop). On Franka FR3 hardware (seven trials per task and method), the full stack is the only configuration with 0.00 violation on all three tasks (7/7 violation-free per task; mean success 0.93, 0.86, 0.64 vs independent-guardian violations 0.21, 0.64, 1.00); on Archer hardware, all three ground-station flights complete violation-free through an 80 s datalink and reasoner outage (0.25 s airspace-feed enforcement), three of four depth-camera flights complete (one 4.45 m minimum separation dip inside a 5 m standoff and a pilot takeover on full route blockage), and all seven crewed advisory flights remain clear of hazards with timely warnings.
- **Relevance & boundary:** Landmark blueprint for compositional shielding and runtime assurance in foundation-model-enabled embodied systems, showing how to connect slow semantic reasoners to fast formal CBF-QP filters via reviewed template vocabularies (so learned models never directly set margins or priorities) while propagating runtime blockages upward for recovery. Explicit limitations verified from the paper: assurance remains contingent on observation quality, refinement soundness, and enforcer capability—all four CarlaAir full-stack violations stem from G_2 missing static hazards, and ManiSkill learned VLM perception (Perceived, 30-scene subset) degrades to 0.10–0.93 violation rates versus 0.00–0.05 with declared hazards; hardware trials have small sample sizes (seven per task/method on Franka, seven quadrotor flights, seven crewed advisory flights with injected hazards/ATC and manual pilot waypoint entry); and real-world stacks depend on remote GPUs (NVIDIA RTX 5090, B200, B300, L40) with 31–65 s reasoner binding times on Archer depth-camera flights.

### Verbatim anchors (checked against extracted PDF text)

> "Across over 10,000 simulated episodes and physical experiments spanning robotic manipulation (Franka FR3), multirotor autonomy (Neros Archer), and crewed aviation (Cirrus SR22T and Pilatus PC-12), results demonstrate its applicability across heterogeneous autonomous systems. Compared with independently operating guardians, coordinated assurance reduces safety violations by an order of magnitude in simulation."

> "Across the 72 scenes of the communication comparison, independent guardians violate a safety requirement in 34 flights, compared with four under the full stack, which also completes more of these missions safely."

## Author abstract (official arXiv API)

As agentic embodied systems grow in capability, ensuring safety becomes increasingly difficult as decisions span heterogeneous layers of autonomy. Conventional safety mechanisms provide physically grounded guarantees but struggle to accommodate implicit, context-dependent, and dynamically evolving hazards, while agentic reasoning offers semantic flexibility without the temporal and physical guarantees required for safety-critical execution. We test whether coordinating safety mechanisms across layers improves system-level safety and safe task completion compared with running the same mechanisms independently. We propose Safety Handshakes, a dual hierarchical architecture that augments an agentic autonomy stack with a parallel hierarchy of safety guardians coordinating through executable, versioned assume--guarantee protocols. A bidirectional cross-layer protocol refines semantic safety obligations into physically enforceable constraints downward while propagating assumption failures and enforcement feedback upward to guide contextual recovery. Our protocol coordinates the enforcement and revision of safety obligations in response to evolving evidence, while respecting timing constraints and preserving safety authority. Across over 10,000 simulated episodes and physical experiments spanning robotic manipulation (Franka FR3), multirotor autonomy (Neros Archer), and crewed aviation (Cirrus SR22T and Pilatus PC-12), results demonstrate its applicability across heterogeneous autonomous systems. Compared with independently operating guardians, coordinated assurance reduces safety violations by an order of magnitude in simulation. More broadly, we aim to establish compositional safety assurance as a foundation for increasingly capable autonomous systems.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.27056
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.27056v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.27056
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
