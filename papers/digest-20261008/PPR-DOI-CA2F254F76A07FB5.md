---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CA2F254F76A07FB5
title: "HIL-UMI: Bringing Human-in-the-Loop Post-Training of Vision-Language-Action Models to Universal Manipulation Interface"
authors: ["Zimu Han", "Yiming Zeng", "Jiyao Zhang", "Zihao Zhao", "Yuanfei Wang", "Yixiang Jin", "Shiqi Li", "Shuangben Chen", "Wei Huang", "Ruodai Li", "Hui Shen", "Hao Dong"]
year: 2026
doi: "10.48550/arxiv.2609.20659"
doi_type: arxiv-repository-doi
arxiv: "2609.20659v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.20659"
latest_url: "https://arxiv.org/abs/2609.20659"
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
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ddc5acf58d887e0272f630826678452d959f56c40f3efc5b76923f916dfb6e6f"
datacite_json_sha256: "f3795893b029eda8152c51b8bad78ed97dfb2df1bfa0124fc69a5edebb3c82ff"
arxiv_abs_html_sha256: "4dd57e8d3224a55d6482659e50e92f49161427e57dabc90de64359dd4fbc419c"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# HIL-UMI: Bringing Human-in-the-Loop Post-Training of Vision-Language-Action Models to Universal Manipulation Interface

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

- `Digest: October 7–8`; ledger line 321; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **HIL-UMI: Bringing Human-in-the-Loop Post-Training of Vision-Language-Action Models to Universal Manipulation Interface** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v2; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): HIL-UMI beats a matched-budget SFT baseline across four real tasks, finishes about five TPS points above real-robot HG-DAgger on Clean Up Table while collecting at 5.63× HG-DAgger's per-frame speed (73.40 vs 412.99 ms), and drops significantly when the advantage model is removed. ([full text](https://arxiv.org/pdf/2609.20659v2))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Policy-conditioned OOD collection turns a fixed frame budget into supervision targeted at the current policy's blind spots, which is a direct comparator for VLA demonstration curation. But the evidence is a single robot and policy with no seed replication, TPS is a proxy, and the advantage labels are self-generated, so it does not establish a deployment benefit or a size-matched-random control. ([full text](https://arxiv.org/pdf/2609.20659v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- HIL-UMI collects data far faster per frame than real-robot HG-DAgger on Clean Up Table. — 5.63× (412.99 vs 73.40 ms/frame) (p. 7): "412.99 ms per frame, which is 5.63× the 73.40 ms
per frame required by HIL-UMI."
- On Clean Up Table, HIL-UMI reaches a higher task progress score than HG-DAgger at every stage. — about five TPS points higher (p. 7): "HIL-UMI consistently achieves higher TPS across all stages
and finishes with a TPS approximately five points higher than"
- Real-time policy and advantage OOD detectors run fast enough for online collection. — 112 ms and 93 ms latency (p. 5): "112 ms and 93 ms respectively, supporting the
human-in-the-loop policy and advantage data collection."
- Each policy checkpoint is evaluated under a fixed real-world protocol. — 10 trials per task (p. 5): "10 trials per task under the
same protocol."
- Removing the advantage model and labeling degrades HIL-UMI. — significant performance drop (p. 7): "significant performance
drop, because it fails to label policy data by utility and treat
the task-progressing and suboptimal examples as the same."

- Boundary (search pipeline): Does not establish that the gains replicate across seeds, robots or base policies, and does not show that task progress score corresponds to task success or a deployment endpoint. The 5.63× figure is collection time per frame rather than end-to-end post-training cost, and the HG-DAgger comparison is a single task.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2609.20659v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2609.20659
- Versioned PDF: https://arxiv.org/pdf/2609.20659v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-11.xml` (SHA-256 `ddc5acf58d887e0272f630826678452d959f56c40f3efc5b76923f916dfb6e6f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.20659 (captured bytes SHA-256 `f3795893b029eda8152c51b8bad78ed97dfb2df1bfa0124fc69a5edebb3c82ff`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 321

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

