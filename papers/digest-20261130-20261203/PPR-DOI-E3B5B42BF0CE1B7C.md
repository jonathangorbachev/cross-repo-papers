---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E3B5B42BF0CE1B7C
title: "Data-dependency profiles of learning algorithms and two ways to forget your training set"
authors: ["Nikolaos Nikolaou"]
year: 2026
doi: "10.48550/arxiv.2612.00583"
doi_type: arxiv-repository-doi
arxiv: "2612.00583v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.00583"
latest_url: "https://arxiv.org/abs/2612.00583"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b"
datacite_json_sha256: "a039d42be1c8fb2eae7685b2766c9a8bb20e227f4dc5441a7be5eca192fa42aa"
arxiv_abs_html_sha256: "81b82cbefe7ae629de6068c2c814d79d8ae95badef3b19e65e01f7052aff90ca"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Data-dependency profiles of learning algorithms and two ways to forget your training set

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

- `Digest: November 30–December 3`; ledger line 580; section: Broader very interesting machine learning; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Data-dependency profiles of learning algorithms and two ways to forget your training set** · P3
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Measures CPU-cheap proxies for data-dependency notions across 21 classifiers (22 binary, 4 multi-class tabular datasets), 20 regressors (13 datasets), and a CIFAR-10 CNN, finding stability, replicability, CMI, and memorisation cluster apart from compression and drop-robustness. Identifies two routes to low dependency—capacity reduction (faster saturation) and noise injection (slower learning proportional to noise-to-signal ratio)—which splits unlearning cost (cheap under output perturbation vs. re-seeding cost under per-example noisy gradient descent) and leaves CMI bounds informative while compression bounds are uninformative. ([abstract](https://arxiv.org/abs/2612.00583))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Organizes memorization, privacy, unlearning cost, and sample-efficiency relationships for broad ML theory and safety. Abstract-only: omits learner identities, proxy definitions, cluster correlation metrics, and validation on large-scale deep networks or LLMs beyond tabular learners and a CIFAR-10 CNN. ([abstract](https://arxiv.org/abs/2612.00583))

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

- Current record page: https://arxiv.org/abs/2612.00583
- Versioned PDF: https://arxiv.org/pdf/2612.00583v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-17.xml` (SHA-256 `72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.00583 (captured bytes SHA-256 `a039d42be1c8fb2eae7685b2766c9a8bb20e227f4dc5441a7be5eca192fa42aa`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.00583.html` (SHA-256 `81b82cbefe7ae629de6068c2c814d79d8ae95badef3b19e65e01f7052aff90ca`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 580

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
