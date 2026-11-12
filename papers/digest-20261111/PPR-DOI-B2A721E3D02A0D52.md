---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B2A721E3D02A0D52
title: "TransferBreaker: Breaking Adversarial Transferability in Fine-Tuned Speech Recognition"
authors: ["Mojtaba Nafez", "Aref Mousavi", "Mohammad Ebrahim Mahdavi", "Mobina Poulaei", "Kiarash Kiani Feriz", "Mohammad Hossein Rohban"]
year: 2026
doi: "10.48550/arxiv.2610.09109"
doi_type: arxiv-repository-doi
arxiv: "2610.09109v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.09109"
latest_url: "https://arxiv.org/abs/2610.09109"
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
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "29807c9d167b69a2c39c00f02ed2360b53fd53162455b2467c23b3a74e0122a8"
datacite_json_sha256: "23fb9bc1c2815285785902e6e797deb749d125d8ca7aa3f81175cbcc0b6d1484"
arxiv_abs_html_sha256: "b64af014554beb11ed6bc71d22e7ac518caa12c565f02921566fe4766868e10d"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# TransferBreaker: Breaking Adversarial Transferability in Fine-Tuned Speech Recognition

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

- `Digest: November 11`; ledger line 385; section: Safety, alignment, and other standing foundations; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **TransferBreaker: Breaking Adversarial Transferability in Fine-Tuned Speech Recognition** · P3
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior search
- `Digest: November 11` finding cell (verbatim): Adversarial perturbations crafted on a public pretrained ASR base model transfer to fine-tuned target models and degrade their performance, and the authors' TransferBreaker framework suppresses that transfer by combining base adversarial fine-tuning, latent Jacobian regularization and a hybrid gradient method. Across four large ASR models and three languages, the authors report that adversarial word error rate falls from 92.6 to 27.8. ([abstract](https://arxiv.org/abs/2610.09109))
- `Digest: November 11` relevance and boundary cell (verbatim): It bears on 9D only as an adjacent robustness result: it asks whether a safety-relevant property survives fine-tuning, which is the durability question the safety topic raises, but for speech recognition rather than language-model behavior. Abstract-only: the abstract reports no per-attack, per-language or adaptive-attack breakdown and no measurement of what the robustness intervention costs in clean accuracy. ([abstract](https://arxiv.org/abs/2610.09109))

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

- Current record page: https://arxiv.org/abs/2610.09109
- Versioned PDF: https://arxiv.org/pdf/2610.09109v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-09.xml` (SHA-256 `29807c9d167b69a2c39c00f02ed2360b53fd53162455b2467c23b3a74e0122a8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09109 (captured bytes SHA-256 `23fb9bc1c2815285785902e6e797deb749d125d8ca7aa3f81175cbcc0b6d1484`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 385

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

