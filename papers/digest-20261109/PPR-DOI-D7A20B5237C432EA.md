---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D7A20B5237C432EA
title: "Meituan-Robotics-0: A Vision-Language-Action Foundation Model for Desktop Manipulation"
authors: ["Meituan Robotics Team", "Caicheng Wang", "Chen Zhao", "Chengpeng Jin", "Duo Xu", "Fengjiao Chen", "Guanglu Wan", "Heqing Yang", "Jia Wang", "Jiacong Zhou", "Jie Hu", "Jiyuan Ru", "Lingfeng Zhang", "Linjiang Huang", "Manyuan Zhang", "Ningchu Liu", "Shijie Zhou", "Si Liu", "Shuo Li", "Tianyi Zhang", "Xi Zhang", "Xin Chen", "Xuezhi Cao", "Xunliang Cai", "Yanbin Zeng", "Yang Yang", "Yang Yi", "Yanli Tan", "Yifu Xu", "Yimeng Jia", "Yuchen Tang", "Yuchen Xie", "Yuxiang Zheng", "Zerwei Chng", "Zilong Huang", "Zipeng Ye", "Ziyuan Qin", "Ziqin Wang"]
year: 2026
doi: "10.48550/arxiv.2611.08577"
doi_type: arxiv-repository-doi
arxiv: "2611.08577v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.08577"
latest_url: "https://arxiv.org/abs/2611.08577"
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
categories: ["cs.RO", "cs.CV"]
primary_category: "cs.RO"
digest_date: 2026-11-09
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "5c0ebeae1b4262e66b164e23a35fb5984aa5877ad2ba0d341d32d142c3d218db"
datacite_json_sha256: "e9090ea3ebdb64ef3c800489c4cea13d81c5033aaf9fc0921438bc5bc08db63c"
arxiv_abs_html_sha256: "dfc9cdebbcf1f176f73c6853f2d7cac960d0e5e512d45dcd3c79e45f2153740c"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Meituan-Robotics-0: A Vision-Language-Action Foundation Model for Desktop Manipulation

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

- `Digest: November 9`; ledger line 266; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: November 9` paper/priority cell (verbatim): **Meituan-Robotics-0: A Vision-Language-Action Foundation Model for Desktop Manipulation** · P1 †
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): MR0 reports 93.6% overall RoboTwin 2.0 success (93.2% Clean, 93.9% Randomized, 50 tasks with 100 episodes per split) and 20.15 average Score with 14.63% SR on RoboDojo, fifth by SR. On Ethernet insertion, CFG-DAgger with Rollback reaches 0.70 success and 0.90 progress score versus 0.60 and 0.67 for RECAP. ([full text](https://arxiv.org/pdf/2611.08577v1))
- `Digest: November 9` relevance and boundary cell (verbatim): The comparison against π0.5 is matched on task demonstrations and the HG-DAgger protocol but not on pretraining corpus, parameters or compute, so the real-robot advantage cannot be attributed to the three-stage recipe. The event-memory claims rest on two qualitative deployments with no success counts, baselines or held-out tasks. ([full text](https://arxiv.org/pdf/2611.08577v1))

Also listed in the November 11 digest (same identity; the note lives in the November 9 collection):

- `Digest: November 11`; ledger line 225; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Meituan-Robotics-0: A Vision-Language-Action Foundation Model for Desktop Manipulation** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior digest; prior search
- `Digest: November 11` finding cell (verbatim): MR0 combines 147 million vision-language samples with 15,060 hours of curated robot trajectories across 12 embodiments, using discrete action-token pre-training, flow-matching mid-training and real-world post-training in sequence. It reports 93.6% success on RoboTwin 2.0, higher average success and progress than pi0.5 across three real-robot tasks under matched HG-DAgger post-training, and 70% success with a 0.90 progress score on Ethernet insertion for CFG-DAgger trained with its Rollback data. ([abstract](https://arxiv.org/abs/2611.08577))
- `Digest: November 11` relevance and boundary cell (verbatim): It is an adjacent system comparator: the staged recipe and the matched HG-DAgger comparison give 9D a data-mixture and post-training baseline, and Rollback is a concrete alternative to value learning for turning corrections into supervision. Abstract-only: the abstract reports no ablation of the data mixture, no seed or trial counts, and no test of whether the human-correction signal is what produces the reported gains. ([abstract](https://arxiv.org/abs/2611.08577))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- RoboTwin 2.0 overall success over 50 tasks and 100 episodes per task in each split. — 93.6% overall (93.2% Clean, 93.9% Randomized) (p. 11): "Meituan-Robotics-0 achieves the highest overall
success rate among the compared methods at 93.6%, with 93.2%
on Clean and 93.9% on Randomized, a difference of 0.7 percentage
points."
- RoboDojo result at about 13.6k hours of embodied training data. — average Score 20.15, SR 14.63%, fifth by average success rate (p. 11): "the history-augmented MR0 achieves an average Score of
20.15 and an SR of 14.63%, ranking fifth by average success rate among the compared VLA models."
- Ethernet insertion, full Rollback dataset, CFG-DAgger vs RECAP from the same checkpoint. — 0.70 SR and 0.90 PS vs 0.60 SR and 0.67 PS (p. 13): "With the full Rollback dataset, CFG-DAgger reaches 0.70 SR and 0.90 PS, compared with 0.60 SR
and 0.67 PS for RECAP."
- Real-robot protocol: trials and matching. — 30 autonomous trials per task, matched initial conditions, same rollout protocol (p. 12): "Each policy is evaluated autonomously for 30 trials per task, with matched initial conditions and the same rollout
protocol within each comparison."
- Successful demonstrations alone do not cover recovery states. — neither SFT policy succeeds on garment folding (p. 13): "Neither SFT policy succeeds
on garment folding, highlighting the limited coverage of failure and recovery states in successful demonstrations alone."

- Boundary (search pipeline): The paper does not establish that the three-stage recipe or the curated mixture causes the reported success: no stage is ablated against a baseline trained on the same data, and pretraining data, model size and compute differ from every baseline. The event-memory claims are two qualitative deployments, not measured success rates. Nothing here estimates per-demonstration value or tests which trajectories should be kept.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.08577v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.08577
- Versioned PDF: https://arxiv.org/pdf/2611.08577v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-13.xml` (SHA-256 `5c0ebeae1b4262e66b164e23a35fb5984aa5877ad2ba0d341d32d142c3d218db`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08577 (captured bytes SHA-256 `e9090ea3ebdb64ef3c800489c4cea13d81c5033aaf9fc0921438bc5bc08db63c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 266 (and 225 in the November 11 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

