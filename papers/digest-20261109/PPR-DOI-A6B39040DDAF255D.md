---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A6B39040DDAF255D
title: "CLAW: Continuous Latent Action World Models via Adversarial Regularization"
authors: ["Tewodros Ayalew", "Samuel Wheeler", "Matthew Jeung", "Xiao Zhang", "Andre de la Cruz Arce", "Kaylene Stocking", "Michael Maire", "Matthew R. Walter"]
year: 2026
doi: "10.48550/arxiv.2606.04130"
doi_type: arxiv-repository-doi
arxiv: "2606.04130v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.04130"
latest_url: "https://arxiv.org/abs/2606.04130"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: 2026-11-09
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803"
datacite_json_sha256: "a670d9fe96f9397897e0227c367c62663f5d38f827365efa045e15800290c10d"
arxiv_abs_html_sha256: "de6cf204c60de5c41254cfc37e8c4d12afb4b4fc34b854c583e34ef328307500"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# CLAW: Continuous Latent Action World Models via Adversarial Regularization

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

- `Digest: November 9`; ledger line 270; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **CLAW: Continuous Latent Action World Models via Adversarial Regularization** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): CLAW's latent-action policy reaches 86.0% wood harvest on Crafter against 43.5% for AdaWorld and 35.5% for LAPO (200 seeds per task), and its diffusion world model plans to 68.33% success on Crafter against 61.67% for CoMo, while the no-adversarial ablation falls to 26.67%. ([full text](https://arxiv.org/pdf/2606.04130v2))
- `Digest: November 9` relevance and boundary cell (verbatim): A directly comparable latent world model and a reusable action-specificity test for 9D's world-model work, but no measurement of per-datapoint value and no real-robot planning. ([full text](https://arxiv.org/pdf/2606.04130v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Latent-action policy learning is evaluated with 200 random environment seeds per task. — 200 evaluation seeds per task (p. 6): "is evaluated over 200 random environment seeds per task."
- On OGBench Push Button, AdaWorld is slightly better than CLAW. — AdaWorld 16.5% vs CLAW 15.0%, n=200 (p. 6): "Push Button (16.5% vs. 15.0% for CLAW, n=200)."
- Real-robot latent-action pretraining gives the clearest gain on the harder Push Ramen task. — +0.20 normalised progress over Scratch (p. 6): "CLAW achieves the
highest score on both tasks, with the clearest margin on the harder Push Ramen task, where it
improves over Scratch by 0.20."
- Visual planning succeeds on more VP2 tasks than any baseline. — best on 4 of 6 tasks (p. 8): "CLAW achieves the highest success rate on four of the six tasks."
- Planning on Crafter and Procgen wins three of four tasks and the best average. — best on 3 of 4 tasks (p. 8): "CLAW achieves the best performance on three of the four tasks and attains
the highest average success rate overall."
- The no-adversarial ablation has lower leakage because its world model barely uses the latent, not because the latent is cleaner. — lower leakage on 3 environments with low delta-t PSNR (p. 9): "CLAW w/o Adv reports lower leakage than CLAW on three environments, but this is only
because its world model predictions depend only weakly on the inferred latent actions"

- Boundary (search pipeline): Does not establish that latent-action pretraining beats action-labelled pretraining at matched data or compute, because no such matched arm exists. Does not establish real-robot planning, since planning is evaluated only in simulation, and does not show that the adversarial term is responsible for the imitation or real-robot gains it reports.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2606.04130v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2606.04130
- Versioned PDF: https://arxiv.org/pdf/2606.04130v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-05.xml` (SHA-256 `1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.04130 (captured bytes SHA-256 `a670d9fe96f9397897e0227c367c62663f5d38f827365efa045e15800290c10d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 270

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

