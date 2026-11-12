---
type: paper
provenance: external-literature
paper_id: PPR-DOI-33CF041DD4CC3B56
title: "OnlyAct: Extracting Action Representations from Foundation Models for World Models"
authors: ["Runjia Li", "Minghao Chen", "Junyu Xie", "Philip Torr", "Andrea Vedaldi", "Tomas Jakab"]
year: 2026
doi: "10.48550/arxiv.2611.14420"
doi_type: arxiv-repository-doi
arxiv: "2611.14420v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14420"
latest_url: "https://arxiv.org/abs/2611.14420"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-11-11
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "94543dba32b6eb9e1d2582940bb8ea3d80521bd654aecf805e29228c631e4e9d"
datacite_json_sha256: "17e890e313f97d44cb40a2507f2d51ba2982a1ece10e228633f329406171b7c7"
arxiv_abs_html_sha256: "4d6641f34ca93d069b2da05a60f57b384892195576229a090705b95ff65e1bbb"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# OnlyAct: Extracting Action Representations from Foundation Models for World Models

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

- `Digest: November 11`; ledger line 208; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **OnlyAct: Extracting Action Representations from Foundation Models for World Models** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): On 13 benchmarks, contrastive adaptation lifts average linear-probe action R2 from 0.347 for the frozen V-JEPA 2 encoder to 0.490, above the 0.211 of the strongest retrained latent-action model, while held-out LPIPS, where higher means less scene information recoverable, rises from 0.275 to 0.304. It gives the best Transfer Dir on all five world-model settings, beating DreamDojo by +0.03 to +0.13 and reaching 0.917 against 0.803 on LIBERO. ([full text](https://arxiv.org/pdf/2611.14420v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The three-axis probe protocol can decide between action representations before paying for world-model training, which is a decision-relevant measurement rather than a description. But scene invariance is a decoder's failure to reconstruct, and every world-model number is a single run, so this is not yet a closed-loop control result. ([full text](https://arxiv.org/pdf/2611.14420v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Contrastive adaptation raises average action-probe accuracy above every annotation-free latent-action baseline and the frozen encoder. — Average R2 0.490 versus 0.211 for the strongest latent-action model and 0.347 for frozen V-JEPA 2; best on 11 of 13 benchmarks. (p. 8): "OnlyAct captures more expressive and discriminative action dynamics than
the baselines on 11 of the 13 benchmarks, raising the average R2 from 0.211 for the strongest
latent-action model to 0.490."
- Scene leakage after adaptation matches the latent-action models and is lower than the frozen encoder's. — Average held-out LPIPS 0.304 versus 0.275 for frozen V-JEPA 2, where higher means less scene information recoverable. (p. 8): "the frozen V-JEPA 2 embedding leaks the most scene information (average LPIPS 0.275). With contrastive adaptation, however, OnlyAct matches the scene invariance of latent-action models, attaining
the highest average LPIPS (0.304)"
- OnlyAct gives the best action-transfer direction of the compared representations on all five world-model settings. — +0.03 to +0.13 over DreamDojo; LIBERO Transfer Dir 0.917 versus 0.803. (p. 9): "The results in Table 3 show that OnlyAct achieves the best Transfer Dir on all five evaluation settings,
improving over DreamDojo by +0.03 to +0.13, including on RLBench and nuScenes, which are
unseen by our encoder"
- The representation gives the most controllable fine-tuned world model on all four domains. — nuScenes Follow 0.928 versus 0.722; on Habitat the Control gain is within noise. (p. 9): "As shown in Table 4, OnlyAct yields the most controllable world model on all four domains, with
the largest gain on nuScenes (Follow 0.928 vs. 0.722); on Habitat, the Control gain is within noise."
- Adaptation and world-model training are cheap by the standards of video world models. — Encoder adaptation about 1.5 GPU-hours on one RTX 4090; each world model about 5 GPU-hours. (p. 18): "Encoder adaptation takes about 1.5 GPU-hours on an RTX 4090."

- Boundary (search pipeline): Does not establish a closed-loop control benefit: evaluations are offline probes, decoder leakage and short autoregressive generations, and real-action control needs a labeled alignment set. Single training runs mean the reported transfer gaps carry no training-run error bar.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.14420v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.14420
- Versioned PDF: https://arxiv.org/pdf/2611.14420v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-32.xml` (SHA-256 `94543dba32b6eb9e1d2582940bb8ea3d80521bd654aecf805e29228c631e4e9d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14420 (captured bytes SHA-256 `17e890e313f97d44cb40a2507f2d51ba2982a1ece10e228633f329406171b7c7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 208

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

