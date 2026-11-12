---
type: paper
provenance: external-literature
paper_id: PPR-DOI-12DAF70524E5DF7E
title: "Lea: An Agent Backbone for Mathematician-Controlled Formalization in Lean"
authors: ["Shaswat Patel", "Daniel Aarao Reis Arturi", "Kevin Gomez", "Jaume de Dios Pont", "Jorge Poco", "Eduardo V. Teixeira", "Sam Westrick", "Claudio Silva", "Chinmay Hegde"]
year: 2026
doi: "10.48550/arxiv.2611.08849"
doi_type: arxiv-repository-doi
arxiv: "2611.08849v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.08849"
latest_url: "https://arxiv.org/abs/2611.08849"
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
categories: ["cs.HC"]
primary_category: "cs.HC"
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
arxiv_api_bytes_sha256: "571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b"
datacite_json_sha256: "b8547fd70b0c4268b2b46780d38d14bf61b77795c91e2de5c0fe9ac7ce4bbff7"
arxiv_abs_html_sha256: "da659d51c4859a7f75063ffe68ef84a07152a911e5353545b41704a6e8a0f134"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Lea: An Agent Backbone for Mathematician-Controlled Formalization in Lean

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

- `Digest: November 9`; ledger line 423; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Lea: An Agent Backbone for Mathematician-Controlled Formalization in Lean** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): One case study reports a complete Lean development of the Durfee square generating function from Mathlib alone, produced with GPT-5.5 in three sessions and 38 sub-agent invocations, 28 human messages and 24.7M tokens, with one sub-agent requiring substantive correction. No controlled comparison, benchmark or domain evaluation is reported, and the paper motivates itself with a cited survey in which 81.7% of respondents preferred full or partial human control. ([full text](https://arxiv.org/pdf/2611.08849v1))
- `Digest: November 9` relevance and boundary cell (verbatim): This is interface and infrastructure for human-in-the-loop Lean formalization, so it supplies a provenance design but no measurement of proof-search quality or of any learner. It cannot by itself improve a 9D data decision. ([full text](https://arxiv.org/pdf/2611.08849v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- A complete Lean development was produced from a natural-language outline with Mathlib alone. — Durfee square generating function, GPT-5.5, Mathlib for Lean 4.32, three sessions, 38 sub-agent invocations, blueprinted decomposition (p. 5): "The proof spans three sessions and 38 sub-agent invocations, is organized by a
blueprint worked out with the agent"
- Steering caught one substantive agent error, a sub-agent proving a restatement instead of the target. — One sub-agent requiring substantive correction out of 38 invocations; the rest of the 28 human messages were confirmations of definitions or proof approaches (p. 5): "One sub-agent near the end required substantive
correction, having proved a trivial restatement of an earlier lemma rather than the target."
- Verification is split into an elaboration guarantee and a stronger kernel-replay guarantee. — Formalized = elaborates without sorry; verified = additionally passes SafeVerify kernel replay, per-declaration type matching and an axiom whitelist (p. 3): "A proof is formalized when its file elaborates without sorry, and verified when it additionally passes
SafeVerify’s kernel replay, per-declaration type matching, and axiom whitelist [9]."
- Even a verified proof does not establish that the Lean statement expresses the intended mathematics. — Named the faithfulness gap; the audited status is left to the mathematician and removed if any input hash changes (p. 4): "Even verified asserts only that the proof establishes the Lean statement, not that the
statement expresses what the author intended, the faithfulness gap [21]."
- The case study's cost is reported in tokens as well as turns. — 24.7M tokens across three chat sessions and 38 sub-agent invocations, four core Lean files (p. 9): "The development was produced with GPT-5.5 against Mathlib for Lean 4.32 and consumed 24.7M
tokens across three chat sessions and 38 sub-agent invocations."

- Boundary (search pipeline): Does not establish that mathematician control improves formalization quality, speed or error rates: there is one case study, no baseline harness and no domain evaluation. It provides no evidence about LeanDojo-v2 or any other harness as a comparator, and its status vocabulary is a design proposal rather than a validated measure of faithfulness. Claims about the amount of substantive correction rest on the authors' own reading of a single run.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.08849v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.08849
- Versioned PDF: https://arxiv.org/pdf/2611.08849v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-14.xml` (SHA-256 `571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08849 (captured bytes SHA-256 `b8547fd70b0c4268b2b46780d38d14bf61b77795c91e2de5c0fe9ac7ce4bbff7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 423

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

