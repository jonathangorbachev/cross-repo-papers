---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C6FB09F842B664DA
title: "Quantization-Robust Unlearning through the Lens of Retain-Forget Loss Landscapes Interaction"
authors: ["Jialu Wang", "Jianing Deng", "Shuqing Luo", "Yuanzhe Li", "Dongwei Wang", "Jingtong Hu", "Huanrui Yang", "Song Wang", "Tianlong Chen"]
year: 2026
doi: "10.48550/arxiv.2609.27355"
doi_type: arxiv-repository-doi
arxiv: "2609.27355v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.27355"
latest_url: "https://arxiv.org/abs/2609.27355"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_dates: ["2026-09-24"]
digest_priority: "Promote"
digest_section: "Memory architectures, retention, unlearning, and agent state"
digest_announcement: "New listing"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.27355", "https://arxiv.org/abs/2609.27355", "https://arxiv.org/pdf/2609.27355", "https://api.datacite.org/dois/10.48550/arxiv.2609.27355"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "b9bb611ab494ea0dabe1d08e2df692f5cd53376a609607d8e416bb00b0f50c58"
datacite_json_sha256: "e036dd205a3fcd4f90afe0d85fb57b6a628640e37f14cf27182647725cf2b2c2"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Quantization-Robust Unlearning through the Lens of Retain-Forget Loss Landscapes Interaction

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Unlearning ensures LLM compliance by removing the influence of private or copyrighted training data. However, since LLM models typically undergo post-training compression, like quantization, in practical deployment, it has been observed that the unlearning effect can be substantially weakened, with the forgetting behavior degrading more severely than that of model utility. This paper proposes a quantization-robust unlearning framework that makes forgetting robust to quantization while maintaining overall model utility. We analyze this gap through the lens of loss landscape. Specifically, our analysis reveals a curvature-based criteria that pinpoints sensitive weights in the unlearned model that leads to both non-robust forgetting and reduced utility. We therefore propose sensitivity-guided noisy regularization, which is applied on the sensitive parameters to steer the model convergence towards a smoother minima of uniformly low forget and retain losses. Balancing unlearning and utility, we further propose forget-critical optimization, which updates only forget-critical layers, preserving most of the network to retain useful knowledge. Extensive experiments on the MUSE and TOFU benchmarks across multiple LLM unlearning algorithms show that our approach achieves substantially more quantization-resilient forgetting while maintaining utility.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **Memory architectures, retention, unlearning, and agent state**
- Listing status: New listing

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** Curvature-guided noise regularization and forget-critical layers aim to keep unlearning effective after quantization on MUSE and TOFU.

**Digest use / limitation:** Deployment transformations belong in retention horizons. Hessian sensitivity is not non-normal amplification.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.27355`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.27355
- Latest versioned abstract: https://arxiv.org/abs/2609.27355v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.27355v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.27355
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.27355
- Published: `2026-09-23`; latest update: `2026-09-23`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `b9bb611ab494ea0dabe1d08e2df692f5cd53376a609607d8e416bb00b0f50c58`
- Retrieved DataCite JSON SHA-256: `e036dd205a3fcd4f90afe0d85fb57b6a628640e37f14cf27182647725cf2b2c2`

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

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **excluded**.
- Reason: outside the frozen C2C proposition: memory/agent-memory lane (text-channel or robot memory, no latent bridge)
