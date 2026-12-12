---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F6E18AB76B52CD06
title: "Reperesentation Geometry Matters for Planning with JEPA World Models"
authors: ["Jiaming Hu", "Yan Zheng", "Shi Bo", "Tian Wang", "Florian Dubost", "Alejandro Mottini", "Junze Liu", "Arvind Srinivasan", "Kai Zhong", "Kun Qian", "Sharon Gao", "Qingjun Cui"]
year: 2026
doi: "10.48550/arxiv.2608.16287"
doi_type: arxiv-repository-doi
arxiv: "2608.16287v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2608.16287"
latest_url: "https://arxiv.org/abs/2608.16287"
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
digest_date: October 7
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "5ab77234e4e6c886faa6e4fb1fd2d7f9de2434cc22b9d48e9eabe73cb666acd4"
datacite_json_sha256: "1057e58d679fecfdc7a4f9e8e544dde7d9b427569ce488b77cb2423aafd3d47c"
arxiv_abs_html_sha256: "25a8f908ba1d4c8b713635fc42873dd84015c58c083d92eb4c00a7fd2adfe92f"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Reperesentation Geometry Matters for Planning with JEPA World Models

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

- `Digest: October 7`; ledger line 342; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Reperesentation Geometry Matters for Planning with JEPA World Models** · P1 †
- `Digest: October 7` status/evidence cell (verbatim): Revision; v3; targeted full text
- `Digest: October 7` finding cell (verbatim): SCALE reports improving planning success over LeWM on every pooled task-solver average (10/10), with iCEM gains of 4.4, 2.6, 6.5, 10.2, 2.5 percentage points, by correlating sampled latent distances with standardized task-state distances (approximately 13% extra training time, no planning-time cost). Its Aux control leaves state highly decodable yet keeps latent-state rank alignment near LeWM (Aux .18/.17/.03 vs SCALE .77/.53/.56 on Push-T/Reacher/Cube), supporting that decodability does not imply planning-relevant geometry. ([full text](https://arxiv.org/pdf/2608.16287v3))
- `Digest: October 7` relevance and boundary cell (verbatim): Direct comparator for JEPA/HFN world-model audits: it separates decodability from metric influence using matched planning budgets, two independent training runs and an explicit mechanism control. Simulation-only, needs privileged state at training, and DINO-WM still leads on Two-Room and PointMaze, so real-robot benefit is not established. ([full text](https://arxiv.org/pdf/2608.16287v3))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- SCALE reports improving planning success over LeWM on every pooled task-solver average. — 10/10 pooled; iCEM gains 4.4, 2.6, 6.5, 10.2, 2.5 pts; CEM gains 2.4, 0.3, 3.2, 11.7, 1.4 pts (p. 6): "SCALE improves LeWM on every pooled task–solver average (10/10)."
- Held-out latent-task-state distance alignment is stronger for DINO-WM than LeWM on four of five tasks. — Spearman rhoS LeWM .13/.18/.00/.41/.52 vs DINO-WM .70/.46/.46/.85/.50 (Push-T/Reacher/Cube/Two-Room/PointMaze) (p. 4): "Table 1 shows higher distance alignment for DINO-WM on four tasks and similar alignment on
PointMaze."
- Proposition 4.1: exact linear decodability of task state does not imply that state differences influence the planning cost. — constructive counterexample: exact decoder with Pearson correlation arbitrarily close to 0 (p. 5): "q is decodable from z

⇏

q strongly affects C(z, zg ) on average."
- Aux state-regression control with identical supervision improves most pooled averages but trails SCALE. — Aux: 7/10 improved, 1 tie, lower on both PointMaze averages; trails SCALE on 4 of 5 tasks within each solver (p. 7): "Aux improves seven of ten pooled task–
solver averages, ties LeWM once, and is lower on both PointMaze averages."
- Held-out rank alignment (Spearman) rises sharply for SCALE but not for Aux. — SCALE .77/.53/.56/.77/.80 vs LeWM .13/.18/.00/.41/.52 and Aux .18/.17/.03/.41/.52 (p. 18): "SCALE substantially increases latent–state rank alignment over LeWM on every task. Aux, in
contrast, leaves the alignment essentially unchanged despite making task state highly recoverable
from the full embedding."
- Planning-cost mismatch with the reference: DINO-WM is far more expensive at the largest matched planning budget. — DINO-WM approximately 75x LeWM planning time; SCALE adds approximately 13% training time per iteration, Aux approximately 4% (p. 2): "In our implementation, DINO-WM requires approximately 75× the planning time of LeWM at the largest matched planning budget (Appendix C.3)."

- Boundary (search pipeline): Does not establish real-world or robot-policy transfer (all tasks are simulated and the regularizer needs privileged simulator state at training time), nor causal necessity of distance calibration as the mechanism (diagnostics are correlational and DINO-WM's navigation advantage persists). It also leaves robustness of the correlation weight and state-selection choices to single-run sensitivity tables.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2608.16287v3` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2608.16287
- Versioned PDF: https://arxiv.org/pdf/2608.16287v3
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-01.xml` (SHA-256 `5ab77234e4e6c886faa6e4fb1fd2d7f9de2434cc22b9d48e9eabe73cb666acd4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.16287 (captured bytes SHA-256 `1057e58d679fecfdc7a4f9e8e544dde7d9b427569ce488b77cb2423aafd3d47c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 342

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

