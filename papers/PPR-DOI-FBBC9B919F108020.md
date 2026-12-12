---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FBBC9B919F108020
title: "Latent evolving World Action Model"
authors: ["Xueji Fang", "Boqiang Duan", "Hua Wu", "Jingdong Wang", "Guo-Jun Qi"]
year: 2026
doi: "10.48550/arxiv.2609.27455"
doi_type: arxiv-repository-doi
arxiv: "2609.27455v1"
arxiv_version: v1
prior_arxiv_versions: ["2609.27455v2"]
url: "https://doi.org/10.48550/arxiv.2609.27455"
latest_url: "https://arxiv.org/abs/2609.27455"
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
categories: ["cs.CV", "cs.RO"]
primary_category: "cs.CV"
digest_dates: ["2026-09-24"]
digest_priority: "Promote"
digest_section: "World models, robotics foundation models, and action representations"
digest_announcement: "Cross-list"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.27455", "https://arxiv.org/abs/2609.27455", "https://arxiv.org/pdf/2609.27455", "https://api.datacite.org/dois/10.48550/arxiv.2609.27455"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "3359fe6198841aeb00f5288fec33d15d608fbf1b01df3cebe4b7bcc2fec6c237"
datacite_json_sha256: "2861355424ea29cd575e78d45b03a71d00240d4dd2b16799c14d23b916fec685"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Latent evolving World Action Model

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> World Action Models (WAMs) jointly model action generation and environment dynamics and are mostly built on pretrained Video Diffusion Models (VDMs). In VDM-based WAMs, observations are first encoded by a VAE, and the resulting compressed latents are then processed by large video diffusion backbones to extract effective features for action generation. However, this paradigm ties WAM performance and training cost to large-scale video generation pretraining, limiting WAM efficiency and scalability. In this paper, we theoretically and empirically investigate how visual representations affect action generation in WAMs. Our results show that predictive embeddings from Joint-Embedding Predictive Architecture (JEPA) encoders better support action generation than compressed VAE latents, with I-JEPA performing best in our encoder comparison. Based on these findings, we propose LeWAM, which conditions action generation on JEPA embeddings and models environment evolution by predicting future embeddings in the same space, without relying on a video diffusion backbone. We further find that imitation learning matches demonstrated actions but does not distinguish better actions from worse ones, even though small action deviations can greatly affect task success. To address this limitation without additional environment interaction or the human oversight required for resets and safety, we introduce Demonstration-Guided DPO (DemoDPO), an offline preference refinement stage that derives preference supervision directly from demonstrations.With only 0.4B trainable parameters, LeWAM achieves an average success rate of 92.28\% on RoboTwin 2.0, comparable to that of state-of-the-art VLAs and WAMs, and maintains practical effectiveness on real-world manipulation tasks.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **World models, robotics foundation models, and action representations**
- Listing status: Cross-list

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** LeWAM uses JEPA embeddings instead of a video diffusion backbone and adds demonstration-derived offline preferences; reports 92.28% mean RoboTwin 2.0 success.

**Digest use / limitation:** Preference derivation and rollout generalization are the key checks; imitation quality and action utility are not interchangeable.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.27455`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.27455
- Latest versioned abstract: https://arxiv.org/abs/2609.27455v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.27455v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.27455
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.27455
- Published: `2026-09-23`; latest update: `2026-09-23`
- Version history on live page: v1; v2
- Retrieved arXiv abstract-page HTML SHA-256: `3359fe6198841aeb00f5288fec33d15d608fbf1b01df3cebe4b7bcc2fec6c237`
- Retrieved DataCite JSON SHA-256: `2861355424ea29cd575e78d45b03a71d00240d4dd2b16799c14d23b916fec685`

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
- Reason: outside the frozen C2C proposition: robotics/world-model lane
