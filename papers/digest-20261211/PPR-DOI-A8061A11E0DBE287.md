---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A8061A11E0DBE287
title: "Natural Emergence of Cross-Modal Features in VLM Residual Streams"
authors: ["Zelal Çiçek Taçyıldız Öztürk", "Ruben Härle", "Antonia Wüst", "Kristian Kersting"]
year: 2026
doi: "10.48550/arxiv.2612.17128"
doi_type: arxiv-repository-doi
arxiv: "2612.17128v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17128"
latest_url: "https://arxiv.org/abs/2612.17128"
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
categories: ["cs.CV", "cs.AI"]
primary_category: "cs.CV"
digest_date: 2026-12-11
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6"
datacite_json_sha256: "e3d4038e27d97701c12a8cf80de01f33cb6ad193c31dc1b4750bc682abcdcc9a"
arxiv_abs_html_sha256: "0f2e38def26dfc3c43ddee34a0d36a41f7b875c8b2290eb39dfe3e849f49b729"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Natural Emergence of Cross-Modal Features in VLM Residual Streams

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

- `Digest: December 11`; ledger line 158; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Natural Emergence of Cross-Modal Features in VLM Residual Streams** · P1
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): Across seven 2B–12B VLMs (Qwen3-VL, Gemma 3/4, LLaVA-NeXT) on COCOLogic-V2 (80 classes), Pascal VOC 2012 (20), and Open Images V7 (75), standard reconstruction-only Top-K SAEs (K = 64, 16x expansion, three seeds) recover cross-modal features for over 90% of categories (73–78, 19–20, and 69–74) with held-out image Macro F1 of 0.670–0.795, 0.781–0.859, and 0.826–0.873, without needing alignment losses (a two-tower JSAE stays below the shared SAE's image-detection F1 on all three datasets on Qwen3-VL-2B) or mixed-modality SAE training. Best-configuration Regex concept-insertion steering reaches 68.8–83.4% in Qwen3-VL-2B and LLaVA-NeXT versus 8.5–18.8% in Gemma 4 12B base, while on Qwen3-VL-2B clamping five candidates at m = 20 removes target objects from 67.9% of descriptions (retaining 90.7% of other categories vs. 60.5% removal and 76.5% retention for fixed subtraction at kappa = 10) and depth-4 Cross-Modal Decision Trees over the full 32,768-latent dictionary reach 90.7% full-test and 73.7% near-boundary balanced accuracy on ten Boolean rules. ([full text](https://arxiv.org/pdf/2612.17128v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Relevant to multimodal mechanistic interpretability and safety control: shows that VLM residual streams naturally organize concrete object concepts along shared vision-language directions recoverable even by unimodal or text-only SAEs, offering a common interface for cross-modal monitoring and concept suppression without custom alignment objectives. Bounded to concrete object categories at a single 75–85% depth window with fixed K = 64 Top-K SAEs; steering efficacy drops sharply on Gemma 4 12B base, concept suppression and XDT evaluations are reported only on Qwen3-VL-2B, and intermediate pages after page 7 are omitted from the provided excerpt. ([full text](https://arxiv.org/pdf/2612.17128v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Cross-modal features emerge for over 90% of evaluated object categories in every VLM and dataset using standard Top-K SAEs. — >90% of categories (73–78/80, 19–20/20, 69–74/75) (p. 1): "In every model, cross-modal features are found for over 90% of the object categories in each dataset."
- Selected cross-modal representatives retain strong category detection F1 on held-out images across all three datasets. — 0.670–0.795 / 0.781–0.859 / 0.826–0.873 Macro F1 (p. 6): "Macro F1 ranges from 0.670 to 0.795 on COCOLogic-V2, 0.781 to 0.859 on Pascal VOC, and 0.826 to 0.873 on Open Images (cf. Tabs. 12 to 14)."
- Explicit alignment helps a two-tower SAE relative to its unaligned baseline, but does not surpass a shared SAE's held-out image-detection F1. — 59.3 -> 75.7 concepts; below shared SAE F1 (p. 6): "Alignment improves the two-tower SAE over its unaligned counterpart, raising COCOLogic-V2 coverage from 59.3 to 75.7 concepts, but its held-out image-detection F1 remains below that of the shared SAE on all three datasets (Tab. 25)."
- Clamping five frozen cross-modal candidates at m = 20 on Qwen3-VL-2B suppresses the target object while largely preserving other categories. — 67.9% removal; 90.7% retention (p. 7): "On Qwen3-VL-2B, clamping the five frozen candidates at m = 20 removes the target concept from 67.9% of image descriptions while retaining 90.7% of other mentioned categories (Tab. 34)."

- Boundary (search pipeline): Evaluated at a single depth window (75–85%) with fixed K = 64, 16x-expansion Top-K SAEs trained on 400k LLaVA-NeXT samples and restricted to concrete object categories; Pascal VOC uses synthetic fixed captions; concept suppression and XDTs are reported only for Qwen3-VL-2B, where XDTs use the full 32,768-latent dictionary (including non-COCO and "unknown" features) rather than strictly cross-modal latents and perform poorly on counting near-boundary negatives (e.g., 48.3% on Three of a Kind in Fig. 14a); pages 8–40 (discussion, limitations, main appendix tables) are omitted from the excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17128v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17128
- Versioned PDF: https://arxiv.org/pdf/2612.17128v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-02.xml` (SHA-256 `cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17128 (captured bytes SHA-256 `e3d4038e27d97701c12a8cf80de01f33cb6ad193c31dc1b4750bc682abcdcc9a`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.17128.html` (SHA-256 `0f2e38def26dfc3c43ddee34a0d36a41f7b875c8b2290eb39dfe3e849f49b729`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 158

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
