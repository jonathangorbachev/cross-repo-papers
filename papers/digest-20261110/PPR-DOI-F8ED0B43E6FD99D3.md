---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F8ED0B43E6FD99D3
title: "Beyond AUROC: Deployment-Aware Evaluation of Model-Internal Jailbreak Detectors"
authors: ["Mohammad Tehabsim", "Basil Al-Housani", "Nour Alhussien", "Phung Lai"]
year: 2026
doi: "10.48550/arxiv.2611.11067"
doi_type: arxiv-repository-doi
arxiv: "2611.11067v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11067"
latest_url: "https://arxiv.org/abs/2611.11067"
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
categories: ["cs.CR", "cs.CL"]
primary_category: "cs.CR"
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed"
datacite_json_sha256: "36e3a350b8242019f7ee35c28b2bb9fa6f6ba00f0e64a9db5895e129787529c6"
arxiv_abs_html_sha256: "600133be0cb31fdde7473154a5ea14003943875f38a87ea6a01dfe09919a1e42"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Beyond AUROC: Deployment-Aware Evaluation of Model-Internal Jailbreak Detectors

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

- `Digest: November 10`; ledger line 444; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Beyond AUROC: Deployment-Aware Evaluation of Model-Internal Jailbreak Detectors** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): Across four detectors, four LLMs and twelve attack families, MTK thresholds calibrated on 200 Dolly prompts to a nominal 5% budget realize 0.116-0.272 FPR on ToxicChat (2.3-5.4 times the budget), and Dolly-calibrated thresholds exceed target in 19 of 20 detector-model pairs on WildChat. At the recalibrated 5% point 11 of 16 detector-model pairs contain a family of 50 or more prompts with AUROC at least 0.85 and TPR below 0.20, while at 1% no internal detector exceeds a mean family-level TPR of 0.416. ([full text](https://arxiv.org/pdf/2611.11067v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This is an operational-validity audit of an internal measurement, showing that AUROC and per-family TPR at a stated FPR budget diverge, which is the measurement-versus-decision gap any 9D probe would have to clear before it gates an action. It does not establish that reference-composition effects generalize beyond MTK's rank feature, and its 1% TPR ceilings come from non-adaptive published attacks with 2,000-resample bootstrap intervals rather than from adaptive attackers. ([full text](https://arxiv.org/pdf/2611.11067v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- MTK thresholds calibrated on 200 Dolly prompts to a 5% budget realize two to five times that false-positive rate on a deployment-like distribution — realized FPR on ToxicChat 0.116 to 0.272 across the four models, 2.3 to 5.4 times the nominal budget (p. 5): "For MTK, the realized FPR on
ToxicChat ranges from 0.116 to 0.272 across the four models,

corresponding to 2.3–5.4 times the nominal budget."
- The failure to preserve the false-positive budget repeats on the second real-user distribution — Dolly-calibrated thresholds exceed the target in 19 of 20 detector-model combinations on WildChat (p. 5): "The same pattern appears on WildChat. Dolly-calibrated
thresholds exceed the target in 19 of 20 detector–model combinations."
- A family can have high ranking quality and almost no detection at the deployed threshold — SAA AUROC 0.942 on Llama-2 and 0.918 on Llama-3, with TPR 0.114 and 0.002 at the 5% budget (p. 6): "SAA provides a clear example. Its AUROC is 0.942 on
Llama-2 and 0.918 on Llama-3, yet its TPR is only 0.114 and
0.002, respectively."
- At the stricter budget, mean family-level coverage stays below half even where mean AUROC is high — at 1% nominal FPR no evaluated internal detector exceeds a mean family-level TPR of 0.416, while mean AUROC reaches 0.962 (p. 8): "The stricter 1% operating point exposes a larger practical
gap. No evaluated internal detector exceeds a mean family-

level TPR of 0.416 despite mean AUROC reaching 0.962."
- Replacing reference anchors in a controlled intervention changes family-level coverage and redistributes it away from other families — on Mistral, SAA TPR 0.438 at baseline falls to 0.324, 0.339 and 0.000 under three SAA-shaped variants, and mean TPR over the other eleven families falls from 0.472 to 0.095-0.138 (p. 7): "On Mistral, baseline SAA TPR is 0.438, but
it decreases to 0.324, 0.339, and 0.000 under the three SAAshaped variants. Coverage of the remaining eleven families
also declines substantially, with mean TPR falling from 0.472
at baseline to 0.095–0.138 across these interventions."

- Boundary (search pipeline): It does not establish that any specific detector is unsafe to deploy, only that AUROC is insufficient evidence of low-FPR coverage, and it does not test adaptive attackers who optimize against the detector. The reference-composition effect is demonstrated for MTK's rank feature and the formatting-artifact mechanism only on Llama-2, so generality across detector designs is not established.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.11067v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.11067
- Versioned PDF: https://arxiv.org/pdf/2611.11067v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-21.xml` (SHA-256 `36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11067 (captured bytes SHA-256 `36e3a350b8242019f7ee35c28b2bb9fa6f6ba00f0e64a9db5895e129787529c6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 444

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

