---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E60DCC8BB6C1B66E
title: "Sanity Checks for Attention Surgery: Null Models and Matched Interventions for Representation-Motivated Design"
authors: ["Basavaraj R M", "Aryan Bharat Kumar"]
year: 2026
doi: "10.48550/arxiv.2611.13543"
doi_type: arxiv-repository-doi
arxiv: "2611.13543v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13543"
latest_url: "https://arxiv.org/abs/2611.13543"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5"
datacite_json_sha256: "d6bf1be151f90b2ae00c4fd81e1a1ff72753ac620f0c9dde2e1a72cd7e75bfc8"
arxiv_abs_html_sha256: "e57344a329922e770a18b4b99041d8a34f43767a30203026df344b68e9395d49"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Sanity Checks for Attention Surgery: Null Models and Matched Interventions for Representation-Motivated Design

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

- `Digest: November 11`; ledger line 292; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Sanity Checks for Attention Surgery: Null Models and Matched Interventions for Representation-Motivated Design** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): Across nine multi-head models (5,408 heads, 124M to 6.9B parameters) an earlier-position null accounts for 48.1% to 63.1% of head-value cosine alignment, and in a preregistered 3-arm by 8-seed factorial at 399 900 672 tokens per run self-directed removal lowers validation loss by 0.0029 nats (Holm p = 0.0023) while a fixed arbitrary rank-one direction does not differ from baseline (+0.0011 nats, p = 0.197). ([full text](https://arxiv.org/pdf/2611.13543v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The trained result is one 50.9M-parameter model at 4.0 × 10^8 tokens per run, and the paper states that its control differs in projected norm and in per-token versus static projection, so the gain is not evidence that removing the aligned component helps at the scales 9D would use. Its value is the gate — noise floor, geometric null, matched direction — that any 9D internal measurement should pass before it changes a data or architecture decision. ([full text](https://arxiv.org/pdf/2611.13543v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- An earlier-position causal null accounts for much of the head-value cosine alignment, and this persists at billion-parameter scale. — 48.1% to 63.1% of cos(y_i, v_i) across the nine multi-head models; at 6.9B, 58.1% (0.198 of 0.340) (p. 2): "Across the multi-head ladder, the earlier-position null accounts for 48.1% to 63.1% of cos(yi , vi ). Even at 6.9B parameters, 58.1% of the alignment (0.198 of 0.340) remains attributable to the null"
- Self-directed removal lowers validation loss against baseline in the eight-seed paired factorial. — −0.002924 nats, 95% CI [−0.003967, −0.001709], t = −4.67, Holm-corrected p = 0.0023 (p. 6): "The secondary endpoint, XSA versus baseline, is −0.002924 nats with interval [−0.003967, −0.001709], t = −4.67, and Holm-corrected p = 0.0023."
- Split-half reliability of the per-head intervention effect is high in GPT-2 and attenuated in the two small Pythia models, while the structural statistic is near-perfectly reliable in all three. — r∆ = 0.795 (GPT-2), 0.419 (Pythia-160M), 0.531 (Pythia-410M); rstat 0.991–0.997 (p. 4): "Under the Check 0 thresholds, the behavioural effect is reliable in GPT-2 (r∆ = 0.795) and attenuated in Pythia-160M (0.419) and Pythia-410M (0.531; Table 1)."
- Under grouped-query attention the alignment is specific to each head's own key–value group and reverses across groups. — +0.2415 within group vs −0.1876 across groups (14 query heads over 2 key–value heads) (p. 7): "For Qwen2.5-0.5B (14 query heads over 2 key–value heads), own-group excess is +0.2415 and neighbouring-group excess is −0.1876."
- Which structural statistic tracks its own intervention is model-dependent: the raw self-cosine correlation is positive in GPT-2 and near zero in Pythia-410M. — raw +0.462 and adjusted +0.519 (GPT-2) vs adjusted −0.034 (Pythia-410M) (p. 5): "GPT2 has a raw correlation of +0.462 and an adjusted value of +0.519; Pythia-410M has an adjusted value of −0.034, close to zero."
- A self-specific fraction is not comparable across studies unless the sequence length is reported. — 0.235 at 64 tokens vs 0.412 at 1024 (GPT-2 self-specific fraction) (p. 9): "What the sweep does show is that a self-specific fraction quoted without a length is not comparable across studies: the same GPT-2 gives 0.235 at 64 tokens and 0.412 at 1024."

- Boundary (search pipeline): Does not establish that self-attention removal helps at scales above 50.9M parameters, that the gain is due to direction rather than projection magnitude, or that a large cosine alignment implies redundancy in a frozen model; the geometric null covers earlier-position values only, not all sources of anisotropy.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13543v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13543
- Versioned PDF: https://arxiv.org/pdf/2611.13543v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-29.xml` (SHA-256 `15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13543 (captured bytes SHA-256 `d6bf1be151f90b2ae00c4fd81e1a1ff72753ac620f0c9dde2e1a72cd7e75bfc8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 292

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

