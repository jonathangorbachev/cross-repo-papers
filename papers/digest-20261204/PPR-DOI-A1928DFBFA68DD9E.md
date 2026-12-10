---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A1928DFBFA68DD9E
title: "Lead into Gold: The Surprising Effect of Symbolically Generated Deduction Data on LLMs"
authors: ["Filipe Laitenberger", "Dawid Jan Kopiczko", "Patrick Haller", "Yuki M Asano", "Alan Akbik"]
year: 2026
doi: "10.48550/arxiv.2612.04365"
doi_type: arxiv-repository-doi
arxiv: "2612.04365v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.04365"
latest_url: "https://arxiv.org/abs/2612.04365"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-12-04
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1"
datacite_json_sha256: "1d21cb75d599dfdbb8345aabd6361074c06a407ba4a9a42a0941b7c40f304fb2"
arxiv_abs_html_sha256: "1639f0953f01ede702a3d0598ff8fd89f5a253a88a7eaa56968a6f441b83d92c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Lead into Gold: The Surprising Effect of Symbolically Generated Deduction Data on LLMs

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

- `Digest: December 4`; ledger line 194; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: December 4` paper/priority cell (verbatim): **Lead into Gold: The Surprising Effect of Symbolically Generated Deduction Data on LLMs** · P1 †
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): Across 3 seeds on Qwen2.5-7B fine-tuned on 100,000 Dolci examples, the authors report that replacing 25% (formal) or 10% (English) of the mixture with program-generated modus-ponens derivations raises mean accuracy across 13 benchmarks by 7.1 and 4.6 points, lifting ProofWriter depth-3 CoT from 39.9 to 55.8 (+15.9), FOLIO from 51.4 to 57.8 (at 5% formal), BBH-chain from 62.2 to 68.9 (at 10% formal), and GPQA-quant from 22.8 to 35.6 while enabling 93.2% checker-accepted derivations at 1% formal replacement (vs. 0.3% baseline). Mechanistically, the derivations shift ProofWriter negated-false accuracy (n = 785) from 17.6% to 56.9% by countering corpus label bias (P(answers true) drops from 73.5% to 50.2%) and improve step-5 intermediate-state retention on BBH web of lies from 86% to 98%. ([full text](https://arxiv.org/pdf/2612.04365v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Shows that zero-model, verifier-checked procedural derivations can substitute for up to a quarter of post-training SFT data to transfer multi-step state tracking and debias polarity errors across domains and model families (3B to 32B). Bounded by corpus-dependent label shifts and notation sensitivity: formal derivations drop OLMo-2-7B ProofWriter depth-3 accuracy from 45.8 to 33.6, Tulu 3 baseline bias ('false' 83%) limits 5% formal gains to +1.0 point on PW d3 (53.6 to 54.6), shuffled-line midtraining tokens still account for 7.8 of the 12.6 point PW d3 gain, and the English mixture retains a 46.0% 'false' rate after premise removal. ([full text](https://arxiv.org/pdf/2612.04365v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Average 13-benchmark accuracy gains on Qwen2.5-7B with formal (25%) and English (10%) derivation replacement without degrading general benchmarks — +7.1 points (25% formal), +4.6 points (10% English) (p. 2): "Averaged over the 13 benchmarks of Table 1, the gain is 7.1 points for the formal rendering at 25 percent and 4.6 points for the English rendering at 10 percent, and general benchmarks are unchanged."
- ProofWriter accuracy gains concentrate in negated-false items (n = 785) as label bias shifts toward gold proportions — 17.6% to 56.9% (+39.3 points) on negated-false items (p. 8): "Their accuracy rises by 39.3 points to 56.9 percent at the 25 percent share, while the other 3 cells move by less than 5 points."
- Formal derivations improve step-5 intermediate truth-value retention across all 250 BBH web of lies items — 86% to 98% step-5 state accuracy (p. 8): "The baseline is correct at the third step on 98 percent of items and at the fifth on 86 percent. The model trained with formal derivations is correct on 99 and 98 percent (Figure 2)."
- Premise-removal probe shows English derivations retain a larger residual false-default shift than formal derivations — 53.0% to 27.0% (formal) vs. 67.0% to 46.0% (English) (p. 20): "The probability that the formal mixture answers “false” on these items falls from 53.0 to 27.0 percent once the supporting facts are gone, and the baseline falls from 35.0 to 20.0 percent."

- Boundary (search pipeline): (1) Midtraining ablations show shuffled-line English derivations still deliver 7.8 points on ProofWriter d3 (vs. 12.6 ordered and 1.0 length-matched), meaning token/polarity statistics rather than reasoning structure drive much of the ProofWriter gain, and English retains a 46.0% 'false' rate after premise removal (vs. 27.0% formal). (2) Baseline corpus bias governs effect size: on Tulu 3 (83% 'false' bias), 5% formal adds only 1.0 point on PW d3 (53.6 to 54.6), and on OLMo-2-7B formal derivations drop PW d3 by 12.2 points (45.8 to 33.6). (3) Cross-model runs in Table 3, Qwen2.5-32B, and midtraining use single runs, and pages 11-19 of appendices were omitted from the visible text.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.04365v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.04365
- Versioned PDF: https://arxiv.org/pdf/2612.04365v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-01.xml` (SHA-256 `d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.04365 (captured bytes SHA-256 `1d21cb75d599dfdbb8345aabd6361074c06a407ba4a9a42a0941b7c40f304fb2`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.04365.html` (SHA-256 `1639f0953f01ede702a3d0598ff8fd89f5a253a88a7eaa56968a6f441b83d92c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 194

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
