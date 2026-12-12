---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3120CB8D8B3BAC80
title: "Learning in Dreams, Winning in Reality: A Continuous Dyna Loop for a Ten-Hero MOBA"
authors: ["Jordy Kieto"]
year: 2026
doi: "10.48550/arxiv.2610.08033"
doi_type: arxiv-repository-doi
arxiv: "2610.08033v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.08033"
latest_url: "https://arxiv.org/abs/2610.08033"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "ee594e12483822fb31ead0f2a78bb9848cd39069e346688d91a8c94c8f15912b"
datacite_json_sha256: "391ee4ec22654a2bb60140422e5d02160351ad01013f3488da536dbb7f8e20a8"
arxiv_abs_html_sha256: "cd9d1b6a4392e46496a13169bf22bda900807ecc56ee40ca4f75fa207f080050"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Learning in Dreams, Winning in Reality: A Continuous Dyna Loop for a Ten-Hero MOBA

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

- `Digest: October 7`; ledger line 388; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **Learning in Dreams, Winning in Reality: A Continuous Dyna Loop for a Ten-Hero MOBA** · P2
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Trains a structured multi-agent world model of a complete ten-hero MOBA (206 units, games up to 6,000 ticks) and, in a continuous asynchronous Dyna loop where the real game provides no gradient but its games become world-model training data plus an online selection signal, reports the policy wins 70.2% of real games as radiant (421 of 600; 95% CI 66.4-73.7) on seeds never used for any decision, up from 0% for dream training alone and 33.7% before the loop. The authors report four findings, including that model exploitation is invisible from inside the dream (every unanchored run collapsed while no in-dream metric tracked it), that a corpus-accurate world model is badly wrong on the policy's own games and repairing it there is worth +9.2 points of real win rate with the policy recipe held fixed, and that the policy inherits its world model's fidelity profile mechanic by mechanic. ([abstract](https://arxiv.org/abs/2610.08033))
- `Digest: October 7` relevance and boundary cell (verbatim): A closed-loop test of judging world models from the outside rather than by in-dream metrics, informing the 9D world-model thread on drift, model exploitation, and fidelity transfer from dream to reality. Abstract-only: no seed counts, evaluation-protocol details, or matched-compute comparisons are given, and the MOBA setting does not by itself establish transfer to robot or latent world-model programs. ([abstract](https://arxiv.org/abs/2610.08033))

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

- Current record page: https://arxiv.org/abs/2610.08033
- Versioned PDF: https://arxiv.org/pdf/2610.08033v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-07.xml` (SHA-256 `ee594e12483822fb31ead0f2a78bb9848cd39069e346688d91a8c94c8f15912b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.08033 (captured bytes SHA-256 `391ee4ec22654a2bb60140422e5d02160351ad01013f3488da536dbb7f8e20a8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 388

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

