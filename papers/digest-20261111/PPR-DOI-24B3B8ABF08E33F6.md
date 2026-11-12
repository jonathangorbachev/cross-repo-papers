---
type: paper
provenance: external-literature
paper_id: PPR-DOI-24B3B8ABF08E33F6
title: "Tracing Psychometric Inference in Large Language Models"
authors: ["Chih-Hao Hsu", "Feng-Chun B. Chou", "Pin-Hao A. Chen"]
year: 2026
doi: "10.48550/arxiv.2611.12937"
doi_type: arxiv-repository-doi
arxiv: "2611.12937v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12937"
latest_url: "https://arxiv.org/abs/2611.12937"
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
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8"
datacite_json_sha256: "6566d68009c6d9f3647645c3d97a306957304efc7841524dd5c8de92745874b3"
arxiv_abs_html_sha256: "3bbf640ba193251e44102d3445185451e6e3d7aaedef669ae463c912a48b0f30"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Tracing Psychometric Inference in Large Language Models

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

- `Digest: November 11`; ledger line 290; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: November 11` paper/priority cell (verbatim): **Tracing Psychometric Inference in Large Language Models** · P1 †
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): Across 14 Llama 3 and Qwen 2.5 variants (0.5B-14B, base and instruct) and N = 272 respondents, activation-probe slopes span 1.38-1.77 while behavioral slopes span 0.52-1.53, and contrastive-direction geometry reaches Mantel r = 0.66 in Qwen 14B Instruct but stays ≤ 0.14 across the seven base variants. A synthetic pipeline control shows ridge probing inflates slopes (about 1.5 at SNR = 0.1 versus 1.05 at SNR = 10), and after proxy-based subtraction adjusted slopes still correlate with behavior at r = 0.88 (p = 0.002), while geometry strength correlates with behavioral amplification at r = 0.68 (p = 0.008). ([full text](https://arxiv.org/pdf/2611.12937v1))
- `Digest: November 11` relevance and boundary cell (verbatim): It gives 9D a calibrated caution that a decodable direction or an aligned matrix is not evidence of use and that ridge probes can manufacture a slope gap, but its cross-model association is correlational across two related families and its steering runs do not establish mediation. It therefore does not show that a geometry measurement would improve a training decision. ([full text](https://arxiv.org/pdf/2611.12937v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Contrastive-direction geometry aligns with the human subscale matrix in larger instruct variants but not in base variants under this assay. — Mantel r 0.37 (Llama 8B Instruct), 0.42 (Qwen 7B Instruct), 0.66 (Qwen 14B Instruct); all seven base variants at 0.14 or below (p. 5): "Llama 8B Instruct achieves Mantel r = 0.37, Qwen 7B Instruct r = 0.42, and Qwen 14B Instruct r = 0.66."
- Activation-probe slopes vary substantially less across models than the behavioural slopes they are meant to track. — probe slopes 1.38-1.77 versus behavioural slopes 0.52-1.53 across nine models (p. 7): "The central finding is that activation-probe slopes vary substantially less than behavioral slopes (1.38–1.77 vs 0.52–1.53)."
- Representational geometry strength is associated with behavioural amplification across the 14 variants. — r = 0.68 (p = 0.008); partial r = 0.69 controlling log size; leave-one-model-out range [0.58, 0.74] (p. 8): "Across all 14 variants, representational Mantel r correlates with behavioral subscale slope at r = 0.68 (p = 0.008; Fig. 6)."
- A synthetic control shows the ridge pipeline itself inflates recovered slopes at low signal-to-noise ratio. — about 1.05 at SNR = 10 versus about 1.5 at SNR = 0.1, with Mantel r above 0.97 throughout (p. 7): "recovered slope is ≈ 1.05 at SNR = 10 but ≈ 1.5 at SNR = 0.1 (Fig. 5A)"
- After subtracting the proxy-based synthetic baseline, adjusted slopes still correlate with behavioural slope. — adjusted slopes span -0.09 to +0.66 and correlate r = 0.88 (p = 0.002) with behaviour (p. 7): "Proxy-adjusted slopes (observed − baseline) span −0.09 to +0.66."

- Boundary (search pipeline): It does not show that the measured directions mediate the cross-persona answers: steering is exploratory and the authors say so. The geometry-behaviour association is correlational across two related families, and the size of readout attenuation depends on an SNR proxy taken from a different pipeline, so the adjusted magnitudes are not identified.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.12937v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.12937
- Versioned PDF: https://arxiv.org/pdf/2611.12937v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-27.xml` (SHA-256 `de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12937 (captured bytes SHA-256 `6566d68009c6d9f3647645c3d97a306957304efc7841524dd5c8de92745874b3`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 290

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

