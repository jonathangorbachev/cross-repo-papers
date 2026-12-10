---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9BCADA6FAEB96BD9
title: "Scoring Explanations Without Reading Them: Structural Shortcuts in Automated-Interpretability Evaluation Data"
authors: ["Xupeng Chen"]
year: 2026
doi: "10.48550/arxiv.2610.37676"
doi_type: arxiv-repository-doi
arxiv: "2610.37676v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.37676"
latest_url: "https://arxiv.org/abs/2610.37676"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "a79aa8252de225de09d73232c298068cf5f47196880581c6536902c2fb8656d6"
datacite_json_sha256: "6de2d4679872410f80c6fe997a72f9767906b30a96e66ec712b10165e444234b"
arxiv_abs_html_sha256: "aacb79496315c8e73d47048aff2f7df1fcccd3e9e6f1f2192aec5cca7ae98bd9"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Scoring Explanations Without Reading Them: Structural Shortcuts in Automated-Interpretability Evaluation Data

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

- `Digest: November 30–December 3`; ledger line 296; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Scoring Explanations Without Reading Them: Structural Shortcuts in Automated-Interpretability Evaluation Data** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing; prior digest
- `Digest: November 30–December 3` finding cell (verbatim): Rules that ignore explanations and exploit item-construction cues match or beat LLM scorers on automated-interpretability benchmarks—reaching 0.969 balanced accuracy versus 0.838 on Neuronpedia fuzzing runs, 0.902 versus 0.844 frozen on 500 held-out GPT-2 features, and 0.979 with a centre-token rule across 2,030 stored runs (with similar cues in delphi and OpenAI simulation sets). Removing these cues on natural random-offset windows cuts a typed decision model's (Jev) advantage over stored snippets (which favored stored snippets on 44 of 49 features) and yields 0.331 mean pooled correlation with real explanations versus 0.013 with shuffled ones, establishing that evaluation papers should report explanation-free baselines. ([abstract](https://arxiv.org/abs/2610.37676))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Essential evaluation audit for mechanistic interpretability, showing that reported auto-interp scores conflate explanation quality with dataset-construction artifacts. Abstract-only: leaves the 27 Gemma runs unresolved and does not prove that published dictionary orderings reverse once all shortcuts are removed. ([abstract](https://arxiv.org/abs/2610.37676))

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

- Current record page: https://arxiv.org/abs/2610.37676
- Versioned PDF: https://arxiv.org/pdf/2610.37676v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-05.xml` (SHA-256 `a79aa8252de225de09d73232c298068cf5f47196880581c6536902c2fb8656d6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.37676 (captured bytes SHA-256 `6de2d4679872410f80c6fe997a72f9767906b30a96e66ec712b10165e444234b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2610.37676.html` (SHA-256 `aacb79496315c8e73d47048aff2f7df1fcccd3e9e6f1f2192aec5cca7ae98bd9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 296

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
