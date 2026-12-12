---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FD05DE860CCCC6B6
title: "CounterRoute: Self-Routed Reasoning via Hierarchical Counterfactual Credit Assignment"
authors: ["Ruochen Jiao", "Besnik Fetahu", "Zhenyu Shi", "Priyanka Nigam"]
year: 2026
doi: "10.48550/arXiv.2609.29109"
doi_type: arxiv-repository-doi
arxiv: "2609.29109v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29109"
latest_url: "https://arxiv.org/abs/2609.29109"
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
digest_dates: ["2026-09-25"]
digest_priority: "Promote"
digest_section: "Data valuation, learnability, curriculum, and intervention effects"
digest_announcement: "New; v1; abstract"
digest_link_title: "CounterRoute: Self-Routed Reasoning via Hierarchical Counterfactual Credit Assignment"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29109", "https://arxiv.org/abs/2609.29109", "https://arxiv.org/pdf/2609.29109", "https://api.datacite.org/dois/10.48550/arXiv.2609.29109"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "5878a80904e7bdb3251b288869e71b900493e6fd5e98782cce62cadb4b48c128"
datacite_json_sha256: "475a602231acc56ca3e576c49dc3911dccc2cf377252473a13514df586d7065e"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# CounterRoute: Self-Routed Reasoning via Hierarchical Counterfactual Credit Assignment

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Reasoning-capable language models often produce long chains of thought when direct answers suffice, wasting inference compute. Many dual-mode models leave this choice to users. Automating it is challenging because routing targets evolve with the policy, initial mode preferences destabilize exploration, and sequence-level objectives entangle routing with response learning. We introduce CounterRoute, an online reinforcement-learning framework that jointly learns routing and modeconditioned responses in one shared policy directly from a native dual-mode checkpoint, without method-specific SFT warm-up. Paired current-policy counterfactual rollouts assign cross-mode credit only to the routing token, while within-mode GRPO trains response tokens. A paired-to-self-routed curriculum stabilizes early training with forced rollouts from both modes, then increases self-routed updates to improve autonomous routing. Across nine benchmarks, CounterRoute better balances accuracy and efficiency than heuristic and learned adaptive-routing methods. Relative to always-thinking checkpoints, it improves macro-average accuracy while reducing mean generated tokens by 51% for Qwen3-8B and 41% for Qwen3-14B. On instruction-following and commonsense benchmarks where direct answering is strong, think rates fall as low as 1% while response quality improves. Despite training only on math and instruction following, its routing behavior and response quality generalize to held-out coding, science, knowledge, and commonsense benchmarks.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **Data valuation, learnability, curriculum, and intervention effects**
- Listing status: New; v1; abstract
- Digest link title: "CounterRoute: Self-Routed Reasoning via Hierarchical Counterfactual Credit Assignment"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** CounterRoute assigns paired cross-mode credit to routing tokens and within-mode GRPO credit to responses, with a paired-to-self-routed curriculum.

**Digest use / limitation:** A close counterfactual credit/control design. The intervention is reasoning mode, not a robot training datum.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29109`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29109
- Latest versioned abstract: https://arxiv.org/abs/2609.29109v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29109v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29109
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29109
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `5878a80904e7bdb3251b288869e71b900493e6fd5e98782cce62cadb4b48c128`
- Retrieved DataCite JSON SHA-256: `475a602231acc56ca3e576c49dc3911dccc2cf377252473a13514df586d7065e`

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
