---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0F538DDBF6A11710
title: "Can LLMs Plan Without PDDL Post-Training?"
authors: ["Augusto B. Corrêa", "Alexander Tuisov", "Alexander Shleyfman", "André G. Pereira"]
year: 2026
doi: "10.48550/arxiv.2612.25471"
doi_type: arxiv-repository-doi
arxiv: "2612.25471v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25471"
latest_url: "https://arxiv.org/abs/2612.25471"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-17
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9"
datacite_json_sha256: "aa68038f89be29b23b6cfc6ad34f4a20fb2dbc426c793d50476e82a6e531be20"
arxiv_abs_html_sha256: "b91402aada3fe74dfee6facdd3d0e7485e4de0b48a1acdfc2972fce0962cf40f"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Can LLMs Plan Without PDDL Post-Training?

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

- `Digest: December 17`; ledger line 134; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Can LLMs Plan Without PDDL Post-Training?** · P1
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): Auditing Olmo 3's open pipeline across 4.96B base-training documents (4.04B 7B pre-training plus 350.6M 7B and 563.1M 32B mid/long-context documents) and 94.93M post-training rows (including all 10.69M trained rows) finds zero IPC 2023 Learning Track tasks or domains, zero PDDL rows in SFT or RLVR, and only two non-benchmark PDDL prompts in Think DPO. Evaluated across three runs on 977 IPC 2023 tasks, reasoning post-training (Think) raises average solved rate from 0.0% (Base) and 0.4% (direct-answer Instruct) to 21.9% at 7B (110.3 SFT, 147.3 DPO, 214.3 RLVR tasks) and from 0.6% (Base) to 49.4% (483.0 tasks) for Olmo 3.1 32B Think, while pre-training domain mentions fail to predict per-domain coverage. ([full text](https://arxiv.org/pdf/2612.25471v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Provides direct corpus-audit evidence against the hypothesis that LLM planning gains after CoT SFT and RLVR require PDDL benchmark memorization or PDDL-specific post-training, while showing that trace compression (DPO) and zero-PDDL verifiable RL drive large gains that scale with capacity. Bounded to one open model family (Olmo 3 / 3.1) and the 977 easy IPC 2023 Learning Track tasks: paraphrased/isomorphic contamination, non-PDDL transfer sources (math, code, or language puzzles like Tower of Hanoi and Sokoban), and proprietary model pipelines remain outside scope, while dead-end spatial domains (Sokoban 9.1%, Floortile 4.5% at 32B) and malformed actions (33.7% of all tasks at 7B) still bottleneck performance. ([full text](https://arxiv.org/pdf/2612.25471v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- No IPC 2023 benchmark tasks appear in audited training data, and post-training contains only two non-benchmark PDDL prompts in Think DPO. — 0 IPC tasks; 0 PDDL in SFT/RLVR; 2 prompts in Think DPO (p. 1): "We found no match for any of the tested IPC tasks in the audited data. Only two post-training prompts contained PDDL, both during preference tuning, and neither was about solving these problems."
- At 7B, CoT reasoning post-training (Think) achieves 21.9% average solved rate vs. 0.0% for Base and 0.4% for direct-answer Instruct. — 21.9% vs. 0.0% (Base) and 0.4% (Instruct) (p. 1): "Across three runs on 977 tasks, a 7B reasoning model solved 21.9% on average, compared with 0.0% for the base model (before any post-training) and 0.4% for the direct-answer post-trained (i.e., without chain-of-thought) model."
- Zero-PDDL RLVR drives substantial gains at both scales, reaching 49.4% avg@3 and 63.7% pass@3 on 32B Olmo 3.1. — +67 tasks (7B), +154 tasks (32B) to 49.4% avg@3 / 63.7% pass@3 (p. 4): "Finally, RLVR drives large further gains with zero PDDL prompts (Figure 2, right), adding +67 tasks at 7B and +154 tasks at 32B, where final coverage reaches 483.0 avg@3 (49.4%) and 622 pass@3 (63.7%)."
- Pre-training domain mention counts do not predict final Think planning coverage across domains. — 7 to 26 mentions -> 55.4% to 96.0% at 32B (p. 5): "The five highest-scoring domains (Miconic, Ferry, Childsnack, Satellite, and Spanner) each appear in only 7 to 26 PDDL mentions in the 7B base corpus, yet reach 55.4% to 96.0% at 32B"

- Boundary (search pipeline): Evaluates only the 977 easy training tasks (omitting harder IPC 2023 splits), does not evaluate the 32B Instruct branch or RL-Zero checkpoints, skips truncated upload leftovers in the 7B pre-training mix, and does not isolate which non-PDDL post-training signals (math, code, or language puzzles) drive transfer.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.25471v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.25471
- Versioned PDF: https://arxiv.org/pdf/2612.25471v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-01.xml` (SHA-256 `c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.25471 (captured bytes SHA-256 `aa68038f89be29b23b6cfc6ad34f4a20fb2dbc426c793d50476e82a6e531be20`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.25471.html` (SHA-256 `b91402aada3fe74dfee6facdd3d0e7485e4de0b48a1acdfc2972fce0962cf40f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 134

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
