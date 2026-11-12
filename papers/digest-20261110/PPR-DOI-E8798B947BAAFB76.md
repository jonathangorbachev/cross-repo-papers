---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E8798B947BAAFB76
title: "Latent Introspection: Models Can Detect Prior Concept Injections"
authors: ["Theia Pearson-Vogel", "Martin Vanek", "Raymond Douglas", "Jan Kulveit"]
year: 2026
doi: "10.48550/arxiv.2602.20031"
doi_type: arxiv-repository-doi
arxiv: "2602.20031v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2602.20031"
latest_url: "https://arxiv.org/abs/2602.20031"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d"
datacite_json_sha256: "da70b3b2c3743687bac1b30b3c2782f6f0aec7e2747e399ec09db1a8f97148bf"
arxiv_abs_html_sha256: "fd72c02a9c64db4bebedec6f5044d70cc323fd815ed49721705d405942029300"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Latent Introspection: Models Can Detect Prior Concept Injections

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

- `Digest: November 10`; ledger line 332; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Latent Introspection: Models Can Detect Prior Concept Injections** · P1
- `Digest: November 10` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): In a Qwen 32B model the authors report that injected concepts can be detected and identified from the residual stream by logit lens even though the model denies the injection in its sampled outputs, with the signal attenuated in the final layers. Prompting the model with accurate information about AI introspection mechanisms raises injection sensitivity from 0.3% to 39.9% for a 0.6% increase in false positives, and mutual information between nine injected and recovered concepts rises from 0.61 to 1.05 bits. ([abstract](https://arxiv.org/abs/2602.20031))
- `Digest: November 10` relevance and boundary cell (verbatim): A direct dissociation between what a linear readout contains and what the model reports, which is the mechanism-versus-outcome gap a monitor or probe audit has to close before an internal signal is treated as usable under deployment. Abstract-only: one model, concept-injection probes rather than naturally occurring states, and no test of whether the raised sensitivity yields better intervention decisions. ([abstract](https://arxiv.org/abs/2602.20031))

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

- Current record page: https://arxiv.org/abs/2602.20031
- Versioned PDF: https://arxiv.org/pdf/2602.20031v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-02.xml` (SHA-256 `bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2602.20031 (captured bytes SHA-256 `da70b3b2c3743687bac1b30b3c2782f6f0aec7e2747e399ec09db1a8f97148bf`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 332

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

