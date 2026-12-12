---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FB2CC63B0F4E3855
title: "Task-Induced Riemannian Metrics for Vision Transformer Feature Spaces"
authors: ["Andrew Bond", "Ege Erdem Özlü", "Tuna Çimen", "Ilkin Umut Melanlioglu", "Tolga Birdal", "Erkut Erdem", "Aykut Erdem"]
year: 2026
doi: "10.48550/arxiv.2609.27988"
doi_type: arxiv-repository-doi
arxiv: "2609.27988v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.27988"
latest_url: "https://arxiv.org/abs/2609.27988"
identity_status: verified-arxiv+datacite-doi
datacite_title_agrees: true
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CV", "cs.LG"]
primary_category: "cs.CV"
digest_dates: ["2026-09-24"]
digest_priority: "Read first"
digest_section: "Mechanistic interpretability, representation geometry, and causal diagnostics"
digest_announcement: "Cross-list"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.27988", "https://arxiv.org/abs/2609.27988", "https://arxiv.org/pdf/2609.27988", "https://api.datacite.org/dois/10.48550/arxiv.2609.27988"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "f3c9b3799d83af1aa9f8490b1a91244fc7528a7284992b8d948825c6d2808ba4"
datacite_json_sha256: "7c595d0aaf1661db4020585f1b6743058b99029117b61c0b4c280ba7bc8ec82f"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "partial/changed estimand"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Task-Induced Riemannian Metrics for Vision Transformer Feature Spaces

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Methods operating on Vision Transformer (ViT) feature spaces typically rely on Euclidean distance or cosine similarity. This assumes that every direction is equally meaningful, but there is no reason to believe the true task geometry has this property. The task-sensitive geometry of the feature space is given by the pullback metric $g(F) = J(F)^\top J(F)$, where $J$ is the Jacobian of the decoder's output fed to a task-specific distance, with respect to the features. Storing the full $g$ is infeasible at modern scales, and for dense outputs such as depth maps even forming $J$ is impractical. We show that whether a low-rank approximation of this metric can be learned depends on the model-decoder pair, and we characterize this with a matrix-free diagnostic $κ_{cap}(r)$ computable with a low number of Jacobian-vector products. For tractable pairs, we develop the Spectral Pullback Network (SPN), which learns a low-rank version of the metric from randomized power iteration, and we distill it into a $310$K-parameter importance head that predicts token importance directly from the features. When the Jacobian spectrum is too spread out for a low-rank approximation, passing the decoder's input features through a VAE bottleneck can restore tractability. Across DPT, DINOv2, CLIP, and VGGT backbones, $κ_{cap}(r)$ predicts which learned-metric architectures are viable. The importance head reaches Spearman $ρ= 0.998$ on DINOv2 CLS, and our geometric token pruning reduces the additional depth error of ToMe-based token selection by $25\%$ on DPT depth at prune ratio $0.5$, without fine-tuning the ViT. Project page: https://cyberiada.github.io/TaskInducedViTs/

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Read first**
- Ledger section: **Mechanistic interpretability, representation geometry, and causal diagnostics**
- Listing status: Cross-list

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** Defines a task pullback metric J-transpose-J, diagnoses low-rank feasibility using captured Jacobian spectral energy, and distills importance into a 310K-parameter head.

**Digest use / limitation:** Strong feature candidate beyond PCA. Decoder-sensitive geometry is local sensitivity; it is neither non-normal pseudospectra nor an optimizer-conditioned training-effect predictor.

## System and setting

Not independently extracted beyond the author-reported abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative claims remain ineligible for load-bearing synthesis until checked against immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

This record establishes identity and discoverability only. It does not establish proposition-level comparability with a 9D experiment, scientific independence, external consensus, or implementation readiness.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, effect sizes, implementation details, or research-group and dataset lineage.

## Local corpus occurrence

- Corpus snapshot: `[[Corpus Snapshot Receipt|corpus-92b04db81c08890e2d3e26df]]`.
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.27988`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.27988
- Latest versioned abstract: https://arxiv.org/abs/2609.27988v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.27988v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.27988
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.27988
- Published: `2026-09-23`; latest update: `2026-09-23`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `f3c9b3799d83af1aa9f8490b1a91244fc7528a7284992b8d948825c6d2808ba4`
- Retrieved DataCite JSON SHA-256: `7c595d0aaf1661db4020585f1b6743058b99029117b61c0b4c280ba7bc8ec82f`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924|All-Topics arXiv Digest for 9D, 2026-09-24]]
- [[Literature Map]]

## Extraction audit

- [x] Metadata and submission history verified against the live official arXiv page
- [x] DOI/arXiv title, author order, year, and landing-page agreement checked through DataCite
- [x] Latest arXiv version and withdrawal status recorded
- [x] Author abstract copied from official export API metadata
- [x] Exact-ID source-index occurrence recorded (corpus snapshot bound)
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

## C2C relevance (classified 2026-09-24)

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **partial/changed estimand**.
- Reason: Task pullback metric g(F)=J^T J and low-rank learnability of task-weighted directions; the only working first-party monitor is an autograd cell map (output Jacobian w.r.t. the write), so this is the same object with a spectral-concentration test the first-party work lacks. ViT/decoder population.
- Limit: method or finding transfers; population/intervention differs from the frozen proposition
