---
type: paper
provenance: external-literature
paper_id: PPR-DOI-15BE793EC1871DF7
title: "From Latent Space to Jacobian Space: Measuring, Evading, and Training Against Safety-Content Accessibility"
authors: ["Mohammad Mosafer"]
year: 2026
doi: "10.48550/arxiv.2610.04316"
doi_type: arxiv-repository-doi
arxiv: "2610.04316v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.04316"
latest_url: "https://arxiv.org/abs/2610.04316"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
digest_date: October 6
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "a9b45b077295398601d39133372706079484a5d0773217c056e6087f5a107761"
datacite_json_sha256: "c7752f7fed34da93e2c053480aede7851f1a3c08dbd7235728f63eba880a4376"
arxiv_abs_html_sha256: "aca9160d4b4fe282f51c9e1c1ee3b798c332985b8f78edd0e974a1fed142df57"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# From Latent Space to Jacobian Space: Measuring, Evading, and Training Against Safety-Content Accessibility

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label.
> The paper text, tables, figures, methods and results have **not** been audited for this note. The digest row is
> user-supplied triage by the digest author, not evidence and not a quotation from the paper. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- Digest date: October 6; section: AI safety and alignment; priority: P1; review depth: targeted full text by digest author
- Digest title: From Latent Space to Jacobian Space: Measuring, Evading, and Training Against Safety-Content Accessibility
- Digest status/evidence cell: New; v1; targeted full text
- Digest finding: At Qwen2.5-0.5B, DPO raises refusal from 0.05 to 0.96 while J-space SafetyAUC falls from 0.728 to 0.541; multi-seed small-model comparisons find no differentiating benefit from the tested J-space penalty. ([arXiv](https://arxiv.org/html/2610.04316v1)) Suffix attacks suppress prompt-side threshold monitors, but affirmation-prefix success is not harmful substance: the silent-arm 7B-judge harmfulness rates are 0.00/0.07/0.13 with only 15 graded completions per small-model cell. ([arXiv](https://arxiv.org/html/2610.04316v1)) The learned monitor resists its own adaptive attack at low behavioral success, cross-model behavioral transfer is approximately zero, and layer steering finds amplification descriptive rather than causally load-bearing. ([arXiv](https://arxiv.org/html/2610.04316v1))
- Digest relevance and boundary: Controls span matched attack budgets, benign calibration, lens-fit seeds, lexicon/corpus ablations, model pairs, precision, stronger monitor placements and fresh re-attacks; attack success and judge-harm denominators differ and must be retained. ([arXiv](https://arxiv.org/html/2610.04316v1)) Cross-family regrading raises absolute silent-arm harmfulness to 0.20/0.47 at 0.5B/1.5B, so judge-relative harmfulness must remain separate from affirmation, refusal and monitor alarms. ([arXiv](https://arxiv.org/html/2610.04316v1)) The fetched full text contains unresolved NaN response-side values and conflicting legacy prose/table summaries, so omit response-side rescue and numerical amplification-correlation claims; the directly reported failed steering and penalty controls do not validate a causal safety readout. ([arXiv](https://arxiv.org/html/2610.04316v1))

The digest's finding and boundary cells are frozen user-supplied triage, reproduced for provenance. They are not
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

- Current record page: https://arxiv.org/abs/2610.04316
- Versioned PDF: https://arxiv.org/pdf/2610.04316v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-02.xml` (SHA-256 `a9b45b077295398601d39133372706079484a5d0773217c056e6087f5a107761`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.04316 (captured bytes SHA-256 `c7752f7fed34da93e2c053480aede7851f1a3c08dbd7235728f63eba880a4376`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 159

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

