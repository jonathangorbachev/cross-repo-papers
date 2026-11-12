---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C3B54292B746DED8
title: "Follow the Features: SAE Feature-Guided Data-Efficient Instruction-Tuning of Large Language Models"
authors: ["Ryan Swift", "Konstantinos Psounis"]
year: 2026
doi: "10.48550/arxiv.2611.04085"
doi_type: arxiv-repository-doi
arxiv: "2611.04085v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.04085"
latest_url: "https://arxiv.org/abs/2611.04085"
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
digest_date: 2026-11-09
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "f2fdaca68c5c1ff01639e01b3ea7d3ea21bf88d879ac98f9ac1c7fc060897892"
datacite_json_sha256: "9ed25b7d636e982fffb95f79bf2f7f3aa4fad1c7ae1d10fdf872a471ef150470"
arxiv_abs_html_sha256: "b040f053aaae1e3b12df3cd1f3067c916de3fe1341d1657b3a6d820ab9e85480"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Follow the Features: SAE Feature-Guided Data-Efficient Instruction-Tuning of Large Language Models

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

- `Digest: November 9`; ledger line 296; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Follow the Features: SAE Feature-Guided Data-Efficient Instruction-Tuning of Large Language Models** · P1
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing; prior digest; prior search
- `Digest: November 9` finding cell (verbatim): Follow the Features selects instruction-tuning subsets by ranking sparse-autoencoder features from dataset-level activation statistics, scoring samples by their expression of the top features and resampling for diversity, with the LLM-SAE pair independent of the model being fine-tuned. At a training budget of 100 samples and a fixed sequence length of 256 tokens it is competitive with GRAPE and S2L, and on Qwen 3 8B trained on Alpaca it exceeds full-dataset training by 1.59 percentage points in the harmonic mean of an AlpacaEval-based win rate and Open LLM Leaderboard performance, while full-dataset training keeps a higher Leaderboard score. ([abstract](https://arxiv.org/abs/2611.04085))
- `Digest: November 9` relevance and boundary cell (verbatim): This is a concrete, reusable data-selection comparator built on a representation-level signal, which is the prospective selection question 9D asks when it scores examples for a particular learner. Abstract-only: only two model-dataset settings at a 100-sample budget are reported, and the abstract gives no random-subset baseline, no seed variance and no test of whether the feature ranking transfers across checkpoints. ([abstract](https://arxiv.org/abs/2611.04085))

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

- Current record page: https://arxiv.org/abs/2611.04085
- Versioned PDF: https://arxiv.org/pdf/2611.04085v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-11.xml` (SHA-256 `f2fdaca68c5c1ff01639e01b3ea7d3ea21bf88d879ac98f9ac1c7fc060897892`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.04085 (captured bytes SHA-256 `9ed25b7d636e982fffb95f79bf2f7f3aa4fad1c7ae1d10fdf872a471ef150470`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 296

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

