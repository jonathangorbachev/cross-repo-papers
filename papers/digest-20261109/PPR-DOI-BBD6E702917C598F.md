---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BBD6E702917C598F
title: "Generative Latent Priors for Interpreting and Steering Protein Language Models"
authors: ["Daniel Hinjos", "Lucía Urcelay"]
year: 2026
doi: "10.48550/arxiv.2611.09818"
doi_type: arxiv-repository-doi
arxiv: "2611.09818v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09818"
latest_url: "https://arxiv.org/abs/2611.09818"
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
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "5935e6e6ba2368a49cd98c1f05f34acee89c030ca9c930010ca703f340990922"
datacite_json_sha256: "f08bcdf5bf27cb412b4764fdb2ddd1110376b519a042c0568c02f39b1dc32541"
arxiv_abs_html_sha256: "8c8edfacbed84d8792fbed94cf2df58d19158f1dba040148ec3d6e3a4cdbfe78"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Generative Latent Priors for Interpreting and Steering Protein Language Models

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

- `Digest: November 9`; ledger line 357; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Generative Latent Priors for Interpreting and Steering Protein Language Models** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): Generative Latent Priors fit a diffusion model to a frozen model's activations directly, imposing no structural assumptions, ported here to ESM-2 activations at two host scales, the 8M and 650M models. Single meta-neurons are the strongest probes of discrete Swiss-Prot concepts at both hosts, beating InterPLM's released SAE features, but falsification tests attribute this mostly to concentration rather than new information, and on-manifold DiffMean steering of three biochemical properties is effective only in isolation, with structural plausibility compromised once generated sequences are re-embedded. ([abstract](https://arxiv.org/abs/2611.09818))
- `Digest: November 9` relevance and boundary cell (verbatim): It is a clean test of whether an unsupervised activation prior buys interpretability beyond an SAE, and its falsification controls are the kind 9D's recoverability claims need. Abstract-only: one protein family and two small hosts, with the steering check run in isolation, so it cannot establish that the lens or the editing prior transfers to a policy's internal state or to closed-loop behaviour. ([abstract](https://arxiv.org/abs/2611.09818))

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

- Current record page: https://arxiv.org/abs/2611.09818
- Versioned PDF: https://arxiv.org/pdf/2611.09818v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-17.xml` (SHA-256 `5935e6e6ba2368a49cd98c1f05f34acee89c030ca9c930010ca703f340990922`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09818 (captured bytes SHA-256 `f08bcdf5bf27cb412b4764fdb2ddd1110376b519a042c0568c02f39b1dc32541`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 357

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

