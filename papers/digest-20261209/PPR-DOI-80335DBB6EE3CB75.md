---
type: paper
provenance: external-literature
paper_id: PPR-DOI-80335DBB6EE3CB75
title: "Task Vector Reuse Along Pre-Training Trajectories: Predicting and Accelerating Post-Training Evaluation"
authors: ["Haoran Que", "Kai-Xuan Ding", "Cheng Li", "Xiaoqiang Xia", "Yantao Du", "Ge Zhang", "Ke Shen", "Shen Yan", "Wei Ye", "Shikun Zhang", "Y. Chai"]
year: 2026
doi: "10.48550/arxiv.2612.11879"
doi_type: arxiv-repository-doi
arxiv: "2612.11879v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11879"
latest_url: "https://arxiv.org/abs/2612.11879"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-09
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a"
datacite_json_sha256: "115b76fee6f542ab9a0df52ecd79c4dbaeff75e690d63d6098a0e652d79d7548"
arxiv_abs_html_sha256: "a80b57a63e705b6336f53423892bb951f70c422b3cffa1aef665e01d8af3ad23"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Task Vector Reuse Along Pre-Training Trajectories: Predicting and Accelerating Post-Training Evaluation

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

- `Digest: December 9`; ledger line 198; section: Mechanistic interpretability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: December 9` paper/priority cell (verbatim): **Task Vector Reuse Along Pre-Training Trajectories: Predicting and Accelerating Post-Training Evaluation** · P2 †
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Across four 2.5B pre-training trajectories (S1–S4), the authors report that directly transferring an anchor checkpoint's SFT task vector enables downstream capabilities, though the absolute evaluation difference from SFT-then-Eval grows with anchor–target step distance (mean Pearson correlation 0.14 in S1, 0.63 in S2, 0.20 in S3, and 0.58 in S4) while checkpoint ranking consistency improves for later anchors (r = 0.32, 0.71, 0.14, and 0.87). Warm-starting continued SFT from a transferred task vector across nine anchor–target pairs in S1 matches or exceeds SFT-then-Eval using an average of 22% of the full target SFT step budget and raises ranking consistency from 0.39 to 0.43 over direct transfer, while PCA-guided task vector correction achieves the lowest mean absolute difference in overall scores among five compared methods. ([full text](https://arxiv.org/pdf/2612.11879v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Offers a mid/post-training evaluation shortcut showing that task vectors are nearly orthogonal to pre-training updates and cluster later in training, so late-anchor transfer or warm-start SFT (22% average step budget) can screen checkpoints when full SFT-then-Eval is prohibitive. Boundary: evaluated only on 2.5B models (with 100-instance code subsets in S1–S2 and a broader general suite in S3–S4), warm-start SFT restricted to nine pairs in S1, correlational weight-space links, and omitted pages (12–22) withholding detailed PCA-correction and continued-SFT results. ([full text](https://arxiv.org/pdf/2612.11879v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Absolute evaluation difference between direct task vector transfer and SFT-then-Eval positively correlates with anchor–target step distance across all four settings — Mean Pearson r = 0.14 (S1), 0.63 (S2), 0.20 (S3), 0.58 (S4) (p. 6): "The mean correlations are positive across all four settings: 0.14 for S1, 0.63 for S2, 0.20 for S3, and 0.58 for S4."
- Task vector cosine similarity negatively correlates with absolute evaluation difference across anchor–target pairs — Mean Pearson r = -0.589, Spearman rho = -0.525 (p. 9): "The mean Pearson and Spearman correlations are -0.589 and -0.525, respectively, indicating that higher task vector similarity is generally associated with a smaller evaluation difference."
- Warm-starting continued SFT from transferred task vectors matches or exceeds SFT-then-Eval with reduced step budget in S1 — 22% average full SFT step budget across 9 S1 pairs (p. 3): "Across nine anchor–target pairs in the code setting, the first evaluated checkpoints that match or exceed the SFT-then-Eval reference use an average of 22% of the full target SFT step budget."
- Continued SFT improves checkpoint ranking consistency over direct task vector transfer — 0.39 to 0.43 ranking consistency (p. 1): "It also improves checkpoint ranking consistency from 0.39 to 0.43 compared with direct task vector transfer."

- Boundary (search pipeline): Pages 12–22 (containing detailed quantitative tables for PCA-guided correction and continued SFT) are omitted from the provided excerpt, leaving full per-method correction margins unverified from visible text. Only 2.5B models are tested; code evaluation uses fixed 100-instance subsets; warm-start SFT (9 pairs, anchors 10,000–12,000) and logit-space analyses are restricted to S1; SFT runs are single-seed per checkpoint without training variance controls; and geometric explanations are correlational.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11879v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11879
- Versioned PDF: https://arxiv.org/pdf/2612.11879v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-01.xml` (SHA-256 `58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11879 (captured bytes SHA-256 `115b76fee6f542ab9a0df52ecd79c4dbaeff75e690d63d6098a0e652d79d7548`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.11879.html` (SHA-256 `a80b57a63e705b6336f53423892bb951f70c422b3cffa1aef665e01d8af3ad23`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 198

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
