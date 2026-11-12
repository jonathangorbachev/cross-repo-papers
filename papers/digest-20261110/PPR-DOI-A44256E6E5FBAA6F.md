---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A44256E6E5FBAA6F
title: "The Relative Value of Demonstration Data: Execution Time Limits and Operator Mixtures in Behavior Cloning"
authors: ["Jiaxuan Guo", "Xingyu Ren", "Youran Sun", "Jingxin Yang", "Kejia Zhang", "Haizhao Yang"]
year: 2026
doi: "10.48550/arxiv.2611.11947"
doi_type: arxiv-repository-doi
arxiv: "2611.11947v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11947"
latest_url: "https://arxiv.org/abs/2611.11947"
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
categories: ["cs.RO", "cs.LG"]
primary_category: "cs.RO"
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3"
datacite_json_sha256: "26221d6938b76f2e391b7fc2be1c22424450843be99d2d1465b7aaeca091e830"
arxiv_abs_html_sha256: "9d3c205ac85018fa1e61be9fc72f67101bbdf394ac7c234e0f87a658fb92879e"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# The Relative Value of Demonstration Data: Execution Time Limits and Operator Mixtures in Behavior Cloning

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

- `Digest: November 10`; ledger line 295; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **The Relative Value of Demonstration Data: Execution Time Limits and Operator Mixtures in Behavior Cloning** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): On robomimic's simulated Square, an all-Worse set needed 1.55 times as many demonstrations as an all-Better set for equal success within the 25 s limit, and 1.11 at 100 s, a longer limit that removed 75% [62%, 94%] of ln k(1) by counting late completions. Pooling was non-additive: the half-Better, half-Worse set needed 13% more demonstrations than its additive prediction at 25 s, between 13% and 14% at every limit from 20 to 200 s, and 9% on Can, with the excess surviving a demonstration-uniform sampler. ([full text](https://arxiv.org/pdf/2611.11947v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This is a measured exchange rate and a size-matched, group-level comparator for demonstration curation, and the excess term shows that a mixed pool's value is not the weighted sum of its groups' values - a direct caution for mixture decisions that assume additive value. The evidence is two simulated tasks, four fixed teleoperators and low-dimensional observations, so neither the 1.55 multiple nor the 13% excess transfers to another robot, teleoperator pool or observation space without re-measurement. ([full text](https://arxiv.org/pdf/2611.11947v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The all-Worse multiple on Square fell from 1.55 at the 25 s limit to 1.11 at 100 s, removing three quarters of the log gap, because the longer limit counts late completions. — k(1)=1.55 [1.39, 1.73] at 25 s and 1.11 [1.02, 1.22] at 100 s; 75% [62%, 94%] of ln k(1) removed. (p. 4): "The all-Worse multiple falls from 1.55 [1.39, 1.73] at 25 s to
1.11 [1.02, 1.22] at 100 s, removing 75% [62%, 94%] of ln k(1) (Table D1)."
- On Square, the pooled half-Better, half-Worse set needed more demonstrations than the additive prediction that credits each demonstration with its own group's value. — 13% [6%, 21%] more demonstrations than the additive prediction at 25 s. (p. 5): "At 25 s on Square, the half-Better, half-Worse set needs 13% [6%, 21%]
more demonstrations than its additive prediction."
- On Can the time limit removed much less of the all-Worse gap than on Square. — k(1)=1.88 [1.72, 2.07] at 25 s to 1.61 [1.48, 1.77] at 100 s; 24% [19%, 30%] of ln k(1) removed. (p. 5): "The all-Worse multiple falls from
1.88 [1.72, 2.07] at 25 s to 1.61 [1.48, 1.77] at 100 s, removing 24% [19%, 30%] of ln k(1) (Table D1)."
- The excess was present under a demonstration-uniform sampler, so it is not an artifact of length-proportional sampling that draws the longer Worse demonstrations more often. — Excess 14% [6%, 23%] with the demonstration-uniform sampler and 15% [4%, 28%] with the default sampler at 25 s, in a separate 576-policy experiment. (p. 6): "The excess at 25 s is 14% [6%, 23%] with the demonstration-uniform sampler and 15% [4%, 28%]
with the default sampler in this experiment (Table E2)."
- Because Worse demonstrations take longer to record, replacing Better with Worse teleoperators is cheaper at equal success only if their hourly pay is far lower. — Break-even pay ratio about one third at 25 s: m=k(1)=1.55 Worse demonstrations per Better one, each 1.55 x 1.93 about 3 times the recording time. (p. 7): "Replace at 25 s: one Better demonstration is worth m = k(1) = 1.55 Worse demonstrations,
which take 1.55 × 1.93 ≈ 3 times the recording time, so the ratio is about a third."
- Late completion still costs execution time: at a 100 s limit, all-Worse Square policies delivered fewer successes per unit of execution time than all-Better policies. — 26% [15%, 35%] fewer successes per unit of execution time at N=100 and a 100 s limit. (p. 6): "at N = 100 and a 100 s limit, all-Worse Square
policies achieve 26% [15%, 35%] fewer successes per unit of execution time than all-Better policies"

- Boundary (search pipeline): It does not establish a per-demonstration value score, a causal effect of teleoperator quality, or that the excess would appear for other policy classes beyond the single diffusion replication on Square. The Better/Worse labels are robomimic's group labels, not measured expertise, and the headline break-even pay ratios assume recording time is the only cost. Nothing here tests a VLA or a real robot.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.11947v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.11947
- Versioned PDF: https://arxiv.org/pdf/2611.11947v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-24.xml` (SHA-256 `23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11947 (captured bytes SHA-256 `26221d6938b76f2e391b7fc2be1c22424450843be99d2d1465b7aaeca091e830`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 295

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

