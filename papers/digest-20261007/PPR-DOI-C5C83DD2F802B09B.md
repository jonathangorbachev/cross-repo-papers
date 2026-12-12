---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C5C83DD2F802B09B
title: "Transmission Factors for Lossy Compression of PDE Training Data: Measuring What Reaches a Trained Operator"
aliases: ["Lossy Compression of PDE Training Inputs: Field Reconstruction Error Does Not Order the Cost to a Trained Operator"]
authors: ["Huy Hoang Le"]
year: 2026
doi: "10.48550/arxiv.2610.06095"
doi_type: arxiv-repository-doi
arxiv: "2610.06095v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2610.06095"
latest_url: "https://arxiv.org/abs/2610.06095"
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
digest_date: October 7
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
title_revised_since_digest: true
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "1139e6ac5688e31c961497036947efee9ca1563a16c3433364a0723f5aaf9853"
datacite_json_sha256: "086036c4956091a9165066fdc53ed2c28e6a138b8527de016da34838f67657be"
arxiv_abs_html_sha256: "32c0ef64be79fa63f0fc35962708e4a9d2e88a368f786680d916fd795b9847f2"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Transmission Factors for Lossy Compression of PDE Training Data: Measuring What Reaches a Trained Operator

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

- `Digest: October 7`; ledger line 409; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **Lossy Compression of PDE Training Inputs: Field Reconstruction Error Does Not Order the Cost to a Trained Operator** · P2
- `Digest: October 7` status/evidence cell (verbatim): Revision; v2; targeted full text
- `Digest: October 7` finding cell (verbatim): Le reports that field reconstruction error fails to order downstream operator cost across PDE datasets: it inverts 36 of 104 across-family cost comparisons while a forward-pass transmission probe inverts 12, and two families with bit-identical initial conditions differ by 3.0x downstream at identical field error (0.25 bits per value, 128x compression). The probe nominates candidate rates of 0.1217-0.4080 bits per value at a 10% tolerance at 2.7-8.0x less compute than training sweeps, though the back-check finds those rates in error by up to a factor of two in stored bits. ([full text](https://arxiv.org/pdf/2610.06095v2))
- `Digest: October 7` relevance and boundary cell (verbatim): A transferable audit for objective mismatch between data-side proxies and learner benefit, with pre-registration and inversion counting 9D can reuse - but established only for PDE operator learners and input-side compression, with the failure claim itself restricted to across-dataset orderings. ([full text](https://arxiv.org/pdf/2610.06095v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Field reconstruction error inverts 36 of 104 across-family cost comparisons, where the forward-pass probe inverts 12. — 36 of 104 (p. 1): "For operators trained with mean
squared error it inverts 36 of 104 cost comparisons across datasets, where a probe built
from the same forward passes inverts 12."
- Two families with bit-identical initial conditions (verified by hashing) differ 3.0x downstream at identical field error. — 3.0× (p. 6): "The first two rows share their inputs bit for bit, and so their field error, and differ
by 3.0× downstream."
- At a ten per cent tolerance the probe nominates 0.1217/0.1647/0.4080 bits per value on Burgers/Darcy/reaction-diffusion, i.e. 263x/194x/78x compression, none on advection. — 0.1217 bits per value (p. 2): "0.1217 bits per value on Burgers, 0.1647 on Darcy and 0.4080 on reaction–diffusion
at a ten per cent tolerance, which is 263, 194 and 78 times compression"
- Sweeping an eight-rate curve by training costs 2.69 GPU-hours per family vs 0.34-1.01 for the probe-based sweep. — 2.69 GPU-hours (p. 8): "Sweeping an eight-rate curve by training costs 2.69 GPU-hours
per family on the hardware used here; the probe curve costs 0.34, and 1.01 with two rates
additionally validated by training, so the saving is between 2.7 and 8.0× (Appendix L)."
- Of 38 pre-registered bars, 15 were missed, including both separation bars under changed training objectives (relative-L2 physical field: 20 inversions vs the probe's 11). — 15 were missed (p. 3): "Of 38 bars pre-registered
before the runs that scored them, 15 were missed, including both bars that required
the separation to survive a change of training objective: under the reference relative-L2
recipe it falls to 20 inversions against the probe’s 11 (Section 11)."
- The probe's calibration is specific to codec/families/architecture (three pre-registered tests bound it); only the ordering transfers. — calibration is specific (p. 11): "The probe’s calibration is specific to the codec, the families and
the architecture it was measured on, and three pre-registered tests bound it."

- Boundary (search pipeline): Does not establish anything about LLM/VLA learners or other data modalities; the probe cannot see target corruption by construction. The authors explicitly restrict the failure claim to across-dataset ordering (within a dataset field error remains reliable, and their own within-family arms can be ordered correctly). Only rank ordering of the probe survives; magnitude calibration does not transfer across codecs or architectures, and nominated rates carry up to 2x error in stored bits.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.06095v3` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.06095
- Versioned PDF: https://arxiv.org/pdf/2610.06095v3
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-02.xml` (SHA-256 `1139e6ac5688e31c961497036947efee9ca1563a16c3433364a0723f5aaf9853`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.06095 (captured bytes SHA-256 `086036c4956091a9165066fdc53ed2c28e6a138b8527de016da34838f67657be`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 409

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

