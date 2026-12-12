---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6BC88EC33BAA8173
title: "BEE: Intervention-Adaptive Real-World Reinforcement Learning with Vision-Language-Action Models"
authors: ["Weihui Zhao", "Xiaohan Yan", "Zunian Wan", "Xuan Du", "Zhaozhan Chi", "Jianbo Mao", "Ruipu Wu", "Rushuai Yang", "Houlin Li", "Shukai Yang", "Jing Wu", "Yuxiang Yan", "Yongcheng Liu", "Chuankang Li", "Guanghui Ren", "Wei Shan", "Maoqing Yao"]
year: 2026
doi: "10.48550/arxiv.2609.27450"
doi_type: arxiv-repository-doi
arxiv: "2609.27450v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.27450"
latest_url: "https://arxiv.org/abs/2609.27450"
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
digest_priority: "Read first"
digest_section: "Data value, curriculum, acquisition, and learnability"
digest_announcement: "New listing"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.27450", "https://arxiv.org/abs/2609.27450", "https://arxiv.org/pdf/2609.27450", "https://api.datacite.org/dois/10.48550/arxiv.2609.27450"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "0ab0b352f404ba5032aa3abc50ac62dead123b0774bfb0f023bca5592c00f8e5"
datacite_json_sha256: "2e9b43f21142afd789b317cb150cc1fdf8940ba3355e39f4cb9a7ab713e15528"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# BEE: Intervention-Adaptive Real-World Reinforcement Learning with Vision-Language-Action Models

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Vision-language-action (VLA) models handle long-horizon manipulation, yet success hinges on a few precision-critical phases where millimeter-scale errors undo all prior progress. Online reinforcement learning (RL) can optimize exactly these actions, but free exploration is far too costly on real robots, which makes human corrections indispensable. However, existing online RL methods for VLAs either cannot incorporate such corrections or fold them into undifferentiated supervision. Yet human corrections are not uniformly noisy but reliable along some action dimensions and variable along others. Building on this, we introduce BEE, an intervention-adaptive framework for real-world RL on a frozen VLA that lets the policy go BEyond Expert imitation. We formulate human corrections not as actions to reproduce but as evidence about a constraint: a Correction Model predicts how a human would correct a given VLA proposal and how consistent the correction is along each action dimension. This predicted consistency sets the per-dimension tightness of a constraint on policy optimization. Where corrections are consistent the policy stays close to the human, and where they vary, the constraint relaxes. We evaluate BEE on three real-world manipulation tasks and one LIBERO-Pro simulation task at a matched online-data budget. BEE attains the highest success rate on every task, 91.2% on average against 57.5% for RLT and 42.1% for DSRL, and the lowest human intervention rate on all real-world tasks.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Read first**
- Ledger section: **Data value, curriculum, acquisition, and learnability**
- Listing status: New listing

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** BEE learns dimension-specific consistency of human corrections and uses it to constrain RL on a frozen VLA; reports 91.2% mean success across four tasks at matched online-data budget.

**Digest use / limitation:** Treat correction reliability as directional, not one scalar per demonstration. Confirm how constraints and residual policy optimization consume corrections before adapting it.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.27450`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.27450
- Latest versioned abstract: https://arxiv.org/abs/2609.27450v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.27450v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.27450
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.27450
- Published: `2026-09-23`; latest update: `2026-09-23`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `0ab0b352f404ba5032aa3abc50ac62dead123b0774bfb0f023bca5592c00f8e5`
- Retrieved DataCite JSON SHA-256: `2e9b43f21142afd789b317cb150cc1fdf8940ba3355e39f4cb9a7ab713e15528`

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
- Reason: outside the frozen C2C proposition: data-value/curriculum lane
