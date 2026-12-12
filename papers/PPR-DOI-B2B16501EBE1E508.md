---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B2B16501EBE1E508
title: "InternW0: A Foundational Physical World Model for Efficient Real-World Interactions"
authors: ["Jisong Cai", "Yao Mu", "Ganlin Yang", "Zhe Cao", "Zhangzheng Tu", "Xing Gao", "Kailin Li", "Xinyu Zhan", "Lixin Yang", "Yangkun Zhu", "Haoxiang Ma", "Ming Zhou", "Qiaojun Yu", "Yufei Xue", "Liqun He", "Yifei Yao", "Yifan Zhu", "Long Ling", "Bingqi Jiang", "Haoyu Guo", "Xueyue Zhu", "Bowen Zhou", "Bin Zhao", "Tianfan Xue", "Chunhua Shen", "Weinan Zhang"]
year: 2026
doi: "10.48550/arxiv.2609.27656"
doi_type: arxiv-repository-doi
arxiv: "2609.27656v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.27656"
latest_url: "https://arxiv.org/abs/2609.27656"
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
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
digest_dates: ["2026-09-24"]
digest_priority: "Promote"
digest_section: "World models, robotics foundation models, and action representations"
digest_announcement: "New listing"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.27656", "https://arxiv.org/abs/2609.27656", "https://arxiv.org/pdf/2609.27656", "https://api.datacite.org/dois/10.48550/arxiv.2609.27656"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "a530b013d78c3de7b9e889dd2e8cdd32acbfd3ec55ff5a28cecf0a0d6d8c5674"
datacite_json_sha256: "fa0303e5c5aeb8aa60d6efa783fc8fb895e3bdb118ae3b2901965e849feba153"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# InternW0: A Foundational Physical World Model for Efficient Real-World Interactions

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Physical intelligence requires more than predicting how the world may evolve: predictions must remain actionable as the world continues to change. We introduce InternW0, the first instantiation of the InternW physical world model series from Shanghai AI Laboratory, built around omnimodal interfaces, asynchronous multi-frequency processing, and local physical modeling under partial observations and external influences. InternW0 jointly learns future visual dynamics and continuous robot control through an asymmetric video--action architecture with flow matching. A high-capacity video expert provides longer-horizon predictive context, while a lightweight action expert operates at a faster timescale. Instead of regenerating the future for every action update, InternW0 reuses layerwise K/V and adapts it to newly observed states through observation-conditioned context routing. Domain-specific interfaces and soft prompts support heterogeneous embodiments, while contact-aware post-training incorporates force and tactile signals for contact-rich manipulation. We train InternW0 on approximately 7,200 hours of heterogeneous robot and egocentric data, including EgoLab, a 275-hour real-laboratory egocentric dataset. Evaluation spans simulation benchmarks and real-world scientific tasks, including a 15-stage metal--organic framework synthesis workflow and 5-stage contact- and force-aware dexterous manipulation for general-purpose quantitative pipetting. These results advance scalable, asynchronous, and science-native physical world models for universal and efficient real-world interactions.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **World models, robotics foundation models, and action representations**
- Listing status: New listing

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** InternW0 combines high-capacity video and faster action experts, layerwise KV reuse, observation-conditioned routing, and contact-aware post-training on about 7,200 hours of data.

**Digest use / limitation:** Track stale predictive context, refresh policy, tactile signals, and heterogeneous embodiment as state variables; large-scale report, not exact valuation.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.27656`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.27656
- Latest versioned abstract: https://arxiv.org/abs/2609.27656v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.27656v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.27656
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.27656
- Published: `2026-09-23`; latest update: `2026-09-23`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `a530b013d78c3de7b9e889dd2e8cdd32acbfd3ec55ff5a28cecf0a0d6d8c5674`
- Retrieved DataCite JSON SHA-256: `fa0303e5c5aeb8aa60d6efa783fc8fb895e3bdb118ae3b2901965e849feba153`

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
