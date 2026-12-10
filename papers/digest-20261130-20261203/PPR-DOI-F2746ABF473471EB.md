---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F2746ABF473471EB
title: "When Budget Forcing Fails: Forced \"Wait\" Extensions Add Little Beyond the Token Cap and Run-to-Run Noise"
authors: ["Luis Leal"]
year: 2026
doi: "10.48550/arxiv.2612.02436"
doi_type: arxiv-repository-doi
arxiv: "2612.02436v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.02436"
latest_url: "https://arxiv.org/abs/2612.02436"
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
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335"
datacite_json_sha256: "11f05f8bc505d0f1d023ee3bed46c193b381c84fa218122e00b4b8f8ccecae90"
arxiv_abs_html_sha256: "b1da77b4e24f4e41cca024e479a66af2f4d2ef7bf4aadb406199fae7dbaf20a2"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# When Budget Forcing Fails: Forced "Wait" Extensions Add Little Beyond the Token Cap and Run-to-Run Noise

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

- `Digest: November 30–December 3`; ledger line 224; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **When Budget Forcing Fails: Forced "Wait" Extensions Add Little Beyond the Token Cap and Run-to-Run Noise** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): The author reports that in a nested, four-run test of unquantized s1-32B across 150 competition problems, four forced "Wait" extensions add 28% more thinking tokens (7,292 to 9,302) for a +0.67-point accuracy change (95% CI [-0.67, +2.00], p = 0.46; equivalent to zero within a pre-specified +/-5-point margin and excluding the published +6.7-point gain), whereas truncating the same unforced traces at 2,000 tokens costs 10.83 points [7.33, 14.67] (28.2% to 17.3%). Re-analyzing the s1 authors' released files finds 0 of 42 forcing comparisons significant (AIME 2024 is two of 30 problems, exact p = 0.50), and across six reasoning models on 492 math problems at an 8,192-token cap (T = 0), six Waits yield +1.24 points [+0.62, +1.89] (+0.08 [-0.58, +0.78] without R1-Distill-Llama-8B and QwQ-32B) but reverse to -0.15 [-0.86, +0.60] or -3.36 [-4.12, -2.55] under cut-off scoring, while identical greedy runs alone flip 2.7-6.6% of grades. ([full text](https://arxiv.org/pdf/2612.02436v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Essential methodological benchmark for test-time compute evaluations, demonstrating that apparent budget-forcing scaling curves are predominantly token-cap effects while forced "Wait" extensions sit near vLLM greedy/sampling run-to-run noise and reverse sign depending on how capped traces are scored. Bounded by the pipeline not reproducing s1-32B's published 50.0% AIME 2024 baseline (scoring 35-37% in bfloat16 vs. the authors' full precision), AWQ quantization for the 32B models in E1/E2, an unexplained -2.37-point drift on never-forced controls at T = 0.6, and omitted middle pages (Sections 4.8-4.9). ([full text](https://arxiv.org/pdf/2612.02436v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Paired nested effect of four forced Waits on s1-32B across 150 competition problems and four runs — +0.67 points (95% CI [-0.67, +2.00], p = 0.46; equivalent within +/-5 points) (p. 6): "The primary contrast, four Waits against none, is +0.67 points [−0.67, +2.00], p = 0.46. The 90% interval is [−0.33, +1.83], inside the pre-specified ±5 margin, so equivalence is established at that margin"
- Token-cap truncation effect on the exact same s1-32B unforced traces at 2,000 and 4,000 tokens — 10.83 points [7.33, 14.67] at 2,000 tokens; 2.83 points [1.00, 5.00] at 4,000 tokens (p. 7): "Cutting at 2,000 tokens lowers accuracy from 28.2% to 17.3%, a cap effect of 10.83 points [7.33, 14.67]. Cutting at 4,000 tokens costs 2.83 points [1.00, 5.00]."
- Pooled effect of six forced Waits across six reasoning models on 492 math problems at an 8,192-token budget — +1.24 points [+0.62, +1.89] at T = 0; +1.71 [+1.13, +2.30] at T = 0.6 (p. 9): "On 492 distinct math problems, at T = 0 and under the s1 protocol, six Waits raise the accuracy of the six reasoning models by +1.24 points [+0.62, +1.89] (p < 0.001). At T = 0.6 the estimate is +1.71 [+1.13, +2.30]."
- Run-to-run non-determinism across two identical greedy requests on reasoning models in E1 — 14-57% byte-identical text; 2.7-6.6% grade flips (p. 9): "At T = 0 the two runs return byte-identical text for only 14–57% of answers from reasoning models, and the grade flips for 2.7–6.6% of them (Figure 5a)."

- Boundary (search pipeline): Pages 12-17 (covering Sections 4.8-4.9 on alternative strings, mid-trace insertions, matched-token majority voting, and looping failure modes, plus Discussion) are omitted from the provided excerpt; E1 and E2 use AWQ-quantized weights for QwQ-32B and s1.1-32B rather than full precision; E3 on AIME 2024 alone (n = 30) lacks power to rule out a 6.7-point difference.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.02436v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.02436
- Versioned PDF: https://arxiv.org/pdf/2612.02436v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-19.xml` (SHA-256 `d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.02436 (captured bytes SHA-256 `11f05f8bc505d0f1d023ee3bed46c193b381c84fa218122e00b4b8f8ccecae90`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.02436.html` (SHA-256 `b1da77b4e24f4e41cca024e479a66af2f4d2ef7bf4aadb406199fae7dbaf20a2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 224

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
