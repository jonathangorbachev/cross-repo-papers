---
type: paper
provenance: external-literature
paper_id: PPR-DOI-02EA4B39ADA7AF45
title: "Unit Tests for Circuit Boards: Closing the Feedback Loop for AI Hardware Design"
authors: ["Ruirong Huang", "Zhe Ou", "Jienan Chen", "Zihan Wang", "Renjie Zhao"]
year: 2026
doi: "10.48550/arxiv.2612.27211"
doi_type: arxiv-repository-doi
arxiv: "2612.27211v1"
arxiv_id: "2612.27211"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.27211"
latest_url: "https://arxiv.org/abs/2612.27211"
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
categories: ["cs.AI", "cs.AR", "cs.SE"]
primary_category: "cs.AI"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C5"
digest_listing_type: "new"
digest_priority: P2
review_depth: targeted-full-text-in-memory
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, full-text-triage-in-memory]
---

# Unit Tests for Circuit Boards: Closing the Feedback Loop for AI Hardware Design

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.27211v1`, published `2026-12-16T18:56:23Z`, updated `2026-12-16T18:56:23Z`).
- Primary category: `cs.AI` | Categories: `cs.AI, cs.AR, cs.SE`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C5` | **Priority:** `P2` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** Presents PCBUnit, a Python/MCP verification harness wrapping four parallel category agents (Codex CLI with gpt-6.2-sol at reasoning effort xhigh) across DC, quasi-static, full-wave, and thermal physics to unit-test KiCad PCBs against datasheet and standard limits. To block agent shortcuts and self-grading, PCBUnit enforces a fixed part-by-category test grid, verifies every quoted limit verbatim on its cited page before freezing it, uses strace to require category-validated free simulators (ngspice, Xyce, openEMS, Palace, Elmer), independently reruns scripts at finer settings and tolerance corners to compute error bands with three-valued verdicts (satisfied, violated, not yet known), and compiles unresolved modes into 7-phase safety-ordered bench plans. Across 15 open-source boards (1,440 parts; 5,760 cells), PCBUnit checked all 1,440 parts (2.8 times the bare gpt-6.2-sol agent's 36.2%), decided 5,456 of 5,760 cells (95%), verified 838/838 quotes on the cited page (vs. 605/949, 63.8%), drew 407/438 verdicts from validated simulators (vs. 16/443, 3.6%), matched error-band outcomes on 832/832 failure modes (vs. 212/832, 25%), and cut bench-plan residual risk to 0.1% (vs. 82%) in 444 steps and 2,519 person-minutes (vs. 922 and 5,477) with 0 safety violations (vs. 202) using 0.39 times the bare agent's agent-minutes and 0.53 times its tokens per decided cell (4.55 simulation CPU core-hours vs. ≥25,900 estimated whole-board full-wave). On HackRF One 42 of 45 reported violations are verified real design problems, on four unseen private boards it decided 91% of cells, and on a 768-part private FMCW radar board (3,015/3,072 cells, 98%) ngspice simulation identified a real TPS54A24 buck-converter bootstrap wiring fault that had overheated the fabricated hardware.
- **Relevance & boundary:** Provides a transferable verifier architecture for physical and non-exact domains by decoupling agent-written test generation from deterministic harness grading, provenance-checked oracles, simulator enforcement, uncertainty-aware ternary verdicts, and risk-prioritized bench escalation. Verified boundaries: PCBUnit evaluates board verification rather than closing an automated KiCad edit-repair loop, omits board-level EMC, trace heating, mechanical stress, aging, and temperature-induced parameter shifts, depends on explicit part numbers (misquoting placeholder symbols) and agent-supplied worst-case corners/margins, evaluates only one model (gpt-6.2-sol), and estimates bench residual risk assuming each bench step decides its failure mode.

### Verbatim anchors (checked against extracted PDF text)

> "PCBUnit checked all 1,440 parts, 2.8 times as many as the bare agent, and decided 95% of their 5,760 cells, i.e., settled each without a bench measurement."

> "Every limit it quoted appeared on the cited page (vs. 64% for the bare agent), and 407 of its 438 verdicts came from validated simulators (vs. 16 of 443). Its bench plans would leave 0.1% of the risk (vs. 82%) in less than half the person-minutes, with no step that could damage the board (vs. 202)."

## Author abstract (official arXiv API)

AI agents can design circuit boards, but they have no unit tests to check their own edits. Design-rule checks cover only the fabricator's geometry rules, not the limits in each part's datasheet, so violations of those limits surface weeks later on a built board. We present PCBUnit, a harness that gives circuit boards unit tests. Our key observation is that the test oracle is already written in datasheets and standards. The harness gives each part a cell per physics category, an agent fills in the failure modes and their quoted limits, and each simulated reading carries an error band. What simulation cannot decide becomes safe bench steps. The agent writes each simulation, but the harness computes the error band and grades the reading, so the agent cannot grade its own test. On 15 open-source boards, PCBUnit checked 2.8 times as many parts as a bare agent given the same simulators and datasheets, quoted every limit from the page it cited and took 25 times as many verdicts from validated simulators. Its bench plans would leave 0.1% of the risk (vs. 82%), with no step that could damage the board. More details can be found at https://hopwinslab.com/project/2027-MobiSys-PCBUnit.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.27211
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.27211v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.27211
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
