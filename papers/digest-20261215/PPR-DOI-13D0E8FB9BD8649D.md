---
type: paper
provenance: external-literature
paper_id: PPR-DOI-13D0E8FB9BD8649D
title: "Future Policy Approximation for Offline Reinforcement Learning in LLM Reasoning"
authors: ["Minjae Oh", "Yunho Choi", "Dongmin Choi", "Yohan Jo"]
year: 2025
doi: "10.48550/arxiv.2509.19893"
doi_type: arxiv-repository-doi
arxiv: "2509.19893v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2509.19893"
latest_url: "https://arxiv.org/abs/2509.19893"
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
digest_listing_type: Revision
digest_version_cell: v4
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "897953a7a7d2cfb52b0f1d2ef0e798e5631f466a5df63883a007131152484139"
datacite_json_sha256: "62975647b311d1d59ee89d1ed1c02c35db920a182ccd49204b2a0ae9fe377a77"
arxiv_abs_html_sha256: "f880c5e6df83b4966a2ff3b22394c129a220c4493632591c9d036de60d2eaf19"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Future Policy Approximation for Offline Reinforcement Learning in LLM Reasoning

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

- `Digest: December 15`; ledger line 176; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Future Policy Approximation for Offline Reinforcement Learning in LLM Reasoning** · P2
- `Digest: December 15` status/evidence cell (verbatim): Revision; v4; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Introduces Future Policy Approximation (FPA), an offline policy-gradient method that counters gradient entanglement on long-horizon reasoning trajectories by reweighting gradients using a logit-space-extrapolated estimate of the future policy rather than the current policy. Across three models, seven mathematical reasoning benchmarks, and three code-generation benchmarks, FPA outperforms DPO, RPO, KTO, and vanilla offline RL while matching GRPO and DAPO accuracy at a fraction of the GPU hours. ([abstract](https://arxiv.org/abs/2509.19893))
- `Digest: December 15` relevance and boundary cell (verbatim): Addresses gradient entanglement across shared tokens in correct and incorrect reasoning rollouts, offering a cheaper offline alternative to online RLVR in post-training. Abstract-only: reports no concrete accuracy numbers, GPU-hour counts, model names or sizes, benchmark names, seeds, or sensitivity to logit-space extrapolation hyperparameters. ([abstract](https://arxiv.org/abs/2509.19893))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2509.19893
- Versioned PDF: https://arxiv.org/pdf/2509.19893v4
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-00.xml` (SHA-256 `897953a7a7d2cfb52b0f1d2ef0e798e5631f466a5df63883a007131152484139`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2509.19893 (captured bytes SHA-256 `62975647b311d1d59ee89d1ed1c02c35db920a182ccd49204b2a0ae9fe377a77`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2509.19893.html` (SHA-256 `f880c5e6df83b4966a2ff3b22394c129a220c4493632591c9d036de60d2eaf19`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 176

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
