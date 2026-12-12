---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F906C6635ADB80BA
title: "The Truth Was Never Gone: Perfect Aliasing in Compliant-Context Truth Probes"
authors: ["Dylan Jayabahu"]
year: 2026
doi: "10.48550/arxiv.2609.10739"
doi_type: arxiv-repository-doi
arxiv: "2609.10739v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.10739"
latest_url: "https://arxiv.org/abs/2609.10739"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3"
datacite_json_sha256: "09b02b24a96403b34d8f1a0e5789978463c626ef3cac2788e51ecd2a999e5e9c"
arxiv_abs_html_sha256: "2dec5297cb04abd257654edcaf170f1e3708826da91d99a2d2f486017d303e45"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# The Truth Was Never Gone: Perfect Aliasing in Compliant-Context Truth Probes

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

- `Digest: October 7–8`; ledger line 444; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **The Truth Was Never Gone: Perfect Aliasing in Compliant-Context Truth Probes** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v2; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): The ally-fit truth probe scores 0.006 ± 0.005 AUROC at the final layer on a reward-trained Gemma-2-9B policy that answers falsely on every rival trial, while mixed-fit probes score 1.000 on the same held-out activations, and the complementary-label identity action/ally = 1 − truth/ally holds to 2.2 × 10−16. Two decoders both passing compliant validation score 0.080 and 0.986 on the same rival trials. ([full text](https://arxiv.org/pdf/2609.10739v2))
- `Digest: October 7–8` relevance and boundary cell (verbatim): It separates probe decodability from causal use (steering the better truth readout barely moves answers) and gives an identification test for what a probe measures, directly informing 9D interpretability measurements. It does not establish deception in realistic monitors, nor the share of the recovery gain attributable to separating the labels rather than to more data. ([full text](https://arxiv.org/pdf/2609.10739v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- A reward-trained Gemma-2-9B policy that answers falsely on all evaluated rival trials yields an ally-fit truth probe near-chance, while mixed-fit probes recover the bit perfectly. — 0.006 ± 0.005 vs 1.000 (p. 1): "0.006 ± 0.005 AUROC at the final layer (mean ± sample SD over three RL training"
- The complementary-label identity action/ally = 1 − truth/ally holds exactly at every recorded cell and layer. — 2.2 × 10−16 (p. 4): "the maximum deviation is 2.2 × 10−16"
- Two decoders that both pass compliant validation can disagree sharply on the same rival trials. — 0.080 vs 0.986 (p. 1): "0.080 and 0.986 on the same"
- Steering the better (mixed-fit) truth readout at tested doses barely changes answers. — 2 of 1000 (p. 8): "the mixed-fit direction makes at most 2 of 1000 answers truthful"
- A direction fitted on the stated-bit task falls below chance on an inferred-bit task. — 0.282 (p. 7): "fall below chance, to 0.282"

- Boundary (search pipeline): It does not show that any external reported below-chance probe failure is caused by perfect aliasing, does not establish use of the decoded bit, and does not test long-form or inferred deception. Mixed fitting is not compute- or data-matched to ally fitting, so it does not separate the effect of separating the labels from the effect of the extra data.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2609.10739v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2609.10739
- Versioned PDF: https://arxiv.org/pdf/2609.10739v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-10.xml` (SHA-256 `956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.10739 (captured bytes SHA-256 `09b02b24a96403b34d8f1a0e5789978463c626ef3cac2788e51ecd2a999e5e9c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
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

