---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6B53F3D012DED4F5
title: "BAT-WAM: Bridging Action and Touch in World-Action Models for Dexterous Hands"
authors: ["Dong Fang", "Feixuan Huang", "Yuanxin Zhong", "Yuxiang Gao", "Qi Song", "Yunlong Wang", "Xiaosong Jia", "Yu-Gang Jiang"]
year: 2026
doi: "10.48550/arxiv.2611.10967"
doi_type: arxiv-repository-doi
arxiv: "2611.10967v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10967"
latest_url: "https://arxiv.org/abs/2611.10967"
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
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed"
datacite_json_sha256: "7bc671890d61bbed3a1ee3ad47fe5526f005784e4598e73e00d9ed930d76cfad"
arxiv_abs_html_sha256: "918c4279b05c75c533f62ea9cc6bfad5817f8ce0be5649aa5dc7bbf68cb5729a"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# BAT-WAM: Bridging Action and Touch in World-Action Models for Dexterous Hands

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

- `Digest: November 10`; ledger line 258; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **BAT-WAM: Bridging Action and Touch in World-Action Models for Dexterous Hands** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): BAT-WAM learns separate codebooks and decoders for the tactile and action streams and connects them with an RGB-conditioned continuous latent bridge for bidirectional learning, using visual information as continuous context. Under the HTBench protocol it reduces tactile-reconstruction RMSE by 34.73% under fully masked and 38.84% under partially masked conditions relative to an image-conditioned HandTouch checkpoint, reduces mean RMSE by 85.56% for future tactile prediction relative to OpenWAM with HandTouch, and outperforms related world-action baselines in real-robot dexterous manipulation. ([abstract](https://arxiv.org/abs/2611.10967))
- `Digest: November 10` relevance and boundary cell (verbatim): It is a multimodal-imputation template for a world-action model in which a missing modality is reconstructed through a learned bridge rather than dropped, which is the same problem an action-conditioned consequence memory faces when a state channel is unobserved. Abstract-only: benchmark sizes, the robot platform and the number of trials are not given, gains are relative to named checkpoints rather than a matched-parameter control, and reconstruction error does not establish task-relevant use of the recovered touch signal. ([abstract](https://arxiv.org/abs/2611.10967))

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

- Current record page: https://arxiv.org/abs/2611.10967
- Versioned PDF: https://arxiv.org/pdf/2611.10967v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-21.xml` (SHA-256 `36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10967 (captured bytes SHA-256 `7bc671890d61bbed3a1ee3ad47fe5526f005784e4598e73e00d9ed930d76cfad`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 258

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

