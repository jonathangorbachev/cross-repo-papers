---
type: paper
provenance: external-literature
paper_id: PPR-DOI-08CF882D4B13C6BA
title: "ObjectWorld: Scaling Object-Centric World Models with A Large-Scale 3D Full-Object Flow Dataset"
authors: ["Haonan Chen", "Sicheng Isabella Lu", "Haitian Li", "Jiajin Wu", "Hexiang Wei", "Jiawei Zhang", "Xin Fei", "Yiwen Hou", "Chenrui Tie", "Chongkai Gao", "Sheng Wang", "Lin Shao"]
year: 2026
doi: "10.48550/arxiv.2611.11085"
doi_type: arxiv-repository-doi
arxiv: "2611.11085v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11085"
latest_url: "https://arxiv.org/abs/2611.11085"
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
arxiv_api_bytes_sha256: "4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e"
datacite_json_sha256: "d23eb9ab412ef22c150e24de09a341862b1ab49e611e2fbe41530f80511eaff7"
arxiv_abs_html_sha256: "2c9a280f9556d38960855db7c63ec4285d76110ad807ea82c7af2d0ec37cfa7b"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# ObjectWorld: Scaling Object-Centric World Models with A Large-Scale 3D Full-Object Flow Dataset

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

- `Digest: November 10`; ledger line 259; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **ObjectWorld: Scaling Object-Centric World Models with A Large-Scale 3D Full-Object Flow Dataset** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): ObjectWorld introduces 3D full-object flow, an object-centric representation that assigns dense 3D trajectories to points across the complete surface of a target object including occluded regions, and releases a 1210-hour full-object flow dataset combining real-world videos with physical simulations and a quality-controlled annotation pipeline. A world model trained on it takes an image and a task description and predicts dense full-object flow over reconstructed object geometry, and the authors report reliable annotation quality, data-scalable flow prediction, and effective downstream manipulation across novel scenes and robot embodiments. ([abstract](https://arxiv.org/abs/2611.11085))
- `Digest: November 10` relevance and boundary cell (verbatim): For robot-demonstration curation this is a data-scale argument, since an intermediate representation that can be annotated and quality-checked at scale is what makes a world model's supervision a curation target rather than a fixed dataset. Abstract-only: no episode count, flow-error baseline or manipulation success rate is given, and data-scalable prediction is asserted rather than shown with a scaling curve. ([abstract](https://arxiv.org/abs/2611.11085))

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

- Current record page: https://arxiv.org/abs/2611.11085
- Versioned PDF: https://arxiv.org/pdf/2611.11085v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-22.xml` (SHA-256 `4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11085 (captured bytes SHA-256 `d23eb9ab412ef22c150e24de09a341862b1ab49e611e2fbe41530f80511eaff7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 259

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

