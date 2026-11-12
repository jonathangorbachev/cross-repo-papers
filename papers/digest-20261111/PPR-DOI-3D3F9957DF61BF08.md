---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3D3F9957DF61BF08
title: "Mechanistic Interpretability Needs a Logic of Inference"
authors: ["Zhimin Hu", "Chen Jiang", "Hanbo Xie", "N. Apurva Ratan Murty", "Sashank Varma"]
year: 2026
doi: "10.48550/arxiv.2611.14483"
doi_type: arxiv-repository-doi
arxiv: "2611.14483v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14483"
latest_url: "https://arxiv.org/abs/2611.14483"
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
categories: ["cs.CL", "cs.CV"]
primary_category: "cs.CL"
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "94543dba32b6eb9e1d2582940bb8ea3d80521bd654aecf805e29228c631e4e9d"
datacite_json_sha256: "b0baeacb0e152032e819cbe96c11dfe181f5c7b4701fe4e96090529f6a70af94"
arxiv_abs_html_sha256: "97e789622436e23f45033a5916151a423273d4ded91708736a487f1070a79680"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Mechanistic Interpretability Needs a Logic of Inference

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

- `Digest: November 11`; ledger line 323; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Mechanistic Interpretability Needs a Logic of Inference** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): Argues that mechanistic interpretability lacks a general logic for moving from observation to mechanism and proposes five principles (P1-P5) under a cross-cutting measurement principle P0, separating decodability from computational use and causal relevance from causal role. The paper is conceptual, with no experiments, samples or effect sizes. ([full text](https://arxiv.org/pdf/2611.14483v1))
- `Digest: November 11` relevance and boundary cell (verbatim): It gives 9D a claim-boundary vocabulary for probe and ablation results but no validated test, so it cannot show that a 9D measurement changes a decision. Its principles are asserted from historical examples rather than shown to alter any published conclusion. ([full text](https://arxiv.org/pdf/2611.14483v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The framework organises mechanistic inference into five principles (P1-P5), with measurement dependence (P0) conditioning every step. — five principles plus P0; no quantitative estimate (p. 2): "We coalesce these insights into five principles for ‘mechanistic’ inference."
- Decodability is not evidence of computational use: information can be represented without playing a functional role in producing the behaviour. — qualitative distinction; no effect size (p. 4): "a variable may be decodable from an internal representation without playing a functional role in producing the behavior"
- An observed intervention effect is consistent with multiple accounts of what a component does, so causal relevance does not establish causal role. — qualitative; examples are zebra-finch silencing and attention-head self-repair (p. 4): "the same intervention effect may be consistent with different accounts of what that component does"
- Recursive invariance testing can show a mechanism is stable at a higher level of computation while its implementing components change. — qualitative; illustrated by circuit consistency across training and scale, and by SAE subspace reproducibility (p. 5): "Thus, an explanation might remain stable and generalize at a higher level of computation while changing at the lower level of individual components."
- A claim that a model mechanism reveals something about the world requires evidence independent of the interpretability analysis. — stated as a requirement; no empirical test (p. 1): "Evidence beyond MI is ultimately required to establish what model mechanisms reveal about the world."

- Boundary (search pipeline): It does not test whether applying the principles changes any interpretability conclusion, and it offers no quantitative benchmark against which a 9D measurement could be scored. Nothing in it establishes that a mechanism found in a model reveals anything about the world without independent evidence.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.14483v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.14483
- Versioned PDF: https://arxiv.org/pdf/2611.14483v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-32.xml` (SHA-256 `94543dba32b6eb9e1d2582940bb8ea3d80521bd654aecf805e29228c631e4e9d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14483 (captured bytes SHA-256 `b0baeacb0e152032e819cbe96c11dfe181f5c7b4701fe4e96090529f6a70af94`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 323

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

