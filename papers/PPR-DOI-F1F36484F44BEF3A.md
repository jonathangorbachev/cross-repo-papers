---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F1F36484F44BEF3A
title: "Transformers as Cross-Task Learners: Shared Structure Drives Sample Efficiency in In-Context Learning"
authors: ["Zhongjie Shi", "Rongjie Lai", "Alexander Cloninger", "Wenjing Liao"]
year: 2026
doi: "10.48550/arXiv.2609.29060"
doi_type: arxiv-repository-doi
arxiv: "2609.29060v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29060"
latest_url: "https://arxiv.org/abs/2609.29060"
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
categories: ["stat.ML", "cs.LG"]
primary_category: "stat.ML"
digest_dates: ["2026-09-25"]
digest_priority: "Watch theory"
digest_section: "Data valuation, learnability, curriculum, and intervention effects"
digest_announcement: "New; v1; abstract"
digest_link_title: "Transformers as Cross-Task Learners: Shared Structure Drives Sample Efficiency in In-Context Learning"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29060", "https://arxiv.org/abs/2609.29060", "https://arxiv.org/pdf/2609.29060", "https://api.datacite.org/dois/10.48550/arXiv.2609.29060"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "43f593694f6975fee8ef8fc472797b346f6fa8900c7cdcb3f5b028064e4c461c"
datacite_json_sha256: "b0ba01e19af499ea2a093598d3db303a2e19bf1601c5db449354cf71493f1b46"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Transformers as Cross-Task Learners: Shared Structure Drives Sample Efficiency in In-Context Learning

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Transformers achieve remarkable performance by jointly learning broad families of tasks during pretraining and adapting to unseen tasks from only a short prompt. Yet a rigorous mathematical and statistical understanding of this phenomenon remains limited. This paper aims to study how Transformers exploit shared cross-task structure and how this structure affects the sample complexity of in-context learning (ICL). Specifically, we characterize task-space complexity through covering numbers under a prescribed metric, thereby quantifying the low-dimensional cross-task structure without requiring an explicit parametric representation. The resulting cover provides a set of anchor functions, which we use to introduce a task-identification-and-evaluation procedure: context observations localize an unseen task among the anchor functions, and the response at a query is predicted by aggregating the corresponding anchor function query evaluations. For approximation, we explicitly construct a Transformer with Softmax attention to approximate this procedure. For generalization, we derive an error bound that separates the effects of the number of pretraining tasks and the prompt length. The scaling with respect to the number of pretraining tasks is governed by the intrinsic dimensions of the task space and input domain; once sufficiently many tasks are available, the dependence on the prompt context length becomes dimension-free. To the best of our knowledge, this is the first work to quantify cross-task complexity for general nonlinear task families and explicitly construct a Transformer that exploits their low-dimensional structure to perform ICL. Our theory provides a quantitative explanation of how joint pretraining across related tasks improves in-context generalization.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Watch theory**
- Ledger section: **Data valuation, learnability, curriculum, and intervention effects**
- Listing status: New; v1; abstract
- Digest link title: "Transformers as Cross-Task Learners: Shared Structure Drives Sample Efficiency in In-Context Learning"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** Constructs Transformers exploiting low-dimensional cross-task structure and derives separate effects of pretraining-task count and prompt length through task-space covering numbers.

**Digest use / limitation:** Useful task-prior and history-compression theory; constructed architectures and assumed task metrics are not a general empirical controller guarantee.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29060`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29060
- Latest versioned abstract: https://arxiv.org/abs/2609.29060v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29060v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29060
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29060
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `43f593694f6975fee8ef8fc472797b346f6fa8900c7cdcb3f5b028064e4c461c`
- Retrieved DataCite JSON SHA-256: `b0ba01e19af499ea2a093598d3db303a2e19bf1601c5db449354cf71493f1b46`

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
