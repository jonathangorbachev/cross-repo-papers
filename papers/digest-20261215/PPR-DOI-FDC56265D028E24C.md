---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FDC56265D028E24C
title: "Train the Model, Not the Reader: Decodability Supervision for Verifiable Activation Explanations"
authors: ["Hiskias Dingeto"]
year: 2026
doi: "10.48550/arxiv.2607.20379"
doi_type: arxiv-repository-doi
arxiv: "2607.20379v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2607.20379"
latest_url: "https://arxiv.org/abs/2607.20379"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
digest_date: 2026-12-15
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "d5c9d56e7606c599d2e79e3ea725ff125b71009e1e81a258099617088ff1096e"
datacite_json_sha256: "10c80424d9fc2a166e5deaebbe55e907ddd2f445e53d78fa98089084bffd3686"
arxiv_abs_html_sha256: "8bf1a8cc290c7d97d2fc748217f7663918f9bb63d249a8431b536e4faa8743d0"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Train the Model, Not the Reader: Decodability Supervision for Verifiable Activation Explanations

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

- `Digest: December 15`; ledger line 196; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Train the Model, Not the Reader: Decodability Supervision for Verifiable Activation Explanations** · P1
- `Digest: December 15` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): On a Qwen-2.5-7B activation verbalizer, only ~2% (lower bound) of specific claims affect reconstruction and synthetic training induces co-adapted private codes; co-training linear heads via RECAP eliminates these codes at a +0.001-nat cost while enabling two audit protocols. On Pythia-160M and 410M, RECAP raises fresh verbalizer accuracy on designated content to 0.44 and 0.78 (vs. near-zero control), achieves independent-probe AUCs of 0.95-0.97 and 0.98 (vs. 0.73-0.82 and 0.64), and keeps adversary-edited false-claim detection at 0.95 AUC on Pythia-160M even when 87-94% of the false-claim penalty is suppressed (control probe: 0.51-0.56). ([abstract](https://arxiv.org/abs/2607.20379))
- `Digest: December 15` relevance and boundary cell (verbatim): Critical mechanistic interpretability and safety advance showing activation verbalizers pass reconstruction via unfaithful gists and private codes, and demonstrating probe-verifiable explanations. Abstract-only: tests RECAP only on designated synthetic or pre-specified content and small Pythia models, leaving general-task utility and large-model scaling unestablished. ([abstract](https://arxiv.org/abs/2607.20379))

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

- Current record page: https://arxiv.org/abs/2607.20379
- Versioned PDF: https://arxiv.org/pdf/2607.20379v3
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-01.xml` (SHA-256 `d5c9d56e7606c599d2e79e3ea725ff125b71009e1e81a258099617088ff1096e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.20379 (captured bytes SHA-256 `10c80424d9fc2a166e5deaebbe55e907ddd2f445e53d78fa98089084bffd3686`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2607.20379.html` (SHA-256 `8bf1a8cc290c7d97d2fc748217f7663918f9bb63d249a8431b536e4faa8743d0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 196

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
