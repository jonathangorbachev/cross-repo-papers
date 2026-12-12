---
type: paper
provenance: external-literature
paper_id: PPR-DOI-85DC508AE17173DC
title: "To Think or Not to Think: Allocating Reasoning Where It Helps"
authors: ["Zhengdong He", "Yunfan Zhou", "Jianguo Yao", "Haibing Guan", "Xijun Li"]
year: 2026
doi: "10.48550/arXiv.2609.29664"
doi_type: arxiv-repository-doi
arxiv: "2609.29664v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29664"
latest_url: "https://arxiv.org/abs/2609.29664"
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
digest_section: "Reasoning, causal audits, validation, and selective compute"
digest_announcement: "New; v1; abstract"
digest_link_title: "To Think or Not to Think: Allocating Reasoning Where It Helps"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29664", "https://arxiv.org/abs/2609.29664", "https://arxiv.org/pdf/2609.29664", "https://api.datacite.org/dois/10.48550/arXiv.2609.29664"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "198c6312b0d98ed25603d4a758660c956e424946cfd31bd5b5de125811192387"
datacite_json_sha256: "54337c2a3c95b4e2509684a71bf8ebc52be5f75cc9e4b6f4cd9ec381b6edc775"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# To Think or Not to Think: Allocating Reasoning Where It Helps

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Reinforcement learning (RL) has proven effective in enhancing the reasoning performance of large language models (LLMs), particularly in complex mathematical and programming tasks. However, this capability comes with systematic \textit{length misallocation}, in which models devote excessive reasoning to simple questions while terminating prematurely on harder ones, degrading inference efficiency with negligible accuracy improvement. Many length-adaptive methods mitigate this issue by allocating token budgets according to question difficulty, under the implicit assumption that harder questions benefit monotonically from extended reasoning. In contrast, we find that the effect of reasoning length on accuracy is concentrated on \textit{partially solvable} questions. Our further analysis reveals that explicit length rewards can produce unintended training dynamics. Motivated by these findings, we propose \textbf{CARE}---\textbf{C}ontrastive \textbf{A}ccuracy \textbf{R}eward \textbf{E}stimation---which compares the beneficial length adjustment per question from online sampled responses and applies adaptive length rewards within Group Relative Policy Optimization, with no extra hyperparameters or additional inference cost. Experiments across multiple reasoning benchmarks demonstrate that our method improves Pass@1 by up to \(4\%\) while simultaneously reducing reasoning length by \(37\%\), achieving higher token efficiency. Code will be available upon the acceptance of this paper.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **Reasoning, causal audits, validation, and selective compute**
- Listing status: New; v1; abstract
- Digest link title: "To Think or Not to Think: Allocating Reasoning Where It Helps"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** Contrastive Accuracy Reward Estimation allocates reasoning based on observed benefit rather than assuming harder questions always need longer chains.

**Digest use / limitation:** An outcome-conditioned compute controller; this CARE acronym is unrelated to the diffusion-regularization CARE paper above.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29664`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29664
- Latest versioned abstract: https://arxiv.org/abs/2609.29664v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29664v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29664
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29664
- Published: `2026-08-30`; latest update: `2026-08-30`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `198c6312b0d98ed25603d4a758660c956e424946cfd31bd5b5de125811192387`
- Retrieved DataCite JSON SHA-256: `54337c2a3c95b4e2509684a71bf8ebc52be5f75cc9e4b6f4cd9ec381b6edc775`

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
- Reason: outside the frozen C2C proposition: reasoning/evaluation lane, single-model
