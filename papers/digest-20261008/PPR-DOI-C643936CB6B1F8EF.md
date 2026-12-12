---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C643936CB6B1F8EF
title: "Cross-Embodiment Robot Foundation World Models with Latent Actions"
authors: ["Huang Huang", "Sriram Yenamandra", "Arjun Majumdar", "Elie Aljalbout", "Tushar Nagarajan", "Tsung-Yen Yang", "Akshara Rai", "Michael Rabbat", "Li Fei-Fei", "Jiajun Wu", "Tingfan Wu", "Franziska Meier"]
year: 2026
doi: "10.48550/arxiv.2610.10846"
doi_type: arxiv-repository-doi
arxiv: "2610.10846v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10846"
latest_url: "https://arxiv.org/abs/2610.10846"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b"
datacite_json_sha256: "725bf6d19d492ebac15ba2c877d7e17ce49060b14aa74581b06b04ca8efca115"
arxiv_abs_html_sha256: "a2caf2a48efe1fff774809aafcd923e24b52a1dcc21190934a7f708ffe0889ab"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Cross-Embodiment Robot Foundation World Models with Latent Actions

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

- `Digest: October 7–8`; ledger line 331; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Cross-Embodiment Robot Foundation World Models with Latent Actions** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): The authors introduce the Latent Action-Conditioned Robot World Model (LAC-WM), which operates within a learned unified latent action space shared across diverse embodiments, and compare it with an Explicit Action-Conditioned World Model (EAC-WM) that conditions on explicit motion labels. LAC-WM improves downstream performance over EAC-WM by up to 46.7% on dexterous manipulation and 11.7% on a modified LIBERO benchmark, and its downstream performance scales positively with the number of pretraining embodiments while EAC-WM's decreases. ([abstract](https://arxiv.org/abs/2610.10846))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: the finding that a shared latent action space scales positively across embodiments directly informs the 9D HFN/latent-world-model and cross-embodiment robot programs. Abstract-only: the abstract gives no seed counts or compute-match details and does not show the world model improves closed-loop control over a policy baseline. ([abstract](https://arxiv.org/abs/2610.10846))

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

- Current record page: https://arxiv.org/abs/2610.10846
- Versioned PDF: https://arxiv.org/pdf/2610.10846v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-17.xml` (SHA-256 `f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10846 (captured bytes SHA-256 `725bf6d19d492ebac15ba2c877d7e17ce49060b14aa74581b06b04ca8efca115`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 331

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

