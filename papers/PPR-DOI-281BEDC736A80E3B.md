---
type: paper
provenance: external-literature
paper_id: PPR-DOI-281BEDC736A80E3B
title: "Memory Control Signals Emerge Before Action in Long Horizon Agents"
authors: ["Mingxuan Wang", "Guorun Yao", "Fei Luo", "Yinglong Guo", "Chao Ning", "Bo Wang", "Hongyue Chen", "Yanbiao Ma", "Jungong Han"]
year: 2026
doi: "10.48550/arxiv.2609.27286"
doi_type: arxiv-repository-doi
arxiv: "2609.27286v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.27286"
latest_url: "https://arxiv.org/abs/2609.27286"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_dates: ["2026-09-24"]
digest_priority: "Read first"
digest_section: "Memory architectures, retention, unlearning, and agent state"
digest_announcement: "New listing"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.27286", "https://arxiv.org/abs/2609.27286", "https://arxiv.org/pdf/2609.27286", "https://api.datacite.org/dois/10.48550/arxiv.2609.27286"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "397d12c6cb68af0f8f4dd2b915961a61b9a6b133d4887baddc551d25589639a8"
datacite_json_sha256: "241a58c18734a4a24de80f9691bd1fd3e8942869f1ded387a79764d8cba8cdde"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "partial/changed estimand"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Memory Control Signals Emerge Before Action in Long Horizon Agents

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Long horizon language model agents continuously accumulate interaction history, increasing computational cost while making relevant information harder to preserve and reuse. Existing context management methods mainly focus on how to compress or retrieve history, but largely leave open whether the model itself already represents the need for these memory operations before they occur. We study the hidden state immediately before each agent action and find that compression and recall needs are already encoded in the model's internal representations. These signals cannot be explained by simple context length or interaction progress, and they exhibit distinct formation patterns across model depth. We further show that most memory decision information is preserved in a compact recent context, while selectively restored historical evidence complements the long range dependencies that recent context misses. Based on these findings, we propose Preaction Memory with Evidence Retrieval (PaMER), which combines state guided compression with external evidence retrieval. PaMER+ further introduces step level evidence selection to recover only the historical information required by the current task. Experiments on WorkBuddyBench, across multiple context management baselines and model backbones, show that our framework substantially reduces context consumption while maintaining competitive task performance.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Read first**
- Ledger section: **Memory architectures, retention, unlearning, and agent state**
- Listing status: New listing

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** PaMER probes preaction hidden states for compression and recall needs, then combines state-guided compression with evidence retrieval on WorkBuddyBench.

**Digest use / limitation:** Relevant to learned memory-control signals; predictive probes and downstream improvements do not alone identify a causal memory mechanism.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.27286`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.27286
- Latest versioned abstract: https://arxiv.org/abs/2609.27286v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.27286v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.27286
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.27286
- Published: `2026-09-23`; latest update: `2026-09-23`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `397d12c6cb68af0f8f4dd2b915961a61b9a6b133d4887baddc551d25589639a8`
- Retrieved DataCite JSON SHA-256: `241a58c18734a4a24de80f9691bd1fd3e8942869f1ded387a79764d8cba8cdde`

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
- Reason: Hidden-state probes for memory-operation needs before action, with depth-dependent formation patterns; adjacent probe methodology for the receiver-side belief probe. Agent context management, text channel.
- Limit: method or finding transfers; population/intervention differs from the frozen proposition
