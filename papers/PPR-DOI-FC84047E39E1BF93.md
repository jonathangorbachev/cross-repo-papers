---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FC84047E39E1BF93
title: "Machine Unlearning for Gibbs Supervised Learning Algorithms"
authors: ["Yaiza Bermudez", "Samir M. Perlaza", "Iñaki Esnaola"]
year: 2026
doi: "10.48550/arXiv.2609.29409"
doi_type: arxiv-repository-doi
arxiv: "2609.29409v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29409"
latest_url: "https://arxiv.org/abs/2609.29409"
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
digest_priority: "Promote theory"
digest_section: "Data valuation, learnability, curriculum, and intervention effects"
digest_announcement: "New; v1; abstract"
digest_link_title: "Machine Unlearning for Gibbs Supervised Learning Algorithms"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29409", "https://arxiv.org/abs/2609.29409", "https://arxiv.org/pdf/2609.29409", "https://api.datacite.org/dois/10.48550/arXiv.2609.29409"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "523013e6a6cac0f1c2ff199e12f39c1ab01dfd7c4cb0ee517179e6473d42fe0e"
datacite_json_sha256: "c01544e3039b44fe73a12c7e5a7662c2b38a57b7b6a8e2ef37687df2fd259cb0"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Machine Unlearning for Gibbs Supervised Learning Algorithms

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> In this paper, a method for achieving exact unlearning for Gibbs supervised learning algorithms is proposed using a variational formulation inspired by empirical risk minimization subject to relative entropy regularization (ERM-RER). Such a method consists of maximizing the expected empirical risk over the dataset to be unlearned subject to a regularization by relative entropy with respect to the original algorithm. The optimization variable is a probability measure on the models; and the solution is another Gibbs probability measure that represents a new Gibbs supervised learning algorithm. The method guarantees exact unlearning in the sense that the new Gibbs algorithm coincides in distribution with the algorithm that would have been obtained by retraining from scratch on the dataset to be retained. As a byproduct, a framework for reweighting data points in ERM-RER by strategically choosing both the reference measure and the regularization factor is obtained. In this framework, exact unlearning is the special case in which zero-weight is assigned to the contribution of the data points to be unlearned. More generally, depending on the choice of certain parameters, data points can be up-weighted or down-weighted in ERM-RER problems for particular purposes, e.g., controlling the generalization error of Gibbs algorithms. This paves the way for new constructive or adversarial views on classical reweighting data points in ERM-RER.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote theory**
- Ledger section: **Data valuation, learnability, curriculum, and intervention effects**
- Listing status: New; v1; abstract
- Digest link title: "Machine Unlearning for Gibbs Supervised Learning Algorithms"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** Exact unlearning and reweighting are formulated for Gibbs supervised-learning distributions, matching retraining in distribution on retained data.

**Digest use / limitation:** The learner is explicitly Gibbs-distributed. Do not transfer the exactness claim to finite SGD/Adam trajectories.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29409`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29409
- Latest versioned abstract: https://arxiv.org/abs/2609.29409v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29409v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29409
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29409
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `523013e6a6cac0f1c2ff199e12f39c1ab01dfd7c4cb0ee517179e6473d42fe0e`
- Retrieved DataCite JSON SHA-256: `c01544e3039b44fe73a12c7e5a7662c2b38a57b7b6a8e2ef37687df2fd259cb0`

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
