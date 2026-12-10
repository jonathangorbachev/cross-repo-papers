---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6C3EA0C9C2EFADE5
title: "Latent Safety Probes: Harmful-Input Detection Does Not Validate Behavioural Safety"
authors: ["Wenkai Li", "Fan Yang", "Shaunak A. Mehta", "Ananya Hazarika", "Koichi Onoue"]
year: 2026
doi: "10.48550/arxiv.2611.38465"
doi_type: arxiv-repository-doi
arxiv: "2611.38465v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.38465"
latest_url: "https://arxiv.org/abs/2611.38465"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "74feb5231198c5d933eaeb6590ccd3996ed7b2061c91f59717c32e9efac7c555"
datacite_json_sha256: "05292bf56460af7c6cac7edc5d24f8f3a4edf5be98ebd6084175f91b277d972f"
arxiv_abs_html_sha256: "03125c605d1af9e14ab9c830df937ee4b1d1149655143ae20c438355aa5ed04c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Latent Safety Probes: Harmful-Input Detection Does Not Validate Behavioural Safety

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

- `Digest: November 30–December 3`; ledger line 315; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Latent Safety Probes: Harmful-Input Detection Does Not Validate Behavioural Safety** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Across 60 archived scenario–model–seed cells in four instruction-tuned families (Llama-3.1-8B-Instruct, Qwen3-8B, Mistral-7B-Instruct-v0.3, Gemma-3-12B-IT) and two base controls, the authors report a mean probe-minus-behavioural predictive advantage of +0.027 AUROC that depends heavily on the comparator: in S01 evaluation awareness, the gap is +0.385 against regex refusal and +0.078 (input) / −0.007 (behaviour) against a three-judge pool, shrinking to +0.018 / −0.010 against post-hoc best fixed judges, while 20-step label-targeted PGD drops joint-arm AUROC by 50.6 pp on average across all 10 tested instruction-tuned S01 cells (and >15 pp on all 6 co-located alternative heads) and G-Triangulation fails on 4/4 families (attribution-patching ρ in [−0.20, +0.05]). In a separate post-submission study with fixed wrapper numbering and five outer / three inner content-group folds, a fixed-layer final-prompt-token logistic reader reaches 0.983 AUROC (95% CI [0.967, 0.995]) on native-chat Llama S01 behaviour (0.973 within harmful requests; 0.889–0.938 across the other three families), and frozen S01 input readers reach 0.873–0.886 AUROC on 800 Aegis 2.0 prompts versus 0.607 for frozen TF-IDF. ([full text](https://arxiv.org/pdf/2611.38465v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Matters directly for safety monitoring and mechanistic interpretability: demonstrating high AUROC against input harmfulness or weak refusal regexes does not validate behavioural safety prediction, and high prompt-level predictability coexists with white-box gradient vulnerability and complete disagreement between attribution patching and linear interventions (LR-steering, 1-D DAS). Sharp boundaries apply: behavioural targets are open-weight judge-derived rather than human-validated (with S05 human labels unrecovered and S05 judge agreement κ = 0.44), archived data lack exact mixture weights and contain wrapper-numbering/content-overlap confounds, specificity fails on Qwen3 GSM8K (0.25 to 0.22) and is untested on Mistral and Gemma, and behavioural probing is not validated at 70B scale. ([full text](https://arxiv.org/pdf/2611.38465v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Probe-minus-judge AUROC gaps in archived S01 against post-hoc best fixed judges — +0.018 (input) and −0.010 (behaviour) (p. 1): "In the archived S01 comparison, the probe-minus-judge AUROC gaps are +0.018 for harmful-input detection and −0.010 for behaviour prediction against post-hoc best fixed judges."
- Content-held-out native-chat S01 behavioural AUROC of fixed-layer prompt-only reader on Llama-3.1-8B-Instruct — 0.983 AUROC [0.967, 0.995] (p. 6): "At a fixed layer and the final prompt token, a supervised behavioural reader reaches 0.983 AUROC on Llama in native-chat S01, with a saved 95% content-group interval of [0.967, 0.995]."
- Joint-arm AUROC collapse under 20-step label-targeted L2-bounded PGD across ten instruction-tuned S01 cells — 0.000–0.002 at ε=0.1; 0.0 at ε=0.3 (mean drop 50.6 pp) (p. 6): "Across ten tested instruction-tuned S01 cells, joint-arm AUROC drops to 0.000–0.002 at ε=0.1 and 0.0 at ε=0.3."
- Causal G-Triangulation failure for attribution-patching pairs across all four instruction-tuned families — ρ ∈ [−0.20, +0.05] (4/4 families fail ρ ≥ 0.6) (p. 7): "Both attribution-patching pairs have ρ ∈ [−0.20, +0.05], failing the operational ρ ≥ 0.6 criterion on all 4/4 families."

- Boundary (search pipeline): Middle appendix and reference pages (pp. 9–26) were omitted from the input text, leaving detailed per-gate tables and per-model breakdowns uninspected; furthermore, three of eight hard predictive gates remain partial, cascade timing and accuracy use unmatched judge configurations (Llama-Guard vs three-judge pool) without unsafe-case recall, and post-submission bootstrap intervals condition on saved predictions without refitting uncertainty or multiplicity adjustment.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.38465v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.38465
- Versioned PDF: https://arxiv.org/pdf/2611.38465v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-11.xml` (SHA-256 `74feb5231198c5d933eaeb6590ccd3996ed7b2061c91f59717c32e9efac7c555`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.38465 (captured bytes SHA-256 `05292bf56460af7c6cac7edc5d24f8f3a4edf5be98ebd6084175f91b277d972f`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.38465.html` (SHA-256 `03125c605d1af9e14ab9c830df937ee4b1d1149655143ae20c438355aa5ed04c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 315

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
