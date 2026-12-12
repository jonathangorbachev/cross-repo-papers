---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8AA1B9F2D556A0C8
title: "Video and World Models Should Understand the Arrow of Time, but Can Secretly Cheat with Compression Artifacts Instead"
authors: ["Jessica Bader", "Mateusz Pach", "Serge Belongie", "Bartosz Zieliński", "Dawid Rymarczyk"]
year: 2026
doi: "10.48550/arxiv.2612.17284"
doi_type: arxiv-repository-doi
arxiv: "2612.17284v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17284"
latest_url: "https://arxiv.org/abs/2612.17284"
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
categories: ["cs.CV", "cs.AI", "cs.LG"]
primary_category: "cs.CV"
digest_date: 2026-12-11
digest_section: "Broader very interesting machine learning"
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
datacite_json_sha256: "19b8746b3206e1f8b2ac409f0ed0728057477221a7abbbfad5eb003d4ea7eaf6"
arxiv_abs_html_sha256: "61951847f7e08014ee256d1a5ac058136175abf07a546fee2d91ffd82ee6333a"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Video and World Models Should Understand the Arrow of Time, but Can Secretly Cheat with Compression Artifacts Instead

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

- `Digest: December 11`; ledger line 201; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Video and World Models Should Understand the Arrow of Time, but Can Secretly Cheat with Compression Artifacts Instead** · P1
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): The authors report that across four tested codecs on Xiph, asymmetric compression skews encoded bytes (93.1%), I-frames (99.2%), PSNR (75.0%), and frame periodicity (72.6%) toward the first half of videos, allowing ridge probes on centered frame embeddings to rank Laplacian variance at 69.1% (V-JEPA 2.1), 68.6% (V-JEPA 2), and 69.2% (MAE) accuracy (chance 0.5). In Arrow of Time evaluations, they find that SSv2-trained probes and V-JEPA 2 Violation of Expectation flip predictions with encoding direction despite fixed semantics (e.g., 92% forward vs. 18% backward on AoT-PPB for V-JEPA 2's 13.7M-parameter attentive probe, and 89% vs. 11% on COCOCHAOS at V-JEPA 2 layer 12), while lossless AoT-CF accuracy drops to 58% (V-JEPA 2 linear), 57% (Qwen3-VL linear), and 54% (V-JEPA 2 attentive, vs. 97% with codec cues). ([full text](https://arxiv.org/pdf/2612.17284v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Direct methodological warning for video pre-training and world-model evaluations: standard video codecs embed temporally asymmetric quality cues in pixels and frozen foundation-model representations, causing probes and VoE benchmarks on compressed datasets like SSv2 and AoT-PPB to overestimate semantic temporal understanding. Bounded by single-model VoE and attentive-probe evaluation (V-JEPA 2 only), probes trained solely on compressed SSv2, 100-clip diagnostic benchmarks, and repeated-image inputs for embedding quality probes. ([full text](https://arxiv.org/pdf/2612.17284v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Embedding probes rank compression-induced Laplacian variance across identical-content frames well above chance (0.5). — 69.1%, 68.6%, 69.2% ranking accuracy (p. 5): "Especially for V-JEPA 2.1, V-JEPA 2, and MAE, where Laplacian variance can be ordered with 69.1%, 68.6%, and 69.2% accuracy, respectively."
- A pixel-level SSv2-trained linear probe flips from near-perfect to near-zero accuracy on COCOCHAOS based purely on encoding direction. — 98% forward vs. 2% backward (p. 7): "for example, H.26435 on pixels predicts 98% of forward-encoded videos accurately, compared with only 2% of backward-encoded videos."
- On lossless AoT-CF, frozen SSv2-trained linear probes on V-JEPA 2 and Qwen3-VL embeddings perform close to chance. — 58% (V-JEPA 2), 57% (Qwen3-VL) (p. 7): "Moreover, lossless AoT-CF performance remains low overall, with even the probes trained on video pre-trained V-JEPA 2 and Qwen3-VL embeddings achieving only 58% and 57%, respectively."
- V-JEPA 2's 13.7M-parameter attentive probe is strongly sensitive to re-encoding direction on AoT-PPB and drops nearly to chance on lossless AoT-CF. — 92% vs. 18% (AoT-PPB); 54% vs. 97% (AoT-CF) (p. 8): "On AoT-PPB, the accuracy drops from 92% with forward reencoding to just 18% with backward reencoding. On lossless AoT-CF, it reaches only 54%, compared to 97% when codec information is available."

- Boundary (search pipeline): VoE, attentive probing, and intermediate-layer probing are evaluated on only a single model (V-JEPA 2 ViT-L), and exact numeric VoE accuracies are plotted only in Figure 9 rather than tabulated; AoT probes are trained exclusively on compressed SSv2 without testing probes trained on codec-free or direction-balanced data; COCOCHAOS and AoT-CF are small 100-clip benchmarks validated with 10 human participants each.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17284v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17284
- Versioned PDF: https://arxiv.org/pdf/2612.17284v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-02.xml` (SHA-256 `cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17284 (captured bytes SHA-256 `19b8746b3206e1f8b2ac409f0ed0728057477221a7abbbfad5eb003d4ea7eaf6`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.17284.html` (SHA-256 `61951847f7e08014ee256d1a5ac058136175abf07a546fee2d91ffd82ee6333a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 201

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
