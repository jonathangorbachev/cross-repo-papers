---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B2BEFB5FDBBB420B
title: "MemTransfer: Benchmarking Memory Beyond Matched Experience in Embodied Decision-Making"
authors: ["Haiming Tang", "Xianjie Dai", "Gujie Shao", "Zuyi Guo", "Jingguang Li", "Kailang Ma", "Yihong Tang", "Heye Huang"]
year: 2026
doi: "10.48550/arxiv.2609.32313"
doi_type: arxiv-repository-doi
arxiv: "2609.32313v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.32313"
latest_url: "https://arxiv.org/abs/2609.32313"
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
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f"
datacite_json_sha256: "638a4c9c1f11075bb18e7b902f51597c1396106d4f9001a48dd79769f2dfa6e1"
arxiv_abs_html_sha256: "748e3455f1f980708478748bf767456547f818a4fe64687350b3f8dcb283978e"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# MemTransfer: Benchmarking Memory Beyond Matched Experience in Embodied Decision-Making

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

- `Digest: November 10`; ledger line 230; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **MemTransfer: Benchmarking Memory Beyond Matched Experience in Embodied Decision-Making** · P1
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): MemTransfer compares six memory representations under a shared frozen vision-language-model policy over 100 navigation cases across ten simulated warehouse task types, and Full-context and Episodic memory reach 95.3% and 100.0% success at the original demonstration start but lose 48-49 percentage points at a new test start. With four demonstrations per task Summary retains a smaller fraction of its unchanged-route success after blocking (39.3%) than Working memory (44.8%) or the two trajectory memories (56-58%), and at the new start raising one to four relevant demonstrations adds 14.3 percentage points for Episodic while the other evaluated representations gain no more than 1.3. ([abstract](https://arxiv.org/abs/2609.32313))
- `Digest: November 10` relevance and boundary cell (verbatim): That robustness to one kind of mismatch does not imply robustness to another is precisely the distinction a 9D memory evaluation needs between stored information and its use at decision time, and the frozen-policy design makes the representation the only variable. Abstract-only: no per-case counts behind the percentages, no seed replication, no policy retrained on the new representation and no evidence that the three manipulated comparisons transfer beyond the simulated warehouse. ([abstract](https://arxiv.org/abs/2609.32313))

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

- Current record page: https://arxiv.org/abs/2609.32313
- Versioned PDF: https://arxiv.org/pdf/2609.32313v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-08.xml` (SHA-256 `87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.32313 (captured bytes SHA-256 `638a4c9c1f11075bb18e7b902f51597c1396106d4f9001a48dd79769f2dfa6e1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 230

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

