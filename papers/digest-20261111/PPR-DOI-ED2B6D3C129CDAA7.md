---
type: paper
provenance: external-literature
paper_id: PPR-DOI-ED2B6D3C129CDAA7
title: "TRUER: Test-Time Reward Correction Using an Error-Aware Rectifier for Reinforcement Learning"
authors: ["Mingxiang Shen", "Jinhao Li", "Jiaming Xu", "Yibo Han", "Guohao Dai", "Yijia Zhang", "Ningyi Xu"]
year: 2026
doi: "10.48550/arxiv.2611.13714"
doi_type: arxiv-repository-doi
arxiv: "2611.13714v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13714"
latest_url: "https://arxiv.org/abs/2611.13714"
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
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5"
datacite_json_sha256: "1cf26f18d59d441955497143eae6851036b23c7245a77e4ad28a80d3a6826372"
arxiv_abs_html_sha256: "c0bb94627323f41027efa49bb6e512b12b5ad59ebb3309686a8e44bcaa687ad6"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# TRUER: Test-Time Reward Correction Using an Error-Aware Rectifier for Reinforcement Learning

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

- `Digest: November 11`; ledger line 356; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **TRUER: Test-Time Reward Correction Using an Error-Aware Rectifier for Reinforcement Learning** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): TRUER improves reward accuracy and final Pass@1 over naive TTRL in all nine configurations, e.g. with a Qwen3-4B rectifier reward accuracy rises from 95.53% to 96.36% on Qwen2.5-Math-1.5B/MATH500 and from 74.84% to 89.22% on Qwen3-1.7B/AMC23, and over three seeds the AMC23 Pass@1 gain averages 4.64 points. The majority-vote reward is an imperfect proxy: on MATH500 its audit ends at 94.21% reward accuracy, below its initial 94.67%, with 82% of residual errors being false positives. ([full text](https://arxiv.org/pdf/2611.13714v1))
- `Digest: November 11` relevance and boundary cell (verbatim): For 9D this is a controlled demonstration that a proxy reward (majority consensus) can be corrected by a rectifier trained on a disjoint labeled source, with the correction shown to change policy learning rather than only label accuracy. It does not establish that the rectifier transfers beyond math answers with verifiable formats, and its intervals exclude training-seed and checkpoint-selection uncertainty. ([full text](https://arxiv.org/pdf/2611.13714v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- A training audit finds reward accuracy does not improve with continued majority-vote TTRL and that false positives dominate the residual errors — MATH500 audit, Qwen2.5-Math-1.5B: reward accuracy ends at 94.21% vs 94.67% initially; false positives are 82% of errors in the final 15-update window (p. 4): "Across consecutive 15-update windows, accuracy fluctuates and ends at 94.21%, below the initial 94.67%. Meanwhile, false positives dominate reward errors in every window, accounting for 82% in the final window (Figure 2(b))."
- TRUER improves both reward accuracy and final Pass@1 over naive TTRL in every reported configuration — all nine configurations of Table 2; gap to Oracle (ground-truth-reward GRPO) narrowed in each (p. 7): "Across all nine configurations in Table 2, TRUER improves reward accuracy and final Pass@1 over naive TTRL, narrowing the Pass@1 gap to the Oracle reference trained with ground-truth rewards."
- Reward accuracy rises on the two cited configurations while the TTRL-Oracle gap only partly closes — Qwen2.5-Math-1.5B/MATH500 95.53% to 96.36%, 67.6% of gap closed; Qwen3-1.7B/AMC23 74.84% to 89.22%, 38.5% closed (p. 7): "For example, using a Qwen3-4B rectifier, Qwen2.5-Math-1.5B on MATH500 improves reward accuracy from 95.53% to 96.36% and closes 67.6% of the TTRL–Oracle gap; Qwen3-1.7B on AMC23 improves reward accuracy from 74.84% to 89.22% and closes 38.5% of the gap."
- On identical saved responses the rectifier removes most false-positive rewards — total reward errors 5,100 to 3,365 on 92,160 responses; 73.1% fewer false positives, with false negatives increasing (p. 7): "As Figure 3(a) shows, total reward errors fall from 5,100 to 3,365, with 73.1% fewer false positives, although false negatives increase."
- The correction keeps most correct positive rewards and most advantage-bearing groups — 97.9% of correct-positive reward count retained (including rank2 recoveries); 82.3% of active training groups retained relative to majority voting (p. 7): "TRUER retains 97.9% of the correct-positive reward count, including correct rewards recovered through rank2, and 82.3% of active training groups relative to majority voting."
- The gain replicates across three independently trained seeds on AMC23 — Pass@1 gain 3.28, 5.78 and 4.84 points for seeds 42, 43 and 44; 4.64 points on average (p. 12): "TRUER improves Pass@1 over the independently trained naive TTRL run with the same seed by 3.28, 5.78, and 4.84 percentage points, respectively (4.64 points on average)."

- Boundary (search pipeline): Does not establish that reward correction generalizes to open-ended tasks, where correctness has no comparable answer-equivalence check; the authors name this as future work. It also does not establish that the rectifier score is calibrated, that the deployment selection gains are not selected on the target set, or that the gains exceed seed variance outside the three-seed AMC23 run.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13714v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13714
- Versioned PDF: https://arxiv.org/pdf/2611.13714v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-29.xml` (SHA-256 `15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13714 (captured bytes SHA-256 `1cf26f18d59d441955497143eae6851036b23c7245a77e4ad28a80d3a6826372`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 356

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

