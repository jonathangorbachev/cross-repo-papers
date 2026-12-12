---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3CAB242EF1CD04E4
title: "FAR: Failure-Aware Retry for Test-Time Recovery and Continual Policy Improvement"
authors: ["Haoran Hao", "Shahram Najam Syed", "Jeffrey Ichnowski", "Jeff Schneider"]
year: 2026
doi: "10.48550/arxiv.2607.01111"
doi_type: arxiv-repository-doi
arxiv: "2607.01111v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2607.01111"
latest_url: "https://arxiv.org/abs/2607.01111"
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
categories: ["cs.RO", "cs.AI", "cs.LG"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3"
datacite_json_sha256: "7c939d97aa6f2b3f712c8bbc40a77d9aca40be3941bef8b7865559640c27e4a1"
arxiv_abs_html_sha256: "566776b0d73f72b901e785af0e1753b39dba6ba2d65f1c8126dd182039af1dd5"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# FAR: Failure-Aware Retry for Test-Time Recovery and Continual Policy Improvement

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

- `Digest: October 7–8`; ledger line 338; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7–8` paper/priority cell (verbatim): **FAR: Failure-Aware Retry for Test-Time Recovery and Continual Policy Improvement** · P2 †
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v2; targeted full text; Thu listing
- `Digest: October 7–8` finding cell (verbatim): Author reports average success-rate gains of 17.6% in simulation and 11.7% in the real world over the standard diffusion policy, and 16.4% over the base policy on the ManiSkill/RoboSuite average (63.4 versus 47.0). Test-time adaptation uses 10 gradient steps and takes about 1.5-3 seconds per adaptation on one A5000. ([full text](https://arxiv.org/pdf/2607.01111v2))
- `Digest: October 7–8` relevance and boundary cell (verbatim): It is an annotated comparator for learning from failures and for counting the value of hard experience in robot learning, with explicit reset and timestep budget axes. It does not isolate the marginal value of a failure trajectory from extra interaction or compute. ([full text](https://arxiv.org/pdf/2607.01111v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Average success-rate gain over the standard diffusion policy. — 17.6% and 11.7% (p. 1): "improves success rates and robustness, with average gains of 17.6% over the standard diffusion policy in simulation and 11.7% in the real world. In addition, FAR"
- Average gain over the base policy on the ManiSkill/RoboSuite benchmark table (63.4 vs 47.0). — 16.4% (p. 6): "outperforms all baselines, achieving an average improvement of 16.4% over the base policy."
- Test-time adaptation cost in gradient steps. — 10 gradient steps (p. 5): "only requires 10 gradient steps and can be completed within seconds."
- Wall-clock cost of each adaptation on one GPU. — 1.5-3 seconds (p. 19): "setting of 10 adaptation steps, each adaptation takes approximately 1.5–3 seconds on a single NVIDIA"
- Data-efficiency claim is made under reset and timestep budgets. — reset and timestep budgets (p. 1): "improves data efficiency under both reset and timestep budgets during continual"

- Boundary (search pipeline): It does not establish that per-failure value is measurable, or that failure data beats a size-matched random online-data budget; budgets per reset and per timestep are reported, not matched total interaction or compute. Results are single-task diffusion policies in simulation plus one xArm with human-judged success, so it makes no claim about pretrained VLAs or general manipulation.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2607.01111v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2607.01111
- Versioned PDF: https://arxiv.org/pdf/2607.01111v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-10.xml` (SHA-256 `956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.01111 (captured bytes SHA-256 `7c939d97aa6f2b3f712c8bbc40a77d9aca40be3941bef8b7865559640c27e4a1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 338

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

