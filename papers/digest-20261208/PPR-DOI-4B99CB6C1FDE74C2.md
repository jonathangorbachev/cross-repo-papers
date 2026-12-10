---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4B99CB6C1FDE74C2
title: "Silent Unpairing: How Mid-Training Probes Break Same-Seed Comparisons and Can Enable Selection Bias"
authors: ["Mingyu Du", "Lu Han", "Zhaoqi He", "Jingyao Zhang", "Junming Huang", "Yun Li", "Zerun Niu", "Nguyen H. Tran", "Ken-Tye Yong"]
year: 2026
doi: "10.48550/arxiv.2612.11286"
doi_type: arxiv-repository-doi
arxiv: "2612.11286v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11286"
latest_url: "https://arxiv.org/abs/2612.11286"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: "arxiv-preprint; journal-ref: Transactions on Machine Learning Research, 2026"
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-08
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "660d83e7ffab341042f15a93eb70e200d01478bdc674722b4eac5f8f87fbbadf"
datacite_json_sha256: "afa2af804fb8beb8d800be6396f51719c51759fe4107ca2913f4eef6cfacb508"
arxiv_abs_html_sha256: "300cf6b6b7a3f22e8fa6751a69309c0d09348bd831f8da5b6d272840b4ae6eb9"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Silent Unpairing: How Mid-Training Probes Break Same-Seed Comparisons and Can Enable Selection Bias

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

- `Digest: December 8`; ledger line 374; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Silent Unpairing: How Mid-Training Probes Break Same-Seed Comparisons and Can Enable Selection Bias** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): In an audit of 28 deliberately selected codebases, the authors report 22 exposed to mid-training probes advancing shared streams (including all 11 core repositories, with 4 dynamically confirmed), and find in HuggingFace Trainer across 5 seeds each on RTE and MRPC that a CUDA random-batch probe breaks pairing by 5.38–6.33 x 10^-4 in max parameter difference and 2.58 points mean \|Delta acc\| (max 5.86) while independent repeats remain exact. Isolating probe RNG in Meta-Weight-Net restores SHA-256 identity with a probe-free baseline on 5/5 seeds, whereas selecting the best of 6 probe placements on 10,000 CIFAR-10 images (40% noise, 5 seeds) manufactures a 4.01-point uplift (+2.19 selected vs. -1.82 honest mean), though both primary validation-to-test intervals include zero and a separate 16-held-out-seed nanoGPT check finds 0.003431 loss units against a 0.003884 prediction. ([full text](https://arxiv.org/pdf/2612.11286v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Directly warns pre-training, mid-training, and agentic-experimentation pipelines that shared-stream evaluation loaders, logging, or progress checks can silently invalidate same-seed comparisons and inflate reported gains when paired with placement or configuration selection. Limited to single-process runs at academic scale (CIFAR-10, RTE/MRPC, and nanoGPT up to 2,000 updates, with no distributed or production-LLM tests), deliberate rather than random codebase sampling, static-only verdicts for most audited repos, and unresolved independent-test transfer (both bridge intervals include zero; leave-one-seed-out MAE is 2.17 points). ([full text](https://arxiv.org/pdf/2612.11286v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- 22 of 28 deliberately selected codebases have shared-stream exposure — 22 exposed, 4 guarded, 2 configuration-dependent (p. 1): "An audit of 28 deliberately selected codebases records 22 exposed, four guarded and two configuration-dependent cases."
- CUDA random-batch probe breaks same-seed pairing across 10 RTE/MRPC task-seed pairs while repeats stay exact — 5.38-6.33 x 10^-4 max parameter diff; 2.58 pts mean |Delta acc| (max 5.86) (p. 5): "Across five seeds on each of RTE and MRPC, every CUDA-probe pair diverges and every independent repeat remains exact (Figure 2B)."
- Probe RNG isolation restores SHA-256 state identity against a probe-free baseline in Meta-Weight-Net — 5/5 seeds SHA-256 identical (p. 7): "For Meta-Weight-Net, a repaired arm run against a probe-free baseline was found SHA-256 identical to it (5/5 seeds)."
- Selecting the best probe placement on the reported metric produces a positive uplift over the placement average — +4.01-point uplift (+2.19 selected vs. -1.82 placement mean) (p. 2): "Selecting on the reported quantity itself yields a 4.01-point uplift over the placement average in one single-rig campaign."

- Boundary (search pipeline): Middle pages 10-42 of the paper were omitted in the provided text, so full appendix tables and exact validation-to-test bridge confidence intervals were not directly inspected; the +2.97 to +0.16 in-house RTE collapse predates the floor-verified protocol.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11286v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11286
- Versioned PDF: https://arxiv.org/pdf/2612.11286v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-08.xml` (SHA-256 `660d83e7ffab341042f15a93eb70e200d01478bdc674722b4eac5f8f87fbbadf`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11286 (captured bytes SHA-256 `afa2af804fb8beb8d800be6396f51719c51759fe4107ca2913f4eef6cfacb508`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.11286.html` (SHA-256 `300cf6b6b7a3f22e8fa6751a69309c0d09348bd831f8da5b6d272840b4ae6eb9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 374

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
