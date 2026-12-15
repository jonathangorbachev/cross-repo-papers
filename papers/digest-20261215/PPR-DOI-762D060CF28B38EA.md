---
type: paper
provenance: external-literature
paper_id: PPR-DOI-762D060CF28B38EA
title: "Capable Yet Inaccessible: Strategy Collapse in Multi-Strategy Large Language Model Reasoning"
authors: ["Sunbowen Li", "Dandan Song", "Yinuo Ge", "Haopeng Li", "Jingxuan Li", "Qiaohan Wang", "Xuanning Cao"]
year: 2026
doi: "10.48550/arxiv.2612.20613"
doi_type: arxiv-repository-doi
arxiv: "2612.20613v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20613"
latest_url: "https://arxiv.org/abs/2612.20613"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-15
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a"
datacite_json_sha256: "e521c4a2fb78d6419aee9d9d83b18410067de4f377e0c1d76abc35de661a5904"
arxiv_abs_html_sha256: "9cce600c04fb0cbc5fa3410e2def347ec072fa9161b319934309780745055ecf"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Capable Yet Inaccessible: Strategy Collapse in Multi-Strategy Large Language Model Reasoning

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

- `Digest: December 15`; ledger line 183; section: Post-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Capable Yet Inaccessible: Strategy Collapse in Multi-Strategy Large Language Model Reasoning** · P2
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): In verifiable symbolic search on 200 held-out problems with Qwen3-4B-Base, tag-trained Mixed+label reaches 98.0% Joint Pass@8 yet 0/200 unlabeled dual-strategy coverage (vs. 189/200 when tagged), whereas prefilling one unlabeled DFS first-fork step across 194 eligible problems restores pure DFS execution to 95.9% (matching 96.4% tagged) and 32-step continuation SFT supervising prefix h through the 7.4% first-fork tokens (+First-Branch) restores coverage to 86.0% versus 0% for token-matched +Prefix-Only. Conversely, on 200 Euclidean geometry problems using official-initialized Qwen3-8B fine-tuned on a coordinate-dominated corpus (65.1% of supervised tokens), omitting training tags raises unlabeled initial coordinate selection from 57.0% (Post-Tagged) to 87.0% (Post-Untagged), and equal-budget 64K mixed scheduling on Post-Tagged lowers Joint Pass@2 from 26.0% (unlabeled or coordinate-only) to 15.5%. ([full text](https://arxiv.org/pdf/2612.20613v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Distinguishes execution capability from autonomous strategy accessibility for post-training and test-time scaling, showing that early branching supervision can unlock suppressed strategies when alternatives are strong, while forced diversity backfires under equal compute when one strategy is weaker. Symbolic continuation SFT reveals seed-dependent tagged trade-offs (lowering tagged DFS by 34.88 pp on DFS-collapsed seed 23), narrow geometry SFT induces 74.3% truncation and drops accuracy from 57.0% to 21.2%, geometry evaluation relies on LLM judges, and pages 10-18 and parts of 9 and 19 are omitted. ([full text](https://arxiv.org/pdf/2612.20613v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Mixed+label achieves high unlabeled Joint Pass@8 while completely collapsing to zero dual-strategy coverage on fixed weights. — 98.0% Joint Pass@8, 0/200 Cov.@8 (p. 4): "Under unlabeled sampling, Mixed+label achieves 98.0% Joint Pass@8 without truncations yet attains 0/200 dual-strategy coverage: every pure-strategy solution follows BFS, with zero pure DFS trajectories."
- Prefilling a single legal DFS action at the first distinguishing branch without tags recovers pure DFS execution. — 95.9% pure DFS joint success (p. 5): "Conditioning on just one legal DFS expansion without any prompt tag (Force-DFS) restores pure DFS joint success to 95.9%."
- Supervising only the 7.4% first-fork tokens alongside the shared prefix restores dual-strategy coverage to 86.0%, whereas masking that fork leaves coverage at 0%. — 86.0% Cov.@8, 100.0% Joint Pass@8 (p. 6): "Moving just those 7.4% tokens onto the first fork in +First-Branch restores dual-strategy coverage to 86.0% and raises Joint Pass@8 to 100.0%, outperforming token-matched +Full-Trajectory at 65.0%."
- Under a shared 64K token budget in Euclidean geometry, forcing mixed synthetic and coordinate sampling lowers pass rate compared to unlabeled or coordinate-only sampling. — 26.0% down to 15.5% pass rate (p. 8): "under a shared 64K per-problem token budget, pass rate drops from 26.0% under unlabeled or coordinate-only sampling to 15.5% under mixed scheduling."

- Boundary (search pipeline): Middle pages 10-18 and parts of pages 9 and 19 are omitted from visible text (cutting off most of the Limitations section and symbolic appendix tables); narrow geometry SFT induces 74.3% truncation and drops overall answer accuracy from 57.0% (Official) to 21.2% (Post-Tagged); geometry grading and strategy labeling rely on LLM judges (GPT-6.1-Terra, GPT-6.2-sol, GPT-6.2-Astra); and the mid-proof geometry intervention covers only 11 cases (44 continuations per condition) with 0 to 1 pure synthetic completions.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.20613v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.20613
- Versioned PDF: https://arxiv.org/pdf/2612.20613v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-05.xml` (SHA-256 `153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.20613 (captured bytes SHA-256 `e521c4a2fb78d6419aee9d9d83b18410067de4f377e0c1d76abc35de661a5904`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.20613.html` (SHA-256 `9cce600c04fb0cbc5fa3410e2def347ec072fa9161b319934309780745055ecf`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 183

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
