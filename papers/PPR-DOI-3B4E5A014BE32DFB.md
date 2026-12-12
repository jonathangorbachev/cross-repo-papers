---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3B4E5A014BE32DFB
title: "Learning from Mixed-Quality Deployment Experience for Robot Manipulation"
authors: ["Yangang Ren", "Yujie Yan", "Zirui Li", "Jiaming Guo", "Di Zeng", "Ji Tao", "Lan Yu", "Xuesong Tian", "Chen Lv"]
year: 2026
doi: "10.48550/arXiv.2609.29000"
doi_type: arxiv-repository-doi
arxiv: "2609.29000v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29000"
latest_url: "https://arxiv.org/abs/2609.29000"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_dates: ["2026-09-25"]
digest_priority: "Promote"
digest_section: "Data valuation, learnability, curriculum, and intervention effects"
digest_announcement: "New; v1; abstract"
digest_link_title: "Learning from Mixed-Quality Deployment Experience for Robot Manipulation"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29000", "https://arxiv.org/abs/2609.29000", "https://arxiv.org/pdf/2609.29000", "https://api.datacite.org/dois/10.48550/arXiv.2609.29000"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "0817a723bddfbad7090de86548fa0638c9f56ef029512ae06a6a091119361467"
datacite_json_sha256: "d078dc998dab1c03146681b8987b1cef62909a3e3595943f7ca4ca6e008126d7"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Learning from Mixed-Quality Deployment Experience for Robot Manipulation

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Robot policies deployed in real environments naturally accumulate mixed-quality experience, including successful executions, partial progress, and failures. Although these rollouts provide valuable information for further learning, directly incorporating them into imitation learning may reinforce undesirable behaviors, while offline reinforcement learning often suffers from unreliable value estimation under sparse rewards and limited data coverage. We consider a practical post-deployment setting where learning relies only on naturally accumulated autonomous rollouts, without additional human corrections or exploratory interaction. To effectively exploit such experience, we propose Predictive Action Chunk Learning (PACL). PACL first learns a predictive chunk-level critic that evaluates temporally extended action sequences and augments temporal difference learning with future latent prediction, providing richer supervision for long-horizon value estimation. The learned critic then converts chunk-level Q-values into discrete quality conditions, which guide a diffusion actor to learn jointly from these mixed-quality experiences without treating all behaviors as equivalent supervision. At inference, the actor generates multiple action chunks and the critic selects the highest valued candidate. Experiments across simulated and real-world robot manipulation tasks show that PACL consistently improves the pretrained policy and outperforms strong imitation learning and offline reinforcement learning baselines.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **Data valuation, learnability, curriculum, and intervention effects**
- Listing status: New; v1; abstract
- Digest link title: "Learning from Mixed-Quality Deployment Experience for Robot Manipulation"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** PACL learns a predictive action-chunk critic from mixed-quality deployment rollouts, turns Q-values into quality conditions, and selects generated chunks with the critic.

**Digest use / limitation:** A useful quality-conditional baseline for failure data. Critic-estimated chunk value is not the counterfactual effect of retraining on that chunk.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29000`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29000
- Latest versioned abstract: https://arxiv.org/abs/2609.29000v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29000v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29000
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29000
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `0817a723bddfbad7090de86548fa0638c9f56ef029512ae06a6a091119361467`
- Retrieved DataCite JSON SHA-256: `d078dc998dab1c03146681b8987b1cef62909a3e3595943f7ca4ca6e008126d7`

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
- Reason: outside the frozen C2C proposition: learnability/data-value lane (belongs to the learner-state program, not the bridge)
