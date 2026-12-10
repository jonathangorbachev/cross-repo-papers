---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2BDC343342ECE30D
title: "Semantic irreversibility: how language models learn the arrow of time from syntax to reasoning"
authors: ["Junang Li", "Weishun Zhong"]
year: 2026
doi: "10.48550/arxiv.2612.05007"
doi_type: arxiv-repository-doi
arxiv: "2612.05007v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.05007"
latest_url: "https://arxiv.org/abs/2612.05007"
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
categories: ["cs.CL", "cond-mat.stat-mech", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-12-04
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04"
datacite_json_sha256: "1bd1bdabfe6342705ba32b82e7b8a4443ddea8a1731a1f8e1ceab38d3fe10827"
arxiv_abs_html_sha256: "31dbaca662fe29e6ad06e06bf967268d03608e833b56328c635a1c6c6b2dccd1"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Semantic irreversibility: how language models learn the arrow of time from syntax to reasoning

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

- `Digest: December 4`; ledger line 254; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Semantic irreversibility: how language models learn the arrow of time from syntax to reasoning** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): Across 1,146 texts from eleven corpora, the authors report that Pythia-1.4B semantic irreversibility decreases approximately as a power law of chunk size (exponents −0.78 to −1.06) and that during pre-training (up to step 143,000) the 50% acquisition time grows as a power law of chunk size (explaining 81–95% of within-corpus log-time variance across 155 levels), with corpus exponents correlating with deepest sentence-tree irreversibility (Pearson r = 0.81, p = 0.002). Across OLMo-3-32B post-training stages on fixed reasoning texts, they find that SFT raises accuracy and sentence irreversibility most (61.1% to 80.3% on MuSR, 52.5% to 76.0% on LogiQA, 59.4% to 84.6% on LSAT), DPO shifts accuracy by less than three points and slightly lowers irreversibility, and RLVR raises accuracy to 82.2%, 81.0%, and 86.4% alongside a further 1–2% irreversibility gain while next-token loss rises at every stage (by about 0.03, 0.01, and 0.002 nats/byte). ([full text](https://arxiv.org/pdf/2612.05007v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Provides a scale-resolved, tokenizer-normalized diagnostic linking hierarchical language acquisition in pre-training to reasoning-trace sensitivity during post-training when cross-entropy loss rises. Sharp boundaries: OLMo-3-32B pre-training stage-one checkpoints miss the early rise (140 of 152 curves already exceed 50% by step 1,000), rank correlations for corpus exponents are weaker (Spearman rho = 0.50, p = 0.12 for alternative-collapse exponents and rho = 0.48, p = 0.13 for interpolated spread), post-training comparisons confound base-to-SFT prompt changes and Qwen3-32B-filtered easier items while ZebraLogic-MC irreversibility drops at SFT, and pages 9–19 are omitted in the provided text. ([full text](https://arxiv.org/pdf/2612.05007v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Across all eleven corpora in Pythia-1.4B, the scaling exponent linking acquisition time to chunk size correlates with deepest sentence-tree irreversibility. — Pearson r = 0.81, p = 0.002 (p. 7): "In fact, we find that across all eleven corpora, zc correlates strongly with irreversibility under sentence-order reversal (Fig. 5d; Pearson r = 0.81, p = 0.002)."
- In OLMo-3-32B post-training, SFT delivers the largest reasoning accuracy jump across MuSR, LogiQA, and LSAT. — 61.1% to 80.3% (MuSR); 52.5% to 76.0% (LogiQA); 59.4% to 84.6% (LSAT) (p. 7): "SFT produces by far the largest gain in accuracy, from 61.1% to 80.3% on MuSR, 52.5% to 76.0% on LogiQA, and 59.4% to 84.6% on LSAT."
- Unlike irreversibility, next-token prediction loss on the fixed reasoning texts worsens at every OLMo-3-32B post-training stage. — +0.03 (SFT), +0.01 (DPO), +0.002 (RLVR) nats/byte (p. 8): "On all three benchmarks it rises at every post-training stage: by about 0.03 nats/byte at SFT, 0.01 at DPO, and 0.002 at RLVR."
- In the OLMo-3-32B pre-training replication, checkpoint sparsity censors 50% acquisition times because most curves already pass half their final value by step 1,000. — 140 of 152 curves exceed 50% at step 1,000 (p. 22): "Of the 152 level curves that pass the gates, 140 already exceed half of their final value at step 1,000. Their acquisition times are censored, so the power-laws of Fig. 4(e–h) cannot be estimated."

- Boundary (search pipeline): Middle pages 9–19 (including Sections 7 discussion/limitations remainder and Appendices A–H) are omitted in the provided text; OLMo-3-32B early acquisition is censored prior to 8.39 billion tokens; rank correlations across corpora are non-significant (Spearman rho = 0.50, p = 0.12; rho = 0.48, p = 0.13) and largely driven by endpoint genres; and in OLMo-3-32B SFT vs. base compares different prompt formats (plain-text vs. chat template).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.05007v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.05007
- Versioned PDF: https://arxiv.org/pdf/2612.05007v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-02.xml` (SHA-256 `d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.05007 (captured bytes SHA-256 `1bd1bdabfe6342705ba32b82e7b8a4443ddea8a1731a1f8e1ceab38d3fe10827`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.05007.html` (SHA-256 `31dbaca662fe29e6ad06e06bf967268d03608e833b56328c635a1c6c6b2dccd1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 254

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
