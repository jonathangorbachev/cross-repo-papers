---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1AECD5A07DB1E1AF
title: "Off-Policy RL with Online Inference Tuning: My Solution to the CoRL 2026 RoboEval Challenge"
authors: ["Ilia Larchenko"]
year: 2026
doi: "10.48550/arxiv.2611.11464"
doi_type: arxiv-repository-doi
arxiv: "2611.11464v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11464"
latest_url: "https://arxiv.org/abs/2611.11464"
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
categories: ["cs.RO", "cs.CV", "cs.LG"]
primary_category: "cs.RO"
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45"
datacite_json_sha256: "7f3d7e4158d41762aaacebe7b69dd571db2fa874f5760d41ffbaeda1f8a4f055"
arxiv_abs_html_sha256: "4d8764ad32dbeaf6c3a4eb9dcd8dd26029358ac0616d1250b32966c8fbf73783"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Off-Policy RL with Online Inference Tuning: My Solution to the CoRL 2026 RoboEval Challenge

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

- `Digest: November 10`; ledger line 261; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Off-Policy RL with Online Inference Tuning: My Solution to the CoRL 2026 RoboEval Challenge** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): Off-policy RL on a π0.5-based policy that is its own value function took the policy to 0.85 RDS on held-out seeds in about two days on one GPU, and adding scripted full-reward demonstrations plus recovery episodes from its own failures brought the submitted policy to 0.990 RDS on held-out seeds (500 episodes per task) and 0.987 on the official seeds (50 episodes per task, 99.25% success). The residual loss is behavioral and data-caused: 133 of 141 StackTwoBlocks demonstrations never hold the second cube and 96 of 99 PackBox demonstrations miss stages. ([full text](https://arxiv.org/pdf/2611.11464v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This is a concrete case of data a policy cannot find by local exploration: full-reward scripted demonstrations and failure-branched recovery episodes moved a π0.5 policy to near-ceiling RDS, the data classes 9D's robot curation would have to price. It reports no controlled comparison and no real-robot test, so it shows a data recipe can work, not how much each source contributed. ([full text](https://arxiv.org/pdf/2611.11464v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Without any scripted data, the off-policy RL loop reached 0.85 RDS on held-out seeds after about two days of training on one GPU, and was still rising. — 0.85 RDS after about two days on one GPU (p. 9): "In about two days of training
on one GPU it got to 0.85 RDS (Fig. 7). That number comes from the collects, where every episode
explores the inference parameters, so with the best parameters it was probably higher, and it was still
going up."
- The submitted policy reaches 0.990 RDS on held-out seeds (500 episodes per task) and 0.987 RDS with 99.25% success on the official seeds. — 0.990 held-out; 0.987 official with 99.25% success (p. 10): "The submitted policy reaches 0.990 RDS on held-out seeds (Table 4) and 0.987 RDS with 99.25%
success on the official seeds (Table 5)."
- The scripted generators reach the full reward in more than 99.5% of episodes, with RDS 0.997–1.000 on all tasks except PackBox. — more than 99.5% full-reward episodes; RDS 0.997–1.000 except PackBox (p. 8): "They reach the full reward in
more than 99.5% of episodes, with RDS 0.997–1.000 on all tasks except PackBox."
- Recovery data is filtered to full-reward continuations only, about 100 per collect. — about 100 full-reward recoveries per collect (p. 8): "Only continuations that reach the full reward are kept, about 100
per collect."
- The organisers' StackTwoBlocks demonstrations are one-armed: 133 of 141 never hold the second cube, so their stage progress is 0.67, and only one reaches every stage. — 133 of 141 never hold the second cube; stage progress 0.67; one reaches every stage (p. 12): "StackTwoBlocks: one arm, one cube at a time. 133 of 141 demonstrations never hold the second
cube, so their stage progress is 0.67; only one reaches every stage (Fig. 8)."
- Training used one H200 for about the first half of the run and eight B300s for the second half, about 600 GPU-hours in total. — about 600 GPU-hours (p. 9): "The trainer used one H200 for about the first half of the time and eight B300s for the
second half: about 600 GPU-hours."

- Boundary (search pipeline): It is a single-team competition report, not a controlled study: there is no random-data or size-matched baseline, no ablation separating scripted demonstrations from recovery episodes, and no training-seed replication. It establishes that this combined recipe reached 0.99 RDS on this simulated benchmark with about 600 GPU-hours, not that the recipe or the score transfers to real robots or to other tasks.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.11464v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.11464
- Versioned PDF: https://arxiv.org/pdf/2611.11464v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-23.xml` (SHA-256 `ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11464 (captured bytes SHA-256 `7f3d7e4158d41762aaacebe7b69dd571db2fa874f5760d41ffbaeda1f8a4f055`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 261

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

