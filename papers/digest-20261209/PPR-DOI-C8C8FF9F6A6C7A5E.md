---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C8C8FF9F6A6C7A5E
title: "Phase transitions in depth of deductive reasoning: The Sudoku problem on random graphs"
authors: ["Nil Fajas Descamps", "Cédric Koller", "Dario Sergo", "O. Duranthon", "Lenka Zdeborová"]
year: 2026
doi: "10.48550/arxiv.2612.12049"
doi_type: arxiv-repository-doi
arxiv: "2612.12049v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.12049"
latest_url: "https://arxiv.org/abs/2612.12049"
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
datasets: []
models: []
tasks: []
categories: ["cond-mat.dis-nn", "cond-mat.stat-mech"]
primary_category: "cond-mat.dis-nn"
digest_date: 2026-12-09
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a"
datacite_json_sha256: "3f1b15314fe367bf94ff6ab3f43c359d1fcb4068cb1e8a176a6aa6bc7cb26d50"
arxiv_abs_html_sha256: "49f62d4100535ec220d704a08f946d1b5eb233c6e062fa0f281db58e2e3f793e"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Phase transitions in depth of deductive reasoning: The Sudoku problem on random graphs

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label. This digest is **first-party**: produced by this vault's own
> literature-window-digests pipeline (screening and annotation drafted by agent readers, parent-verified),
> not supplied by an outside author; its cells remain triage, not evidence. The paper text, tables, figures,
> methods and results have **not** been audited for this note. Repository DOI establishes no journal
> publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- `Digest: December 9`; ledger line 237; section: Model dynamics and physics; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Phase transitions in depth of deductive reasoning: The Sudoku problem on random graphs** · P2
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): On random d-regular graphs up to N = 99,996 vertices (n = 72 greedy-sampled instances per point) solved by synchronous parallel direct deduction (DD), the authors report a transition at critical hint density ρc from shallow reasoning (T ∼ log N, seriality ⟨m⟩ → 0 as N grows) for ρ > ρc to deep reasoning (T(N) ∼ N 3/4 at minimal greedy ρ for tested d > q, ⟨m⟩ > 0) for ρ < ρc, while q = d shows no transition. Using a replica- and color-symmetric backtracking dynamical cavity analysis in the N → ∞, H → ∞ limit, they classify typical trajectories into fast (⟨m⟩ = 0), marginal (continuous ⟨m⟩ transition, e.g., q = 4, d = 5), and mixed (discontinuous ⟨m⟩ jump, e.g., q = 4, d = 7) branches matching greedy finite-N cumulative distributions, and report that shallow trajectories persist in deep-regime hint densities when small depth is imposed. ([full text](https://arxiv.org/pdf/2612.12049v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Provides a statistical-physics model of deductive reasoning depth under a fixed inference rule, showing that both hint density and hint arrangement separate parallel shallow computation from serialized deep chains. Sharp boundary: results are theoretical and synthetic on random d-regular graph colorings under synchronous DD (assuming replica/color symmetry and a N → ∞, H → ∞ conjecture for typical instances), not empirical LLM evaluations, and Section IV plus Appendices A–F are omitted from the provided excerpt. ([full text](https://arxiv.org/pdf/2612.12049v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Reasoning depth scales logarithmically above the critical hint density ρc and much faster than log(N) below ρc. — T(N) ~ log(N) for ρc < ρ < 1 vs faster growth for ρ < ρc (p. 4): "Indeed, for ρc < ρ < 1 we find that T (N ) ∼ log(N ), while for ρ < ρc we find that T (N ) grows much faster than log(N )."
- At the minimal hint density reached by greedy sampling, empirical depth scaling is compatible with N^(3/4) for tested d > q. — T(N) ~ N^(3/4) (p. 4): "Specifically, for the minimal ρ that this greedy procedure can achieve, empirical simulations suggest that the reasoning depth is compatible with a power-law scaling T (N ) ∼ N 3/4 for the tested values of d > q shown in Figure 7 in Appendix A 2."
- Seriality ⟨m⟩ undergoes a continuous transition for (q, d) = (4, 5) and a discontinuous jump for (q, d) = (4, 7). — continuous at (4, 5), discontinuous at (4, 7) (p. 4): "The seriality changes continuously at the transition from marginal deep to shallow reasoning for (q, d) = (4, 5), and discontinuously at the transition from mixed deep to shallow reasoning for (q, d) = (4, 7)."
- Imposing a small reasoning depth yields shallow trajectories even at hint densities where typical trajectories are deep. — shallow trajectories exist in deep-regime ρ (p. 1): "Imposing a small reasoning depth, we find shallow trajectories even at hint densities where typical trajectories are deep, showing that reasoning depth depends strongly on how the available information is arranged."

- Boundary (search pipeline): Section IV (depth-constrained Sudokus) and Appendices A–F are omitted from the provided excerpt, leaving the exact construction algorithms, empirical depth-budget data, and proofs uninspected; additionally, greedy sampling only approximates the micro-canonical typical ensemble, and all results are on synthetic random graph coloring without LLM experiments.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.12049v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.12049
- Versioned PDF: https://arxiv.org/pdf/2612.12049v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-01.xml` (SHA-256 `58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.12049 (captured bytes SHA-256 `3f1b15314fe367bf94ff6ab3f43c359d1fcb4068cb1e8a176a6aa6bc7cb26d50`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.12049.html` (SHA-256 `49f62d4100535ec220d704a08f946d1b5eb233c6e062fa0f281db58e2e3f793e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 237

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
