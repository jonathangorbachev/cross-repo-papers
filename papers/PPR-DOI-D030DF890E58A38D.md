---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D030DF890E58A38D
title: "AD-WM: Action-Discriminative World Models for Counterfactual Model Predictive Control"
authors: ["Jiabin Qiu", "Zixuan Chen", "Hongye Cao", "Jieqi Shi", "Jing Huo", "Yang Gao"]
year: 2026
doi: "10.48550/arXiv.2609.30264"
doi_type: arxiv-repository-doi
arxiv: "2609.30264v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.30264"
latest_url: "https://arxiv.org/abs/2609.30264"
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
categories: ["cs.AI", "cs.RO"]
primary_category: "cs.AI"
digest_dates: ["2026-09-25"]
digest_priority: "Read first"
digest_section: "Robotics foundation models, world models, planning, and embodied adaptation"
digest_announcement: "New; v1; targeted full text"
digest_link_title: "AD-WM: Action-Discriminative World Models for Counterfactual Model Predictive Control"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.30264", "https://arxiv.org/abs/2609.30264", "https://arxiv.org/pdf/2609.30264", "https://api.datacite.org/dois/10.48550/arXiv.2609.30264"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "20208b5b64afda7d8eb244c26c3e8ada0d69827b5c7f28fc91cedf6d9ddc54e0"
datacite_json_sha256: "72a88d69a61255ef39e9c2422603fa2fa0e43bf0bf711d64ceeabcb83c3dd85e"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# AD-WM: Action-Discriminative World Models for Counterfactual Model Predictive Control

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Latent world models are typically trained to predict factual transitions, whereas model predictive control (MPC) must compare alternative actions from the same state. A model can therefore achieve low factual prediction error yet poorly distinguish candidate actions. We introduce AD-WM, an action-discriminative joint-embedding world model for counterfactual MPC. AD-WM combines residual latent dynamics with predictor-level action-recovery regularization, using inverse dynamics and a normalized recovery objective motivated by conditional mutual information. Both objectives encourage planning transitions to preserve action information; their auxiliary heads are discarded at test time, leaving MPC unchanged. On OGBench-Cube, AD-WM improves hard-start success from 3.7% to 52.0% over a matched LeWM baseline and improves mean success over the reproduced baseline in four of five simulation environments. Planning diagnostics show that factual prediction error and whole-bank action ranking do not follow the closed-loop success ordering, whereas CEM-aligned elite regret tracks success more closely. With a frozen V-JEPA 2 encoder and matched DROID post-training, AD-WM also improves zero-shot transfer to our Franka setup, increasing basic pick-and-place success from 42.2% to 71.1% without lab-specific adaptation. These results suggest that world models for planning should preserve action-dependent differences needed for counterfactual selection, rather than optimize factual prediction accuracy alone. More videos and code are available at https://ad-wm.github.io/.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Read first**
- Ledger section: **Robotics foundation models, world models, planning, and embodied adaptation**
- Listing status: New; v1; targeted full text
- Digest link title: "AD-WM: Action-Discriminative World Models for Counterfactual Model Predictive Control"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** AD-WM adds action-recovery objectives to a latent predictor; matched hard-start success rises from 3.7% to 52.0%, while elite regret tracks outcomes better than factual error or whole-bank ranking.

**Digest use / limitation:** Decision-local evaluation matters. PushT falls, one aggregate gain is unresolved, and robot trials are single-site and non-randomized.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.30264`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.30264
- Latest versioned abstract: https://arxiv.org/abs/2609.30264v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.30264v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.30264
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.30264
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `20208b5b64afda7d8eb244c26c3e8ada0d69827b5c7f28fc91cedf6d9ddc54e0`
- Retrieved DataCite JSON SHA-256: `72a88d69a61255ef39e9c2422603fa2fa0e43bf0bf711d64ceeabcb83c3dd85e`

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
