---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F4618545CCFC95C5
title: "STABLE: A Continual Learning Optimizer with Adaptive Drift Control"
authors: ["Xiaoyan Li", "Lanpei Li", "Massimo Coppola", "Vincenzo Lomonaco", "Antonio Carta"]
year: 2026
doi: "10.48550/arxiv.2611.10655"
doi_type: arxiv-repository-doi
arxiv: "2611.10655v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.10655"
latest_url: "https://arxiv.org/abs/2611.10655"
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
categories: ["cs.LG", "cs.AI", "cs.CV"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "c3e8bcd4430039cdd36f2f35267f2bb4f776163b0004d53f8b03d94297d3f41a"
datacite_json_sha256: "4191e7d7702aa2f9f8e9b625ef7c3e3af73447425439365861ce16488041665f"
arxiv_abs_html_sha256: "91011482e2ae25dbe8a44902522e6046bdec23a83c63a7a5b313b0c598495fa9"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# STABLE: A Continual Learning Optimizer with Adaptive Drift Control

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

- `Digest: November 10`; ledger line 174; section: CELL and 9D memory architecture; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **STABLE: A Continual Learning Optimizer with Adaptive Drift Control** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The authors argue that catastrophic forgetting is a consequence of unstable learning dynamics and propose STABLE, a primal-dual optimizer that enforces a drift budget by increasing the dual variable when the budget is violated and decreasing it otherwise. They prove for distance-based classifiers that bounded parameter drift guarantees bounded margin erosion under a local score-stability condition, and report that vanilla PEFT baselines trained with STABLE match or outperform specialized continual-learning methods on long-horizon unimodal and CLIP-based multimodal streams while preserving zero-shot transfer. ([abstract](https://arxiv.org/abs/2611.10655))
- `Digest: November 10` relevance and boundary cell (verbatim): A drift budget with a stability proof is a usable control knob for write magnitude, separating how far an update may move parameters from how much margin it may erode, which is the destructive-write risk a CELL-style store must bound. Abstract-only: no forgetting metric, stream length, model size or margin value is reported, and matching specialized methods on the tested streams is not evidence that the drift budget predicts retention for a particular learner. ([abstract](https://arxiv.org/abs/2611.10655))

Also listed in the November 11 digest (same identity; the note lives in the November 10 collection):

- `Digest: November 11`; ledger line 183; section: CELL and 9D memory architecture; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **STABLE: A Continual Learning Optimizer with Adaptive Drift Control** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior digest; prior search
- `Digest: November 11` finding cell (verbatim): The paper proves that for distance-based classifiers bounded parameter drift guarantees bounded margin erosion under a local score-stability condition, and builds STABLE, a primal-dual optimizer that enforces a drift budget by raising the dual variable when the budget is violated and decreasing it otherwise. On long-horizon unimodal streams and CLIP-based multimodal streams, vanilla parameter-efficient baselines trained with STABLE match or outperform specialized continual learning methods, and in the multimodal setting STABLE preserves zero-shot transfer. ([abstract](https://arxiv.org/abs/2611.10655))
- `Digest: November 11` relevance and boundary cell (verbatim): It is adjacent for 9D's consolidation interest: it argues forgetting is a consequence of unstable learning dynamics that can be handled at the optimizer level rather than by replay, which is a competing account to replay-based sculpting. Abstract-only: the abstract reports no forgetting or accuracy values, no number of task streams and no comparison against a replay baseline at matched compute. ([abstract](https://arxiv.org/abs/2611.10655))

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

- Current record page: https://arxiv.org/abs/2611.10655
- Versioned PDF: https://arxiv.org/pdf/2611.10655v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-20.xml` (SHA-256 `c3e8bcd4430039cdd36f2f35267f2bb4f776163b0004d53f8b03d94297d3f41a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10655 (captured bytes SHA-256 `4191e7d7702aa2f9f8e9b625ef7c3e3af73447425439365861ce16488041665f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 174 (and 183 in the November 11 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

