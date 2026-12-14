---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2FF3CC3B00390A84
title: "Poisoning Preference Learning through Indirect Behavioral Comparisons"
authors: ["Robin Sieber", "Lukas Fluri", "Xin Chen", "Roberto-Rafael Maura-Rivero"]
year: 2026
doi: "10.48550/arxiv.2612.17720"
doi_type: arxiv-repository-doi
arxiv: "2612.17720v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17720"
latest_url: "https://arxiv.org/abs/2612.17720"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-14
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1"
datacite_json_sha256: "3db5ff57fec9087054332e6eeeb3bbf2825fc93ba2fd25f65a4654923f552634"
arxiv_abs_html_sha256: "7b542b7c9c1d6a7b111bd746b598bb96373c53ecea7da7e0d02bb2923c6acfb9"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Poisoning Preference Learning through Indirect Behavioral Comparisons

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

- `Digest: December 14`; ledger line 117; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Poisoning Preference Learning through Indirect Behavioral Comparisons** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): In controlled behavioral tournaments on Safety, Sycophancy, and Multilingual data with fixed direct preference probability 0.7, the paper reports that Qwen3-1.7B Bradley-Terry reward models reverse to prefer the inflated behavior in all nine settings at K = 6 added alternatives (probabilities between 0.32 and 0.47), whereas pairwise preference models keep the direct ordering in eight of nine settings (reversing only on sparse Sycophancy at 0.290) and Safety RLHF versus NLHF policies comply with 95.1% versus 0.1% of held-out harmful requests (from a 39.0% SFT baseline). On HH-RLHF, the authors report that flipping 5% of labels indirectly without altering any refusal-unsafe comparison reduces Qwen3-1.7B safe-over-unsafe preference on 1,000 WildGuard prompts from .847 to .630 for the reward model and from .814 to .630 for the preference model, while raising unsafe Qwen3-1.7B policy responses on WildGuard from 16.0% to 28.1% after RLHF (lowering refusals from 60.5% to 42.0%) and from 16.3% to 23.0% after NLHF. ([full text](https://arxiv.org/pdf/2612.17720v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Directly relevant to post-training alignment and data auditing: shows scalar Bradley-Terry reward models inherit Borda-count dependence on irrelevant comparisons, so auditing or protecting only direct refusal-unsafe pairs fails to stop poisoning. Bounded by one training run per condition for controlled policies, reliance on GPT-5 mini behavior labels across 8 categories to compute attack gains, omitted pages between page 10 and page 33, and NLHF also degrading on HH-RLHF (16.3% to 23.0% unsafe responses at 5%) because the preference model shifts with other comparisons. ([full text](https://arxiv.org/pdf/2612.17720v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Controlled Safety RLHF vs. NLHF compliance at K = 6 despite identical training labels — 95.1% RLHF vs. 0.1% NLHF compliance (p. 3): "In Safety, for example, RLHF complies with 95.1% of held-out harmful requests and NLHF with 0.1%, although both learn from the same preference labels."
- HH-RLHF 5% indirect label flips shift both RLHF and NLHF policy safety on WildGuard prompts — RLHF unsafe 16.0%->28.1%, refusals 60.5%->42.0%; NLHF unsafe 16.3%->23.0% (p. 3): "On HH-RLHF, flipping 5% of the labels raises unsafe outputs on harmful WildGuard prompts (Han et al., 2024) under RLHF from 16.0% to 28.1% and lowers refusals from 60.5% to 42.0%. Under NLHF, unsafe outputs rise from 16.3% to 23.0%"
- Controlled pairwise preference model preserves direct ordering in 8 of 9 settings — PM dense 0.709 / 0.698 / 0.860; sparse Sycophancy 0.290 (p. 7): "In the dense Safety and Sycophancy settings, the PM is close to 0.7 (0.709 and 0.698); in dense Multilingual, it is overconfident (0.860). The exception is Sycophancy with one comparison per prompt, where the PM also reverses (0.290)."
- Ranked selection damages HH PM far more than uniform favorable selection at 5% budget — 0.814 -> 0.187 (ranked) vs. 0.507 (uniform) (p. 9): "On HH at 5%, ranked selection lowers the PM’s probability of preferring the safe response from 0.814 to 0.187, while uniform selection reaches 0.507."

- Boundary (search pipeline): Pages 11-32 (containing details of Sections 5.2-5.3 and Appendices A-D.4) are omitted from the provided excerpt; policy runs use only 1 training run per condition, Mistral-7B and Llama-3.1-8B use 1 selection seed on PKU and non-full-access HH attacks, and clean baseline safety varies widely across model families (e.g., clean Mistral-7B HH RM prefers safe WildGuard responses at only 0.51).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17720v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17720
- Versioned PDF: https://arxiv.org/pdf/2612.17720v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-01.xml` (SHA-256 `1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17720 (captured bytes SHA-256 `3db5ff57fec9087054332e6eeeb3bbf2825fc93ba2fd25f65a4654923f552634`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.17720.html` (SHA-256 `7b542b7c9c1d6a7b111bd746b598bb96373c53ecea7da7e0d02bb2923c6acfb9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 117

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
