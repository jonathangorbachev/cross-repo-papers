---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FDC755E74D035E56
title: "A Response Theory Probe for Learned Stochastic AI Simulators, Tested on Lorenz-63"
authors: ["João Böger", "Simon Driscoll", "Niccolò Zagli", "Valerio Lucarini", "Francisco Camara Pereira"]
year: 2026
doi: "10.48550/arxiv.2610.06798"
doi_type: arxiv-repository-doi
arxiv: "2610.06798v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.06798"
latest_url: "https://arxiv.org/abs/2610.06798"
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
categories: ["math.DS", "cs.LG", "nlin.CD"]
primary_category: "math.DS"
digest_date: October 6
digest_section: "Energy, graphs, spectra, and foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "ed1b67f068b08f81f9da057b9a55cd1b34eee9461eaae7ee49237fe03b9becce"
datacite_json_sha256: "bd52046eee365c6beba6c1b454c04e5cff0213c50b5df20afcd8db47584ec0ea"
arxiv_abs_html_sha256: "8599394574aad98e26251e2b794730d0538e1e1c2f9cdca64e0e61175276d9f5"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# A Response Theory Probe for Learned Stochastic AI Simulators, Tested on Lorenz-63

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

- Digest date: October 6; section: Energy, graphs, spectra, and foundations; priority: P1; review depth: targeted full text by digest author
- Digest title: A Response Theory Probe for Learned Stochastic AI Simulators, Tested on Lorenz-63
- Digest status/evidence cell: New; v1; targeted full text
- Digest finding: The Lorenz-63 response probe separates invariant-statistics fit, static susceptibility and Koopman eigenfunction fidelity: 20 of 26 reservoir rollouts passing invariant checks and susceptibility fail the slow-mode check. [arXiv 2610.06798v1](https://arxiv.org/html/2610.06798v1) Neural ODE/SDE rollouts display the converse dissociation, while ResDMD residuals are stored as diagnostics rather than used as acceptance gates. [arXiv 2610.06798v1](https://arxiv.org/html/2610.06798v1)
- Digest relevance and boundary: The nominal 80 neural-model rollouts are 8 training seeds times 10 rollout seeds, all trained on one master trajectory; all models except the neural SDE receive oracle noise, and two divergent reservoir rollouts are omitted. [arXiv 2610.06798v1](https://arxiv.org/html/2610.06798v1) Calibration is partly adaptive: the susceptibility band pools scored true realizations, and the full-record SINDy positive control replaced a shorter fit after results were seen; non-rejection by Fisher's test is not proof of equivalence. [arXiv 2610.06798v1](https://arxiv.org/html/2610.06798v1) This is a mode/response diagnostic on one noisy toy system and one forcing-observable pair, not a certified resolvent or pseudospectral analysis; prospective use needs frozen independent calibration and direct held-out intervention tests. [arXiv 2610.06798v1](https://arxiv.org/html/2610.06798v1)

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

- Current record page: https://arxiv.org/abs/2610.06798
- Versioned PDF: https://arxiv.org/pdf/2610.06798v2
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-06.xml` (SHA-256 `ed1b67f068b08f81f9da057b9a55cd1b34eee9461eaae7ee49237fe03b9becce`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.06798 (captured bytes SHA-256 `bd52046eee365c6beba6c1b454c04e5cff0213c50b5df20afcd8db47584ec0ea`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 233

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

