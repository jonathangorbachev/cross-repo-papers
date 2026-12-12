---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5CDC9444B26B34C9
title: "RH-Detect: A Unified Benchmark for Reward Hacking Detection"
authors: ["Junwei Quan", "Evgenii Opryshko", "Rohan Subramani", "Igor Gilitschenski"]
year: 2026
doi: "10.48550/arxiv.2610.10947"
doi_type: arxiv-repository-doi
arxiv: "2610.10947v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10947"
latest_url: "https://arxiv.org/abs/2610.10947"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b"
datacite_json_sha256: "a3491dccf460976f21c8257a878445b2f8765e46ac81ad095c05cd793ca89100"
arxiv_abs_html_sha256: "f4fea37ed9efde7e6d1ea916205449f9d995f7ff25dc607afb044147b3490764"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# RH-Detect: A Unified Benchmark for Reward Hacking Detection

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

- `Digest: October 7–8`; ledger line 517; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **RH-Detect: A Unified Benchmark for Reward Hacking Detection** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): The best off-the-shelf detector reaches pooled AUROC 0.962 with accuracy above 93%, yet the four strongest models are 10.7-15.9 percentage points less accurate on the multi-turn tool-use sources MALT/TRACE; single-token source-held-out SFT raises average per-source AUROC by 0.036 but drops SoRH by 0.140. ([full text](https://arxiv.org/pdf/2610.10947v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): A direct comparator for reward-hacking monitoring: a single pooled score hides source- and interface-specific failure. It does not show that detector flags improve a downstream safety decision, and its training result is one model with a confounded source gap. ([full text](https://arxiv.org/pdf/2610.10947v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Best model pooled detection performance — pooled AUROC 0.962, accuracy above 93% (p. 1): "The best model achieves a pooled AUROC of
0.962, with accuracy above 93%."
- Accuracy gap on multi-turn tool-use sources — 10.7-15.9 percentage points lower on MALT and TRACE (p. 1): "MALT and TRACE, is 10.7–15.9 percentage points lower
than on the other sources at a common decision threshold,"
- Input-format sensitivity of the 4B judge — Qwen3.5-4B AUROC 0.779 -> 0.849 removing thinking; Qwen Flash 0.977 -> 0.950 (p. 1): "Removing thinking raises Qwen3.5-4B AUROC from
0.779 to 0.849, but lowers Qwen Flash from 0.977 to 0.950."
- Source-held-out single-token SFT gain — average per-source AUROC +0.036 (p. 6): "single-token supervision improves average AUROC across held-out sources by 0.036."
- Largest source-held-out SFT regression — SoRH -0.140 (p. 6): "In contrast, SoRH decreases by 0.140."
- Weakest detector thresholding weakness — GPT-5 Nano pooled AUROC 0.817, FPR 0.353 (p. 4): "GPT-5 Nano is the weakest detector, with
pooled AUROC 0.817 and false-positive rate 0.353"

- Boundary (search pipeline): The paper measures whether LLM monitors rank reward hacking on pre-generated labelled transcripts; it does not establish that any detector improves a downstream safety intervention, that its alarm thresholds are operationally valid, or that results transfer to deployment distributions. The source-held-out SFT result is one model and the MALT/TRACE gap is a confounded source-level association, not a mechanism.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.10947v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.10947
- Versioned PDF: https://arxiv.org/pdf/2610.10947v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-17.xml` (SHA-256 `f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10947 (captured bytes SHA-256 `a3491dccf460976f21c8257a878445b2f8765e46ac81ad095c05cd793ca89100`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 517

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

