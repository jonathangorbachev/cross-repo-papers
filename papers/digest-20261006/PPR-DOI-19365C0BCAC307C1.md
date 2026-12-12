---
type: paper
provenance: external-literature
paper_id: PPR-DOI-19365C0BCAC307C1
title: "Encoded but Not in Control: Revealing the Grounding Gap in Vision-Language Robot Policies"
authors: ["Shaohan Jiang", "Jiahang Cao", "Qiduo He", "Fengting Deng", "Kun Wu", "Jingkai Sun", "Jiaxu Wang", "Qiang Zhang", "Qihao Zheng", "Chunfeng Song", "Ping Luo", "Andrew F. Luo"]
year: 2026
doi: "10.48550/arxiv.2610.06235"
doi_type: arxiv-repository-doi
arxiv: "2610.06235v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.06235"
latest_url: "https://arxiv.org/abs/2610.06235"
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
digest_date: October 6
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "4e1dae2265b5044fd2c00bb0c98357fdda84cc72af98909dc4a42ae5f2af1900"
datacite_json_sha256: "518884ee136ee338d1b6a87d73d000422313358726cc3508d79c1baec417a443"
arxiv_abs_html_sha256: "86541d5b74733feada1351f400a7e0a15addf178dd45bdab8b07191164419056"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# Encoded but Not in Control: Revealing the Grounding Gap in Vision-Language Robot Policies

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label.
> The paper text, tables, figures, methods and results have **not** been audited for this note. The digest row is
> user-supplied triage by the digest author, not evidence and not a quotation from the paper. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- Digest date: October 6; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by digest author
- Digest title: Encoded but Not in Control: Revealing the Grounding Gap in Vision-Language Robot Policies
- Digest status/evidence cell: New; v1; targeted full text
- Digest finding: Across four robot policies, scene-preserving valid target changes mostly leave execution directed at the original target, despite near-ceiling target decoding in the two probed VLA policies. [Paper](https://arxiv.org/html/2610.06235v1) Real-world requested-target pickup is 5.8% for pi0.5 and 3.3% for GR00T N1.7, versus 74.2% and 90.8% for the no-longer-requested original target. [Paper](https://arxiv.org/html/2610.06235v1)
- Digest relevance and boundary: This directly separates encoded instruction identity and action sensitivity from successful semantic control, making fixed-scene alternative targets a strong audit for robot-data utility. [Paper](https://arxiv.org/html/2610.06235v1) Attention contributions, UMAP, and semi-NMF are diagnostic rather than causal explanations; the small 60-condition simulation and 36-condition real-world representation sets do not establish held-out-scene generalization or identify a training-data remedy. [Paper](https://arxiv.org/html/2610.06235v1)

The digest's finding and boundary cells are frozen user-supplied triage, reproduced for provenance. They are not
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

- Current record page: https://arxiv.org/abs/2610.06235
- Versioned PDF: https://arxiv.org/pdf/2610.06235v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-05.xml` (SHA-256 `4e1dae2265b5044fd2c00bb0c98357fdda84cc72af98909dc4a42ae5f2af1900`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.06235 (captured bytes SHA-256 `518884ee136ee338d1b6a87d73d000422313358726cc3508d79c1baec417a443`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 133

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

