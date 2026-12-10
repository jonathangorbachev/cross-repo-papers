---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C1CCC41B6DDEFD12
title: "A Spectral Perspective on Catastrophic Forgetting"
authors: ["Mahdi Kallel", "Nour Jamoussi", "Johannes Tölle", "Marios Kountouris", "Carlo D'Eramo"]
year: 2026
doi: "10.48550/arxiv.2611.38717"
doi_type: arxiv-repository-doi
arxiv: "2611.38717v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.38717"
latest_url: "https://arxiv.org/abs/2611.38717"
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
digest_date: 2026-12-03
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b"
datacite_json_sha256: "8202c428b570c7a9d9742807526fa870643c7020835cd4d1108d996a230db17c"
arxiv_abs_html_sha256: "cb931864f684ebe9a9d2bdcb4c16f336a8bcb776b190943c086f7fbdc39b7587"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# A Spectral Perspective on Catastrophic Forgetting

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

- `Digest: November 30–December 3`; ledger line 493; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **A Spectral Perspective on Catastrophic Forgetting** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Across four-task sequential training from scratch (5 seeds each) in an MLP on MimicGen, ResNet-18 on CIFAR-100 splits, and GPT-2 on four text domains, the authors report that undoing edge-involving weight displacements (outside the Marchenko-Pastur bulk) impairs the newly learned task more than rank-matched bulk removal at every stage (and in 11 of 12 stages at equal energy) while lowering earlier-task loss in 16 of 18 comparisons, and that 97% (MLP, ResNet-18) and 81% (GPT-2) of T1 edge modes remain in the edge after T4. Before training on a new task begins, incoming inputs and errors already favor the inherited upper edge in at least 90% of hidden matrices across every boundary and seed (pooled input/error projection ratios vs bulk of 10.6/4.3 in MLP, 6.3/2.5 in ResNet-18, and 12.2/6.8 in GPT-2), and protecting accumulated edge directions during pretrained GPT-2 fine-tuning across four classification tasks yields a final WebText loss rise of 0.24 nats per token (0.26 with upper-edge-only protection) while keeping new-task exact-label accuracy within one percentage point across configurations. ([full text](https://arxiv.org/pdf/2611.38717v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Provides a weight-spectrum mechanism for continual learning and post-training interference: incoming inputs and backward errors inherently project onto inherited Marchenko-Pastur upper-edge directions before training begins, explaining why later updates overwrite prior knowledge even without data replay. Scoped to four-task sequences over 5 seeds in an MLP, ResNet-18 (both task-incremental multi-head), and GPT-2 with input layers, normalization scales, and non-head biases frozen after T1, and with Section 4.3 main text and Table 2 omitted from the visible excerpt. ([full text](https://arxiv.org/pdf/2611.38717v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Even after rescaling removals to equal Frobenius energy, edge-involving removal impairs the newly learned task more than bulk-involving removal in nearly all stages. — 11 of 12 stages (p. 5): "At equal energy, edge removal still damages the newly learned task more in 11 of 12 stages and generally leaves earlier tasks with lower loss than bulk removal (Appendix D.1)."
- Most T1 edge modes tracked via Hungarian matching remain in the spectral edge through the end of four-task training. — 97% (MLP, ResNet-18), 81% (GPT-2) (p. 7): "Counting every hidden matrix over five seeds, the edge still holds 97% of its T1 modes after T4 in ResNet-18 and in the MLP, and 81% in GPT-2, and it grows with every task (Appendix D.3)."
- Before new-task training begins, incoming inputs and errors project more strongly onto the inherited upper edge than the bulk in almost all hidden matrices. — >= 90% of hidden matrices (inputs 100%; errors 90%-100%) (p. 41): "The inputs and errors of the task yet to be learned favor the upper edge in at least 90% of hidden matrices, counted at every task boundary and in every seed (Table 3)."
- During sequential fine-tuning of pretrained GPT-2 on four classification datasets, protecting both edges reduces final WebText forgetting relative to upper-edge-only protection. — 0.24 vs 0.26 nats per token WebText loss rise (p. 46): "In GPT-2 fine-tuning, adding the lower edge reduces the WebText loss rise from the second task onward in every seed, with a final rise of 0.24 nats per token against 0.26 under upper-edge protection."

- Boundary (search pipeline): Experiments freeze the input layer, normalization scales, and non-head biases from T2 onward (and throughout pretrained GPT-2 fine-tuning), preventing assessment of forgetting or plasticity interactions in those layers; MLP and ResNet-18 use task-incremental separate output heads; in GPT-2 feed-forward up-projections, incoming inputs also project strongly onto the few lower-edge modes (up to 38x bulk); and Section 4.3 main text, Table 2, and Appendices A-D.5 (pages 11-36) were omitted in the provided text excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.38717v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.38717
- Versioned PDF: https://arxiv.org/pdf/2611.38717v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-12.xml` (SHA-256 `58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.38717 (captured bytes SHA-256 `8202c428b570c7a9d9742807526fa870643c7020835cd4d1108d996a230db17c`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.38717.html` (SHA-256 `cb931864f684ebe9a9d2bdcb4c16f336a8bcb776b190943c086f7fbdc39b7587`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 493

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
