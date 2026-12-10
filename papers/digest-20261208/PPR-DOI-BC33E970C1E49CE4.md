---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BC33E970C1E49CE4
title: "Teaching through Trajectories: Shaping Student Reasoning with On-Policy Distillation"
authors: ["Yayuan Li", "Shimin Chen", "Limeng Qiao", "Guanglu Wan", "Yinghuan Shi"]
year: 2026
doi: "10.48550/arxiv.2612.10449"
doi_type: arxiv-repository-doi
arxiv: "2612.10449v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.10449"
latest_url: "https://arxiv.org/abs/2612.10449"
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
categories: ["cs.LG", "cs.CL", "cs.CV"]
primary_category: "cs.LG"
digest_date: 2026-12-08
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59"
datacite_json_sha256: "87288be3bd19362cd9b066c23c78a316a96621b1e8791896b4e5c4ec647d91af"
arxiv_abs_html_sha256: "7a106e0db22661ebe0a23f8487acd25bab2b1301031d7ecbd1adaf1a03623cad"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Teaching through Trajectories: Shaping Student Reasoning with On-Policy Distillation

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

- `Digest: December 8`; ledger line 229; section: Post-training; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Teaching through Trajectories: Shaping Student Reasoning with On-Policy Distillation** · P3
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Studying trajectory shaping in on-policy distillation (OPD), the authors propose three strategies—Concise prompting, Visual Recall, and disagreement-guided sampling (DGS)—within the RollCraft framework, showing how cue-conditioned rollouts elicit target behaviors for practice and expose errors for corrective supervision without requiring cues at test time. Experiments across text and visual reasoning benchmarks, teachers, and distillation schemes yield consistent average gains in OPD and on-policy self-distillation. ([abstract](https://arxiv.org/abs/2612.10449))
- `Digest: December 8` relevance and boundary cell (verbatim): Useful post-training distillation comparator highlighting how trajectory generation governs where teacher supervision lands during OPD. Abstract-only: omits all student/teacher model names, benchmark names, compute budgets, per-strategy ablations, and numeric accuracy improvements. ([abstract](https://arxiv.org/abs/2612.10449))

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

- Current record page: https://arxiv.org/abs/2612.10449
- Versioned PDF: https://arxiv.org/pdf/2612.10449v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-07.xml` (SHA-256 `6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.10449 (captured bytes SHA-256 `87288be3bd19362cd9b066c23c78a316a96621b1e8791896b4e5c4ec647d91af`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.10449.html` (SHA-256 `7a106e0db22661ebe0a23f8487acd25bab2b1301031d7ecbd1adaf1a03623cad`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 229

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
