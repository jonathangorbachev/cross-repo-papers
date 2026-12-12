---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FEEBF7FDF3191462
title: "TMT: Runtime Backdoor Detection for Vision-Language-Action Policies on Unseen Tasks"
authors: ["Zirun Zhou", "Jingfeng Zhang", "HaoChuan Xu", "Xizhe Zhang", "Elliott Wen", "Jing Sun", "Hong Jia"]
year: 2026
doi: "10.48550/arxiv.2610.09462"
doi_type: arxiv-repository-doi
arxiv: "2610.09462v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09462"
latest_url: "https://arxiv.org/abs/2610.09462"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ac1af7c563111da866add2651f1c7177d97f8e43111bd1417c071676787fa8c3"
datacite_json_sha256: "3366b3c3011c0d2c7bd4791d62b681b1159b287e4624de8f71d811807aa41a7a"
arxiv_abs_html_sha256: "5f29901ca336caf84201274635b544b00ded3d5070af6af0366d33bbb6ff2047"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# TMT: Runtime Backdoor Detection for Vision-Language-Action Policies on Unseen Tasks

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

- `Digest: October 7–8`; ledger line 538; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7–8` paper/priority cell (verbatim): **TMT: Runtime Backdoor Detection for Vision-Language-Action Policies on Unseen Tasks** · P2 †
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: October 7–8` finding cell (verbatim): On LIBERO-10 tasks unseen during fitting, TMT reaches TDR 100%/83.43%/73.6% at observed FRR 0.57%/8.57%/0% for BadVLA/GoBA/DropVLA, while the token-manifold branch falls to 0.57% TDR on unseen GoBA and the latent-transition branch retains 83.43%. ([full text](https://arxiv.org/pdf/2610.09462v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): This is a runtime safety monitor whose internal-representation signals separate trigger-induced from benign behavior on held-out tasks, which is the kind of causal-use test 9D wants for robot policies. However the ranking rests on small real-world samples and one fitted detector per attack, and transfer to new attack mechanisms is untested. ([full text](https://arxiv.org/pdf/2610.09462v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- On tasks unseen during detector fitting, TMT attains the highest or joint-highest trigger detection rate under each of the three attacks, with reported false-rejection rates. — 100% / 83.43% / 73.6% TDR; FRR 0.57% / 8.57% / 0% (p. 2): "the post-hoc comparison, TMT achieves the highest or joint-highest trigger detection rates (TDRs)
of 100%, 83.43%, and 73.6%, respectively, with observed false-rejection rates (FRRs) of 0.57%,
8.57%, and 0%."
- Branch ablation on unseen tasks: the token-manifold branch's detection collapses while the latent-transition branch retains coverage. — 0.57% vs 83.43% TDR (unseen GoBA) (p. 14): "On unseen tasks, the token manifold branch’s TDR decreases to 0.57%, whereas the latent
transition branch retains 83.43% TDR."
- Real-world GoBA detection with π0.5 on a WidowX arm: TMT detects all malicious rollouts with no benign rejections. — AUC 100%, FRR 0% (p. 9): "Table 2 shows that TMT achieves an AUC of 100%
and detects all evaluated malicious rollouts without rejecting any benign rollout."
- Self-distillation purification raises original-task success under triggered inputs toward the benign level with a small benign-input change. — 92.2–95.5% triggered-input success; benign change ≤2.2% (p. 2): "triggered inputs increase to 92.2–95.5%, while benign-input success rates
change by at most 2.2%."
- Real-world protocol: the detector is fitted on benign rollouts from two randomly selected tasks and evaluated on the other two. — 30 rollouts per evaluation task (p. 9): "train the detector using benign rollouts from two randomly selected tasks and evaluate benign and
GoBA-triggered rollouts on the other two tasks, with 30 rollouts per evaluation task."

- Boundary (search pipeline): Does not establish detection for attack mechanisms unseen at fitting time, and does not report a deployment operating point, intervention cost, or a separately collected benign calibration set; the purification is preliminary and its benign-success cost is only the reported LIBERO numbers.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.09462v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.09462
- Versioned PDF: https://arxiv.org/pdf/2610.09462v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-14.xml` (SHA-256 `ac1af7c563111da866add2651f1c7177d97f8e43111bd1417c071676787fa8c3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09462 (captured bytes SHA-256 `3366b3c3011c0d2c7bd4791d62b681b1159b287e4624de8f71d811807aa41a7a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 538

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

