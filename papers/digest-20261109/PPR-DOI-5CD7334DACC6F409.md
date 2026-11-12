---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5CD7334DACC6F409
title: "LeanDojo-v2: A Comprehensive Library for AI-Assisted Theorem Proving in Lean"
authors: ["Ryan Hsiang", "William Adkisson", "Robert Joseph George", "Anima Anandkumar"]
year: 2026
doi: "10.48550/arxiv.2611.09048"
doi_type: arxiv-repository-doi
arxiv: "2611.09048v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09048"
latest_url: "https://arxiv.org/abs/2611.09048"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-11-09
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341"
datacite_json_sha256: "984236a91ba9167bb4e2cebc7ab12a83969212404a1cbbdf6608bcb636f16970"
arxiv_abs_html_sha256: "d5604031524a027ed0972dc66b3d04fc92483158568b902c5eaf046c63a757d9"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# LeanDojo-v2: A Comprehensive Library for AI-Assisted Theorem Proving in Lean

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

- `Digest: November 9`; ledger line 426; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **LeanDojo-v2: A Comprehensive Library for AI-Assisted Theorem Proving in Lean** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): The library reports no proving accuracy and no benchmark comparison; its concrete numbers are a three-level difficulty split at the 33rd and 67th percentiles of proof length and a claimed build-time reduction from over ten minutes to a few seconds when local CTranslate2 inference is replaced by the HuggingFace API. Proof search is Pantograph DFS or MCTS over a goal-tactic graph with shortest-path recovery of a minimal-length proof. ([full text](https://arxiv.org/pdf/2611.09048v1))
- `Digest: November 9` relevance and boundary cell (verbatim): This is setup and integration infrastructure for Lean, so it cannot improve a 9D decision about data or memory; it only lowers the cost of running formal-reasoning experiments. Nothing in it measures a learner or a proof-search outcome. ([full text](https://arxiv.org/pdf/2611.09048v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Extracted theorems are stratified into three difficulty levels by proof-length percentiles, which sets the curriculum order. — Easy / medium / hard cut at the 33rd and 67th percentiles of proof length in proof steps; repositories sorted by number of easy theorems for progressive training (p. 2): "We categorize theorems extracted by LeanDojo into three difficulty levels—easy,
medium, and hard—based on the 33rd and 67th percentiles of proof lengths, measured by the number
of proof steps."
- Moving autocompletion to a hosted inference API removes a local C++ dependency and shortens the build. — Build time from over ten minutes to a few seconds, versus LeanCopilot with CTranslate2; single unrepeated claim (p. 3): "Compared to LeanCopilot, this approach removes the need to install C++ inference libraries
such as CTranslate2, reducing the build time from over ten minutes to just a few seconds."
- Proof search is graph search over goal states with shortest-path proof recovery. — Goal-tactic graph with Pantograph DFS or MCTS, then a shortest-path algorithm to recover a minimal-length tactic sequence (p. 3): "To recover the proof, we apply a shortest-path algorithm
to reconstruct the tactic sequence that traverses from the initial goal state to the terminal state in
the fewest steps, ensuring a minimal-length proof."
- The library is meant to be extended rather than only used. — Abstract BaseAgent and BaseProver classes, with trainers and provers implemented for LeanAgent and HuggingFace as instances (p. 4): "We implement trainers and provers for
LeanAgent and HuggingFace, but we also provide abstract classes, e.g., BaseAgent, BaseProver,
so that users can implement their own training and theorem-proving pipelines."

- Boundary (search pipeline): Does not establish that LeanDojo-v2 improves proving success, training efficiency or mathematician productivity; no experiment of any kind is reported. It cannot support a claim about which model, curriculum or search algorithm is better for Lean, and its LeanAgent integration re-implements a published trainer rather than testing it. The build-time figure is an unmeasured engineering anecdote.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.09048v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.09048
- Versioned PDF: https://arxiv.org/pdf/2611.09048v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-15.xml` (SHA-256 `12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09048 (captured bytes SHA-256 `984236a91ba9167bb4e2cebc7ab12a83969212404a1cbbdf6608bcb636f16970`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 426

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

