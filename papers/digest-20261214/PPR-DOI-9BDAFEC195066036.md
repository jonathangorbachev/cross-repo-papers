---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9BDAFEC195066036
title: "The Arithmetic of LLM Post-Training: Merging and Distillation on a Moving Recipient"
authors: ["Yufa Zhou", "Yu Li"]
year: 2026
doi: "10.48550/arxiv.2612.17722"
doi_type: arxiv-repository-doi
arxiv: "2612.17722v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17722"
latest_url: "https://arxiv.org/abs/2612.17722"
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
categories: ["cs.LG", "cs.AI"]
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
datacite_json_sha256: "075f0910529a9cfa5ab5437fe300e7414cb7ea976af887fa7f5de3847c4df680"
arxiv_abs_html_sha256: "e85d066c5a68a7f2f7e9ab41705f3ad5607f183b6d0575e56bd1fe63c446ed21"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# The Arithmetic of LLM Post-Training: Merging and Distillation on a Moving Recipient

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

- `Digest: December 14`; ledger line 118; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **The Arithmetic of LLM Post-Training: Merging and Distillation on a Moving Recipient** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): Across seed-differing Qwen3 peer lineages (0.6B, 1.7B, 8B) evaluated greedily on 1,024 in-distribution (ℰin) and 2,960 external (ℰext) math problems, adding a source RLVR update lifts peer 0.6B SFT checkpoints by 5.88 and 5.90 percentage points on ℰin and ℰext, but reverses sign as the recipient matures, dropping 0.6B lineage 1 from 14.9% to 10.2% on ℰin at K = 4128 and degrading every mature 1.7B and 8B recipient across RLVR and OPD updates by 3.5 to 13.4 points (e.g., 8B lineage 2 from 58.0% to 45.1% on ℰin). From K = 2064 onward, equal-weight averaging outperforms same-size peer OPD by 3.0 to 7.9 percentage points at 0.6B (reaching 21.8% and 21.1% vs. 16.4% and 13.2% on ℰin at K = 4128) as peer OPD forfeits 22 to 37 points of recipient-only items across steps relative to self-teacher distillation (27 to 35 points at maturity), whereas halving both the recipient's own update and the source RLVR update yields accuracies of 60.2% and 61.3% at 8B on ℰin (56.6% and 57.1% on ℰext). ([full text](https://arxiv.org/pdf/2612.17722v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Establishes a state-dependent compositional law for post-training task arithmetic and on-policy distillation, showing that mature recipients suppress cross-lineage addition via their own accumulated RLVR update and that zero-cost weight averaging beats same-size peer OPD by preserving recipient-only capabilities. Bounded to Qwen3 0.6B–8B models with reasoning mode disabled under greedy single-sample evaluation, only 2–3 peer seeds per scale (with a collapsed 4B pair excluded from main counts), and missing pages 11–23 (Section 6 and Appendices A–F) in the provided text. ([full text](https://arxiv.org/pdf/2612.17722v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Early-checkpoint portability of source RLVR updates on 0.6B peer SFT checkpoints — +5.9 pp (5.88 E_in, 5.90 E_ext) on SFT; +3.6 pp (3.61 E_in) on base (p. 5): "Adding a source RLVR update lifts a peer SFT checkpoint by 5.9 percentage points on both ℰin and ℰext , and lifts even the pre-SFT base checkpoint by 3.6 percentage points on ℰin ."
- Direct addition sign reversal along the 0.6B recipient RLVR trajectory — 57% to 81% recipient-only forfeiture vs. teacher-only acquisition dropping from 48%–59% to 26%–30% (p. 6): "Across every checkpoint, direct addition forfeits 57% to 81% of recipient-only problems (retaining 19% to 43% in Table 18), whereas acquisition of teacher-only problems drops from 48% to 59% at 𝐾 = 516 down to 26% to 30% at 𝐾 = 4128."
- Weight averaging overtaking same-size peer OPD from K = 2064 onward at 0.6B — +3.0 to +7.9 pp lead; 21.8% / 21.1% vs. 16.4% / 13.2% on E_in at maturity (p. 7): "From 𝐾 = 2064 onward, weight averaging leads peer distillation in every cell by 3.0 to 7.9 percentage points, reaching 21.8% and 21.1% at 𝐾 = 4128 on ℰin compared with 16.4% and 13.2% for peer OPD, and 24.4% and 24.0% on ℰext compared with 20.5% and 18.9%."
- Equal-weight averaging accuracy on mature 1.7B and 8B recipients — 39.7% / 40.5% (1.7B E_in) and 60.2% / 61.3% (8B E_in) (p. 9): "Under this equal-weight average, mature 1.7B accuracy reaches 39.7% and 40.5% on ℰin (41.2% and 41.3% on ℰext ), while mature 8B accuracy reaches 60.2% and 61.3% on ℰin (56.6% and 57.1% on ℰext )."

- Boundary (search pipeline): Evaluated exclusively on Qwen3 models (0.6B–8B) with reasoning mode disabled under greedy decoding; uses only 2 peer lineages at 1.7B/8B and 3 at 0.6B, while the 4B pair exhibits single-lineage RLVR collapse (3.6% on E_in) and is excluded from main-text counts; pages 11–23 (Section 6 and Appendices A–F) are omitted from the provided text.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17722v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17722
- Versioned PDF: https://arxiv.org/pdf/2612.17722v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-01.xml` (SHA-256 `1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17722 (captured bytes SHA-256 `075f0910529a9cfa5ab5437fe300e7414cb7ea976af887fa7f5de3847c4df680`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.17722.html` (SHA-256 `e85d066c5a68a7f2f7e9ab41705f3ad5607f183b6d0575e56bd1fe63c446ed21`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 118

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
