---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FE4CBDB0481F7F21
title: "Proximal Preference Optimization: A Unified Framework for Stable and Reward-Free Alignment"
authors: ["Qisai Liu", "Zhanhong Jiang", "Zahid Hasan", "Soumik Sarkar"]
year: 2026
doi: "10.48550/arxiv.2611.10785"
doi_type: arxiv-repository-doi
arxiv: "2611.10785v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10785"
latest_url: "https://arxiv.org/abs/2611.10785"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed"
datacite_json_sha256: "53e46c12a08edbd216e75e4d9a87b9b069b791f77eb6284d42fe7918006caa5a"
arxiv_abs_html_sha256: "6a295f2cc1da123b8af4f1ee70767e207dd7c927db1ae8ad0994ef6bd8fee88c"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Proximal Preference Optimization: A Unified Framework for Stable and Reward-Free Alignment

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

- `Digest: November 10`; ledger line 476; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Proximal Preference Optimization: A Unified Framework for Stable and Reward-Free Alignment** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): P2O and PKTO add PPO-style clipping to the DPO and KTO margins and, on 400 training and 100 evaluation pairs per benchmark, PKTO reaches 0.593 accuracy on HH-RLHF with GPT-2 (125M) at token-mean KL 0.409, against DPO's 0.560 at KL 1.125 and KTO's 2.764. P2O scores 0.85 on Orca with GPT-2 (125M) where DPO reaches 0.80, but falls to 0.63 on Orca with GPT-2-Medium where DPO reaches 0.77. ([full text](https://arxiv.org/pdf/2611.10785v1))
- `Digest: November 10` relevance and boundary cell (verbatim): The accuracy numbers are the model's own implicit-reward ranking on 100 held-out pairs with no seeds or variance reported, so they measure self-consistency with the learned reward rather than human preference. Treat the KL reduction as a stability property of the clipped surrogate on three small models, not as evidence about alignment durability or reward hacking at deployment scale. ([full text](https://arxiv.org/pdf/2611.10785v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- PKTO has the highest accuracy in the GPT-2/HH-RLHF stability comparison, at the lowest token-mean KL. — Table III: PKTO accuracy 0.593, reward margin 0.343, token-mean KL 0.409; DPO 0.560/0.329/1.125; KTO 0.527/0.396/2.764; P2O 0.547/0.459/0.871. (p. 5): "Based on Table III PKTO achieves
the highest accuracy (0.593)"
- P2O leads on Orca at the smallest scale. — GPT-2 (125M), Orca column of Table II: P2O 0.85, PKTO 0.82, DPO 0.80, KTO 0.69, IPO 0.59. (p. 5): "On GPT-2 (125M) with
Orca, P2 O achieves 0.85 accuracy, well above DPO (0.80), IPO
(0.59), and KTO (0.69)."
- The ordering reverses at 355M on Orca, where DPO beats P2O. — GPT-2-Medium (355M), Orca: PKTO 0.80, DPO 0.77, KTO 0.65, P2O 0.63. (p. 5): "Notably, PKTO scales better
than P2 O: on GPT-2-medium (355M), PKTO reaches 0.80 on
Orca vs. P2 O’s 0.63"
- Clipping rather than the KL penalty is what prevents drift in the component ablation. — GPT-2/HH-RLHF, P2O ablation: NoClip accuracy ≈ 0.48, margin ≈ 3.7, KL ≈ 60.9; NoKL accuracy ≈ 0.59 with KL ≈ 0.92; full P2O accuracy ≈ 0.56 with KL ≈ 0.79. (p. 6): "When clipping is disabled (NoClip), accuracy drops to ≈ 0.48 and margin becomes
large (≈ 3.7), while KL rises sharply (≈ 60.9)."
- Three proximal steps are best and five collapse. — Accuracy 0.51 at K = 1 and 0.56 at K = 3, then a collapse at K = 5 with margin and KL above 60. (p. 6): "Accuracy in Figure 3a improves from
K = 1(0.51) to K = 3(0.56) but then collapses at K = 5,
accompanied by an explosion of margin and KL (> 60)."

- Boundary (search pipeline): Does not establish that clipping improves any behavioural safety property; it shows different KL growth and implicit-reward rankings on three benchmarks, with no seed variance reported. The trust-region and convergence results are proved for the clipped surrogate under smoothness and bounded-gradient assumptions, not for the deployed policy. Does not show gains beyond 1B parameters, where the paper says retuning is needed.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.10785v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.10785
- Versioned PDF: https://arxiv.org/pdf/2611.10785v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-21.xml` (SHA-256 `36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10785 (captured bytes SHA-256 `53e46c12a08edbd216e75e4d9a87b9b069b791f77eb6284d42fe7918006caa5a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 476

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

