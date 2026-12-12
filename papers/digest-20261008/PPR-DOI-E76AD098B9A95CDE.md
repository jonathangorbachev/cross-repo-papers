---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E76AD098B9A95CDE
title: "NanoProof: Open and Efficient Automated Theorem Proving in Lean 4"
authors: ["Matěj Kripner", "Milan Straka"]
year: 2026
doi: "10.48550/arxiv.2610.11605"
doi_type: arxiv-repository-doi
arxiv: "2610.11605v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11605"
latest_url: "https://arxiv.org/abs/2610.11605"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7"
datacite_json_sha256: "da0bb6adec79557ca1f8dc47aa0e3e2aebab9617fa7e3151868abd2e789645de"
arxiv_abs_html_sha256: "8a39c05ca5133a4fe307bdb58924e59b8c3afef65f89bf47fe32a72eabd6fb46"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# NanoProof: Open and Efficient Automated Theorem Proving in Lean 4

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

- `Digest: October 7–8`; ledger line 560; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **NanoProof: Open and Efficient Automated Theorem Proving in Lean 4** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): NanoProof reports 50.8% pass@16 on MiniF2F-Test at roughly 90x and 7x less compute than HyperTree Proof Search and ABEL and more than four orders of magnitude less than AlphaProof, and releases LeanTree with 92,927 independently verified proof trees; 9.53% of Mathlib tactic proofs are excluded and the authors state that only diverse tactic sampling is ablated. ([full text](https://arxiv.org/pdf/2610.11605v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): An open, reproducible prover-plus-dataset comparator for a formal-reasoning program; but its headline compute ratios rest on the authors' estimates and it does not establish competitiveness with large pretrained provers at equal compute. ([full text](https://arxiv.org/pdf/2610.11605v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- MiniF2F-Test score and compute relative to comparable provers — 50.8% pass@16; ~90x and ~7x less compute than HTPS and ABEL; >4 orders of magnitude less than AlphaProof (p. 1): "NanoProof achieves 50.8% pass@16 on MiniF2F-Test,
exceeding the two closest systems of its class, HyperTree
Proof Search and ABEL, at roughly 90× and 7× less compute,
and using more than four orders of magnitude less compute
than AlphaProof."
- RL-training result and replication — 51.3% mean on MiniF2F-Valid over 3 runs (min 51.2%, max 51.6%) at 256 MCTS iterations (p. 8): "After 100 steps of RL training, or 45 hours, NanoProof
achieves a mean performance of 51.3% on MiniF2F-Valid
over 3 runs (min: 51.2%, max: 51.6%) under the budget of 256"
- Released structured proof-tree dataset — 92,927 extracted proof trees, each independently verified (p. 5): "The dataset contains 92,927 extracted proof trees
from a recent version of Mathlib,5 the standard library of
human-written proofs in Lean. Details about the structure of
the dataset are provided in Appendix H. Importantly, each
included tree is independently verified"
- Coverage gap in the extracted dataset — 9.53% of Mathlib tactic proofs excluded because validity could not be verified (p. 5): "Specifically, 9.53% of tactic
proofs in Mathlib were not included in LeanTree because
the validity of all tactics in the extracted proof trees could
not be verified."
- Ablation scope — Only diverse tactic sampling is ablated; other search-level techniques are descriptive only (p. 9): "only diverse tactic sampling
is ablated, while the other search-level techniques are reported through descriptive statistics only."
- Lean REPL tooling finding exploited by the prover — 12 incorrect proofs found in the MiniF2F validation set that the old REPL accepted (p. 14): "Our prover managed to exploit these inconsistencies, finding 12 incorrect proofs in the MiniF2F validation
set that passed verification in the REPL when using the tactic"

- Boundary (search pipeline): Does not establish that the factorized execution-guided class is competitive at equal compute with large pretrained provers (its score is below open-weight linear provers), and its central comparison relies on estimated/converted compute; it evaluates only MiniF2F and does not ablate its own pipeline beyond diverse tactic sampling.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.11605v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.11605
- Versioned PDF: https://arxiv.org/pdf/2610.11605v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-19.xml` (SHA-256 `6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11605 (captured bytes SHA-256 `da0bb6adec79557ca1f8dc47aa0e3e2aebab9617fa7e3151868abd2e789645de`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 560

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

