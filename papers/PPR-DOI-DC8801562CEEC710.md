---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DC8801562CEEC710
title: "Decoupled Early Exits for Task-Dependent Compute Allocation in Flow-Matching VLAs"
authors: ["Riccardo Andrea Izzo", "Rimvydas Rubavicius", "Gianluca Bardaro", "Subramanian Ramamoorthy", "Matteo Matteucci", "Alessandro Suglia"]
year: 2026
doi: "10.48550/arXiv.2609.29382"
doi_type: arxiv-repository-doi
arxiv: "2609.29382v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29382"
latest_url: "https://arxiv.org/abs/2609.29382"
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
categories: ["cs.RO", "cs.LG"]
primary_category: "cs.RO"
digest_dates: ["2026-09-25"]
digest_priority: "Promote"
digest_section: "Robotics foundation models, world models, planning, and embodied adaptation"
digest_announcement: "New; v1; abstract"
digest_link_title: "Decoupled Early Exits for Task-Dependent Compute Allocation in Flow-Matching VLAs"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29382", "https://arxiv.org/abs/2609.29382", "https://arxiv.org/pdf/2609.29382", "https://api.datacite.org/dois/10.48550/arXiv.2609.29382"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "2e85e90611f3cec194c128984430cef047d25c7c0ac17421341f38f9c373b94a"
datacite_json_sha256: "01b5b04b29f560b7a62cc257e6318d77780d9cce733a7f79bd94de812e0ff48e"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Decoupled Early Exits for Task-Dependent Compute Allocation in Flow-Matching VLAs

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Flow-matching Vision-Language-Action (VLA) models have emerged as a potential solution for generalist robot control, designed by combining a pretrained Vision-Language Model (VLM) backbone with an action expert that generates continuous robot actions. While these models exhibit impressive capabilities, due to their very high number of parameters, their computational requirements are often prohibitive for robotics control. To mitigate these inefficiencies, existing methods predominantly skip VLM backbone layers with early exits or reduce denoising steps, while leaving action expert depth untouched. We propose a framework that exposes backbone depth $V$, action expert depth $A$, and denoising steps $D$ as three jointly configurable compute axes in a VLA. Starting from a pretrained VLA, we attach lightweight Exit Transformers (ET) at intermediate depths in both the backbone and the action expert, trained to distil the last layer of the policy into each exit. Furthermore, we introduce a KV Cache synthesis mechanism that manages the missing keys and values of the skipped backbone layers, allowing the action expert to exit deeper than the backbone. Finally, we show that the optimal compute budget is task-dependent, with different tasks benefiting from different axes and depths. Notably, our method does not require training the original policy from scratch, and for each exit, it increases the number of parameters by only $2.1\%$ for SmolVLA and $4.1\%$ for $π_{0.5}$. We validate our approach across two flow-matching VLAs (SmolVLA, $π_{0.5}$) and two benchmarks (LIBERO, Meta-World), revealing complementary effects: $V$ and $A$ respectively reduce FLOPs and latency, while $D$ improves both. Our joint configurations $(V,A,D)$ reduce latency by $79.2\%$ and computation (FLOPs) by $31.8\%$, while improving mean success rate by $5.6\%$.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **Robotics foundation models, world models, planning, and embodied adaptation**
- Listing status: New; v1; abstract
- Digest link title: "Decoupled Early Exits for Task-Dependent Compute Allocation in Flow-Matching VLAs"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** Decoupled VLA exits expose backbone depth, action-expert depth and denoising steps as separately configurable axes, with task-dependent best settings.

**Digest use / limitation:** Resource budgets are multidimensional; equal FLOPs need not mean equal latency or control quality.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29382`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29382
- Latest versioned abstract: https://arxiv.org/abs/2609.29382v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29382v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29382
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29382
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `2e85e90611f3cec194c128984430cef047d25c7c0ac17421341f38f9c373b94a`
- Retrieved DataCite JSON SHA-256: `01b5b04b29f560b7a62cc257e6318d77780d9cce733a7f79bd94de812e0ff48e`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925|All-Topics arXiv Digest for 9D, 2026-09-25]]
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

## C2C relevance (classified 2026-09-26)

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **excluded**.
- Reason: outside the frozen C2C proposition: robotics/world-model lane
