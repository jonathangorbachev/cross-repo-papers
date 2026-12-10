---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B7E95EFBDB810157
title: "Learning to Share, Not to Reason: What Recursive Collective Intelligence Teaches LLM Agent Groups"
authors: ["Di Zhu", "Zihan Chen", "Lei Nico Zheng"]
year: 2026
doi: "10.48550/arxiv.2612.15369"
doi_type: arxiv-repository-doi
arxiv: "2612.15369v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.15369"
latest_url: "https://arxiv.org/abs/2612.15369"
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
categories: ["cs.CL", "cs.AI", "cs.LG", "cs.MA"]
primary_category: "cs.CL"
digest_date: 2026-12-10
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e"
datacite_json_sha256: "f3a94816ee1c61274b1a49087257563e84e47c20485e807923ffd9c12a25c690"
arxiv_abs_html_sha256: "ca0a82cacda95278bd77e907793b3260b98fb1927f55e209215c14a5b1a54d50"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Learning to Share, Not to Reason: What Recursive Collective Intelligence Teaches LLM Agent Groups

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

- `Digest: December 10`; ledger line 144; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Learning to Share, Not to Reason: What Recursive Collective Intelligence Teaches LLM Agent Groups** · P1
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): Rebuilding recursive collective intelligence with four Qwen3.5-4B LoRA agents across four generations in two lineages (7,326 runs), the authors report that HiddenBench runs stating every private fact rise from 0 to about 0.86 (0.873 and 0.850 at G4), while per-agent accuracy jumps from 0.210 to 0.784 and 0.808 at G1 and gains only about 0.03 over G2 to G4 (reaching 0.818 and 0.838), compared with 0.911 for a single agent given every fact. Conditional on all facts being available, agent reasoning accuracy stays flat at 0.84 to 0.89 across generations (predicted within 0.03 by a fixed per-lineage curve, capping RCI at 0.86 to 0.87), G1 and G2 of lineage 1 match 2.98 and 2.86 untrained holders per fact, and training on stale G0 outputs costs 0.10 to 0.14 accuracy at G3. ([full text](https://arxiv.org/pdf/2612.15369v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Demonstrates for multi-agent post-training and self-improvement that label-free recursive training compounds only what its turn-level verifier rewards—fact disclosure—while leaving member reasoning capped by the base model and creating a persistent integration deficit (-0.08 to -0.09 vs a single informed agent). Scoped to one 4B model (Qwen3.5-4B) with rank-16 LoRA adapters, two lineages, four evaluation seeds (two on the redundancy dial), hidden-profile decision tasks (65 HiddenBench, 31 held-out SplitBench), observational rather than randomized available-fact counts M, and an excerpt omitting the middle appendix/references after page 9 and truncating the end. ([full text](https://arxiv.org/pdf/2612.15369v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Sharing rises monotonically across four generations while accuracy plateaus after G1 — Sharing: 0 to ~0.86; Accuracy: 0.80 at G1, +0.03 over G2–G4 (p. 1): "(1) Sharing improves in every generation: the share of runs with every private fact stated rises from 0 to about 0.86, while accuracy reaches 0.80 after one generation and gains only 0.03 in the next three."
- Conditional reasoning curve does not change across trained generations — 0.84 to 0.89 with all facts; curve fits within 0.03 (p. 1): "(2) Reasoning does not move: on HiddenBench an agent with every fact available is right 0.84 to 0.89 of the time in every generation, and one curve per lineage reproduces the accuracy of all eight trained models within 0.03."
- RCI substitutes for redundancy via higher fact arrival with ~80% integration — Worth 2 extra copies; ~4 in 5 arrived facts used (p. 1): "(3) One generation of RCI is worth two extra copies of every fact, and a model of transmission and integration predicts accuracy at each level of redundancy: training makes facts arrive, and an arrived fact is used about four times in five."
- First-generation HiddenBench accuracy jump over G0 in both lineages — 0.784 (+0.574 ± 0.033) and 0.808 (+0.598 ± 0.031) (p. 8): "One generation of training on verified turns lifts per-agent accuracy to 0.784 and 0.808 in the two lineages, a paired gain of +0.574 ± 0.033 and +0.598 ± 0.031."

- Boundary (search pipeline): In the provided excerpt, pages 10 to 32 (covering Sections 5.2–7 and Appendices A–O) are omitted, so full tables for the redundancy dial, two-step model fit, and paraphrase-tolerant fact tracking are not directly visible beyond the abstract, Section 1, and Appendices P–T. All experiments use a single 4B model with LoRA and two lineages.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.15369v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.15369
- Versioned PDF: https://arxiv.org/pdf/2612.15369v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-03.xml` (SHA-256 `73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.15369 (captured bytes SHA-256 `f3a94816ee1c61274b1a49087257563e84e47c20485e807923ffd9c12a25c690`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.15369.html` (SHA-256 `ca0a82cacda95278bd77e907793b3260b98fb1927f55e209215c14a5b1a54d50`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 144

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
