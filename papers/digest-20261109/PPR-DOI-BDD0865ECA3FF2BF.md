---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BDD0865ECA3FF2BF
title: "Signals Are Present, Predictions Fail: Probing Diagram Representations in Large Vision-Language Models"
authors: ["Haruto Yoshida", "Keito Kudo", "Yoichi Aoki", "Ryota Tanaka", "Itsumi Saito", "Keisuke Sakaguchi", "Kentaro Inui"]
year: 2026
doi: "10.48550/arxiv.2603.02865"
doi_type: arxiv-repository-doi
arxiv: "2603.02865v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2603.02865"
latest_url: "https://arxiv.org/abs/2603.02865"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: "arxiv-preprint; journal-ref: Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing (2026), pp. 61160-61197"
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CL", "cs.CV"]
primary_category: "cs.CL"
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d"
datacite_json_sha256: "0e7d1dacb6492efcea7837447cf3b9d88f7f05ac33915e18a449400579cb2934"
arxiv_abs_html_sha256: "2037eae3a315663682f331c6df19ae8e30455fa08805d9c07b7076e9b29e51db"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Signals Are Present, Predictions Fail: Probing Diagram Representations in Large Vision-Language Models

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

- `Digest: November 9`; ledger line 330; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Signals Are Present, Predictions Fail: Probing Diagram Representations in Large Vision-Language Models** · P1
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): Qwen3-VL-8B answers Edge Direction at 53.9% and Multi-hop Path at 55.9% against a 50.0% chance level, yet linear probes decode both, and replacing high-probe-accuracy positions with a dataset-mean vector lowers Node Color accuracy by 78.2 points relative to the matched random-position control at vision-encoder layer 27 while Edge Direction drops by at most 9.1 points at any layer. LoRA fine-tuning then raises Edge Direction to 70.8% with the language model alone while layer-wise decodability stays largely unchanged. ([full text](https://arxiv.org/pdf/2603.02865v2))
- `Digest: November 9` relevance and boundary cell (verbatim): The causal evidence is confined to aspects with above-chance VQA; for Edge Direction and Multi-hop Path the intervention cannot be informative, and the fine-tuning result is one model at rank 4, so probe accuracy is neither necessary nor sufficient evidence that a signal is used. ([full text](https://arxiv.org/pdf/2603.02865v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- VQA is near chance for relational aspects while basic attributes are answered well. — Qwen3-VL-8B: Node Color 95.5% against a 12.5% chance level, Edge Direction 53.9% against 50.0%, Multi-hop Path 55.9% against 50.0% (p. 4): "The model achieved high accuracy on aspects such
as Node Color and Edge Style, while accuracy on
Edge Direction and Multi-hop Path remained
near chance level."
- Signals for the poorly answered relational aspects remain linearly decodable from hidden states. — Edge Direction and Multi-hop Path exceed the probe threshold despite near-chance VQA; Single and Global aspects rise with depth while Multiple aspects stay near threshold in the vision encoder (p. 6): "In particular, for
Edge Direction and Multi-hop Path, the corresponding signals remain linearly decodable despite
low VQA accuracy, revealing a gap between internal signals and model outputs."
- Intervening on high-probe-accuracy positions reduces VQA for basic and count aspects relative to the matched random-position control. — vision-encoder layer 27: Node Color -78.2 points and Node Shape -55.7; language-model layer 0: Node Color -74.5; Edge Direction changes by between -1.1 and -8.3 in the vision encoder and between -2.5 and 0.0 in the language model (p. 8): "For the Single category
and the Edge Color, Edge Style, and Node
Count aspects, we observed a relatively large drop
in accuracy compared with the controlled setting."
- A selective top-50% intervention rescues the Edge Count case that the all-position intervention cannot test. — Edge Count VQA falls by 14.9 to 21.7 points in the vision encoder and by 21.2 and 20.9 at language-model layers 0 and 18, against matched random-position controls (p. 19): "Intervening on
patches with high probing accuracy lowered VQA
accuracy by 14.9 to 21.7 points compared with intervening on the same number of randomly selected
patches."
- LoRA fine-tuning improves the poorly answered relations while layer-wise linear decodability stays largely unchanged. — Edge Direction 53.9% baseline to 70.8% with language-model-only LoRA and 72.7% with vision-plus-language-model LoRA; Multi-hop Path 55.9% to 59.1% and 68.0% (p. 31): "This gap between the improved VQA accuracy
and the unchanged linear decodability suggests that
much of the required signal was already present in
the pre-trained model."
- The same decodability-without-prediction pattern holds on flowcharts. — All 11 aspects are linearly decodable including the Multiple category, while flowchart VQA stays at chance for Out-degree 25.0%, Edge Existence 50.0%, Edge Direction 50.0% and Multi-hop Path 50.0% (p. 8): "Signals for all aspects, including aspects in the Multiple category
that the model struggles with in VQA, were linearly
decodable from these hidden states."

- Boundary (search pipeline): It does not establish that the probed signals are the mechanism behind edge-direction or multi-hop-path understanding: for those aspects VQA is near chance, so the intervention has no room to show an effect, and the paper says so. It also does not show that probe accuracy forecasts which training intervention will help; the fine-tuning test covers one model and one LoRA rank, and unchanged decodability is equally consistent with probing missing a nonlinear change.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2603.02865v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2603.02865
- Versioned PDF: https://arxiv.org/pdf/2603.02865v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-02.xml` (SHA-256 `bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2603.02865 (captured bytes SHA-256 `0e7d1dacb6492efcea7837447cf3b9d88f7f05ac33915e18a449400579cb2934`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 330

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

