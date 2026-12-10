---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3761E9DE119E66FE
title: "A Preregistered Replication of TreeOPSD on Qwen3-4B"
authors: ["Stephen J. Ronan MD"]
year: 2026
doi: "10.48550/arxiv.2611.35156"
doi_type: arxiv-repository-doi
arxiv: "2611.35156v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.35156"
latest_url: "https://arxiv.org/abs/2611.35156"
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
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e"
datacite_json_sha256: "1a949bcc84e1fc8d9122b3407f40139255276f8fc929fb02cd668bab1e4116ef"
arxiv_abs_html_sha256: "432271b97b46946677f3d57007f8037120bf92f68872e31acc1036878fb81e8f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# A Preregistered Replication of TreeOPSD on Qwen3-4B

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

- `Digest: November 30–December 3`; ledger line 191; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **A Preregistered Replication of TreeOPSD on Qwen3-4B** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): In a preregistered replication on Qwen3-4B-Thinking-2507 trained on HotpotQA and evaluated at step 100, Ronan reports that TreeOPSD beats unclipped TreePO on pooled question-bootstrap EM (+3.76 [+2.81, +4.76] on the four-set MHQA average; +3.45 [+2.17, +4.78] on BrowseComp-Plus, 830 questions), but per-seed t intervals at n=3 include zero ([-4.06, +11.57] and [-6.13, +13.03]) and the posterior term shifts the per-update target by a median 1.05%, tripping the preregistered 2% inactivity rule. Against an added TreePO control with ordinary ratio clipping, TreeOPSD achieves +0.08 [-1.24, +1.41] on BrowseComp-Plus and +1.98 [+1.03, +2.94] pooled on MHQA (declining 3.78, 2.10, 0.05 across seeds), while at 4x dose (E = 16) unclipped TreePO failed on both seeds (0.0/0.0 and 17.8/0.0) whereas clipped TreePO and TreeOPSD completed. ([full text](https://arxiv.org/pdf/2611.35156v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Methodological control for agentic RL showing that comparing bounded TreeOPSD against unclipped TreePO confounds credit-assignment gains with clipping-induced stability of the same tree backup, while question-bootstrap CIs mask n = 3 training-seed variance. Bounded by HotpotQA training transferred to BrowseComp-Plus at a 20-turn cap, one 4B model, fixed step-100 greedy evaluation (vs. Zou et al.'s in-window checkpoint selection through step 80 on sampled MHQA and step 70 on greedy BC+), single-seed GRPO comparators (G = 8 and G = 12), and no unique-turn reconstruction (1.48× trained tokens vs. 1.03× generated tokens). ([full text](https://arxiv.org/pdf/2611.35156v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- TreeOPSD vs. unclipped TreePO pooled question-bootstrap EM gaps pass F1 EM bars on tier 1 MHQA and tier 2 BC+ — +3.76 [+2.81, +4.76] MHQA; +3.45 [+2.17, +4.78] BC+ (p. 1): "Against the paper’s own control, unclipped TreePO, the pooled question-bootstrap exact-match gaps are +3.76 [+2.81, +4.76] on the four-set multi-hop QA average (tier 1) and +3.45 [+2.17, +4.78] on BC+ (tier 2)."
- TreeOPSD vs. ratio-clipped TreePO shows null BC+ gap and seed-declining MHQA gap — +0.08 [-1.24, +1.41] BC+; +1.98 [+1.03, +2.94] QA (p. 1): "Against an added control, TreePO with ordinary ratio clipping, the BC+ gap is +0.08 [−1.24, +1.41] and the QA gap is +1.98 [+1.03, +2.94] pooled but declining across seeds (3.78, 2.10, 0.05)."
- Preregistered M1 mechanism check fires because posterior target drift is below 2% at the paper's E=4 dose — 1.05% median (1.56% last quarter) (p. 4): "At the paper’s dose (E = 4 inner-loop blocks per step) M1 trips: drift rel median 1.05% over the full run and 1.56% in the last quarter, below the preregistered 2% inactivity line."
- At 4x dose (E=16), unclipped TreePO collapses on both training seeds while clipped TreePO and TreeOPSD complete — 0.0/0.0 and 17.8/0.0 unclipped subsets; clipped & TreeOPSD completed (p. 5): "At E = 16 (drift 4.79%/7.74%, 34% of calls above 10%) unclipped TreePO failed in training on the first seed: reward 0.002 and length-clip ratio 0.99 by step 33; the step-40 checkpoint scores 0.0/0.0 on the interim subsets."

- Boundary (search pipeline): Protocol deviations from Zou et al. include HotpotQA training transferred to BC+ (20-turn cap vs. OpenResearcher training with 80/200 turns), greedy MHQA decoding (vs. temperature 0.6, top-p 0.95), fixed step-100 checkpoint (outside Zou et al.'s step 70/80 selection window), no unique-turn reconstruction (1.48x trained tokens vs. 1.03x generated tokens), and missing full-window GPU-hour and tool-call logs for F2.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.35156v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.35156
- Versioned PDF: https://arxiv.org/pdf/2611.35156v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-07.xml` (SHA-256 `ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.35156 (captured bytes SHA-256 `1a949bcc84e1fc8d9122b3407f40139255276f8fc929fb02cd668bab1e4116ef`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.35156.html` (SHA-256 `432271b97b46946677f3d57007f8037120bf92f68872e31acc1036878fb81e8f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 191

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
