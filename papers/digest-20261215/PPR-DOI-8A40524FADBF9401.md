---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8A40524FADBF9401
title: "Watermarking Post-Trained Language Models on the Entropy Frontier"
authors: ["Zheng Gao", "Xiaoyu Li", "Feng Xu", "Xun Li", "Jiaojiao Jiang", "Yulei Sui", "Zhenchang Xing"]
year: 2026
doi: "10.48550/arxiv.2612.22262"
doi_type: arxiv-repository-doi
arxiv: "2612.22262v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22262"
latest_url: "https://arxiv.org/abs/2612.22262"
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
categories: ["cs.LG", "cs.CR", "cs.IT"]
primary_category: "cs.LG"
digest_date: 2026-12-15
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804"
datacite_json_sha256: "e0153836bcfccbbda75828ed3bc27545278f6a24cb2a9e4d0748021b89338f2d"
arxiv_abs_html_sha256: "1b436381a161ee4c5212421445840686d389bdeeeee2e3f39baa7fe6bdc0eb70"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Watermarking Post-Trained Language Models on the Entropy Frontier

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

- `Digest: December 15`; ledger line 174; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Watermarking Post-Trained Language Models on the Entropy Frontier** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Characterizing the contextual entropy frontier via convex duality across nine 0.5B–32.8B model pairs, the authors find alignment compresses entropy to 0.40 nats/tok and policy sharpening accounts for 70.6%–81.7% of 30-layer SynthID-Text watermark loss. They introduce Bellman-Frontier, a GPU dual decoder running at 3.6 μs/ctx (738.5x faster than CPU), and Frontier-DPO, which runs at 98.7%–99.0% native speed (7.6B–32.8B) while sustaining 84.0% and 95.0% GSM8K at 7.6B and 32.8B and more than doubling 16–32 token watermark power. ([abstract](https://arxiv.org/abs/2612.22262))
- `Digest: December 15` relevance and boundary cell (verbatim): Advances post-training and provenance safety by diagnosing why KL-regularized alignment collapses phrasing entropy and providing reward-model-free training and decoding remedies. Abstract-only: omits unwatermarked GSM8K baselines prior to Frontier-DPO, model family names, false-positive/detection thresholds, and Bellman-Frontier short-text accuracy numbers. ([abstract](https://arxiv.org/abs/2612.22262))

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

- Current record page: https://arxiv.org/abs/2612.22262
- Versioned PDF: https://arxiv.org/pdf/2612.22262v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-07.xml` (SHA-256 `5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.22262 (captured bytes SHA-256 `e0153836bcfccbbda75828ed3bc27545278f6a24cb2a9e4d0748021b89338f2d`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.22262.html` (SHA-256 `1b436381a161ee4c5212421445840686d389bdeeeee2e3f39baa7fe6bdc0eb70`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 174

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
