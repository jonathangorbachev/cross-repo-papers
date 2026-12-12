---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FCBFF61E18A64EF7
title: "RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning"
authors: ["Zexi Li", "Yehang Zhang", "Haojian Huang", "Bohan Zhou", "Wenqian Li", "Chenxu Wang", "Yifan Chang", "Yangkai Wei", "Tianyi Zhang", "Ying-Cong Chen", "Kaiwen Zhou", "Yinchuan Li", "James Cheng"]
year: 2026
doi: "10.48550/arXiv.2609.29394"
doi_type: arxiv-repository-doi
arxiv: "2609.29394v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29394"
latest_url: "https://arxiv.org/abs/2609.29394"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_dates: ["2026-09-25"]
digest_priority: "Promote"
digest_section: "Robotics foundation models, world models, planning, and embodied adaptation"
digest_announcement: "New; v1; abstract"
digest_link_title: "RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29394", "https://arxiv.org/abs/2609.29394", "https://arxiv.org/pdf/2609.29394", "https://api.datacite.org/dois/10.48550/arXiv.2609.29394"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "2f69a51c3c1c1f123f77704373b7ed85e7fbfa716398c0fc8e64f71ab79777a1"
datacite_json_sha256: "2b763eeeb552292634ca1e3940acd619fc0164ba688336d77688b028060cea97"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> General-purpose robot agents must learn from experience, transfer to new tasks, and act efficiently. Code as Policies (CaP) methods generate and repair programs at runtime, incurring latency and entangling reusable mechanisms with task-specific decisions. We introduce RACaP, an agentic framework that moves coding to evolution and uses a Reasoning-and-Acting (ReAct) loop to call frozen, typed Policy APIs at deployment. A two-phase strategy combines capability curriculum learning with autonomous self-evolution to improve the APIs, the ReAct harness, and experience memory. The APIs encode reusable physical mechanisms while exposing arguments for runtime adaptation. ReAct combines task-specific working memory, long-term experience memory, and visual feedback to select actions, verify outcomes, and recover from failures without modifying source code. RACaP achieves 54.4% success on LIBERO-90, 45.0% on zero-shot LIBERO-PRO, and 46.0% on LIBERO-Long, compared with at most 4.0% for CaP baselines on long-horizon tasks. On LIBERO-PRO, it achieves 2.5 times the success rate of CaP baselines and a 1.9-fold speedup in median policy time. For efficient on-robot deployment, rejection-sampled fine-tuning distills GPT-5.6 ReAct decisions into Qwen3-VL-8B-Instruct, yielding a 13.2-fold per-decision inference speedup and reducing repeated physical calls from 16 to 4. These results show that separating reusable code from runtime decisions supports continued evolution, effective transfer, and efficient long-horizon control.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **Robotics foundation models, world models, planning, and embodied adaptation**
- Listing status: New; v1; abstract
- Digest link title: "RACaP: Agentic Reasoning, Acting, and Coding as Policies for Evolvable Robot Learning"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** RACaP evolves typed policy APIs, a ReAct harness and experience memory, then deploys frozen APIs and distills decisions for faster execution.

**Digest use / limitation:** A broad adaptive architecture; not evidence that all curriculum outputs are optimized jointly under one budget.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29394`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29394
- Latest versioned abstract: https://arxiv.org/abs/2609.29394v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29394v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29394
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29394
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `2f69a51c3c1c1f123f77704373b7ed85e7fbfa716398c0fc8e64f71ab79777a1`
- Retrieved DataCite JSON SHA-256: `2b763eeeb552292634ca1e3940acd619fc0164ba688336d77688b028060cea97`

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
