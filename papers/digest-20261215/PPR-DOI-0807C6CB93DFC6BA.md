---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0807C6CB93DFC6BA
title: "The Harder-Narasimhan Filtration of Training Dynamics"
authors: ["Akramjit Singh Sandhu"]
year: 2026
doi: "10.48550/arxiv.2612.20162"
doi_type: arxiv-repository-doi
arxiv: "2612.20162v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20162"
latest_url: "https://arxiv.org/abs/2612.20162"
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
categories: ["cs.LG", "math.OC", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-15
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "d33af794c880bc3b97dea630b992e3138af4cb35a952f677cbc5061c621b4292"
datacite_json_sha256: "5e057d5a1439322c6e419fa8df4c2d73843997560bebcfe2a58e8c034e060ca2"
arxiv_abs_html_sha256: "7956080d044dae4ac86309a09856553d84ef4ff6c634d14100045459aeb6a5f5"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# The Harder-Narasimhan Filtration of Training Dynamics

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

- `Digest: December 15`; ledger line 273; section: Model dynamics and physics; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **The Harder-Narasimhan Filtration of Training Dynamics** · P2
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Formalizing the theory in Lean 4, the paper proves that in a solvable exponential-decay model below an explicit sharp threshold epsilon_0, the epsilon-learned filtration reaches the Harder-Narasimhan (HN) flag of decreasing decay rates step by step (grouping equal-rate modes), whereas sign descent reaches the weight flag starting with lighter modes, and extends the framework to differentiable architectures, Fenchel-Young losses of finite condition number, and mirror flows via a linear residual law and an explicit defect-budget bound. Empirically, experiments certify only the first steps of the flag on small fully connected and convolutional networks trained by gradient descent in the lazy regime, while three experiments fail and on CIFAR-10 a further 4 of 21 and 13 of 39 checks fail in two experiments. ([full text](https://arxiv.org/pdf/2612.20162v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Offers a Lean 4-verified mathematical framework connecting gradient-flow spectral bias, Fenchel-Young losses, mirror preconditioners, and epoch-wise double descent to Harder-Narasimhan filtrations and an explicit defect budget tracking departures from the initialization generator. Practically bounded to the lazy gradient-descent regime and the first steps of the flag—failing across three experiments and 4 of 21 plus 13 of 39 checks in two CIFAR-10 experiments—and in this excerpt Sections 4-14 and Appendices A-D (pages 15-133) are omitted, leaving the detailed proofs, defect-integral bounds, and experimental setups unexamined. ([full text](https://arxiv.org/pdf/2612.20162v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Residual obeys a linear law with initialization generator for differentiable architectures, Fenchel-Young losses, and mirror flows. — linear residual law with finite condition number kappa (p. 1): "For differentiable architectures, Fenchel–Young losses of finite condition number and mirror flows, the residual obeys a linear law whose generator at initialization supplies the modes and rates."
- Solvable-model threshold theorem contrasts the HN flag under standard decay with the weight flag under sign descent. — epsilon < epsilon_0 reaches HN flag; sign descent reaches weight flag (p. 5): "For every tolerance below an explicit sharp threshold ε0 , the learned filtration of the solvable model reaches the HN flag step by step. Sign descent reaches the weight flag instead, starting with the lighter modes (Corollary 4.8)."
- Empirical evaluation certifies only early flag steps in the lazy regime and fails in three experiments plus CIFAR-10 checks. — 3 failed experiments; 4 of 21 and 13 of 39 CIFAR-10 checks fail (p. 5): "Three of the experiments fail. On CIFAR-10 a further 4 of 21 and 13 of 39 checks fail, in two experiments. There the order is certified only for the first steps of the flag and only on networks trained by gradient descent in the lazy regime"
- Excess risk decomposes step-by-step along the HN flag, exactly for square loss and up to condition number kappa otherwise. — exact for square loss; up to kappa = M/m in general (p. 5): "The decomposition is exact for the square loss and holds up to the loss’s condition number in general."

- Boundary (search pipeline): In the provided excerpt, pages 15-133 (Sections 4-14 and Appendices A-D containing the full proofs, explicit defect-budget formulas, network architectures, hyperparameters, and experiment tables) are omitted, preventing independent verification of the three failed experiments, exact tolerances, and CIFAR-10 check definitions; empirical certification itself fails outside the lazy gradient-descent prefix regime.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.20162v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.20162
- Versioned PDF: https://arxiv.org/pdf/2612.20162v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-04.xml` (SHA-256 `d33af794c880bc3b97dea630b992e3138af4cb35a952f677cbc5061c621b4292`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.20162 (captured bytes SHA-256 `5e057d5a1439322c6e419fa8df4c2d73843997560bebcfe2a58e8c034e060ca2`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.20162.html` (SHA-256 `7956080d044dae4ac86309a09856553d84ef4ff6c634d14100045459aeb6a5f5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 273

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
