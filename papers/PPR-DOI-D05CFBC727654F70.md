---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D05CFBC727654F70
title: "Tracking States or Tracking Cosets? An Algebraic Account of Learned State Tracking"
authors: ["Zhiyu Zhang", "Yupeng Li"]
year: 2026
doi: "10.48550/arXiv.2609.29951"
doi_type: arxiv-repository-doi
arxiv: "2609.29951v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.29951"
latest_url: "https://arxiv.org/abs/2609.29951"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_dates: ["2026-09-25"]
digest_priority: "Read first"
digest_section: "Representation geometry, SAEs, spectral features, and optimizer mechanics"
digest_announcement: "New; v1; abstract"
digest_link_title: "Tracking States or Tracking Cosets? An Algebraic Account of Learned State Tracking"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.29951", "https://arxiv.org/abs/2609.29951", "https://arxiv.org/pdf/2609.29951", "https://api.datacite.org/dois/10.48550/arXiv.2609.29951"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "65eccc8a2adbf786312d44f19ea5a5b88b6a461d8beb1634d5cb85627ef5c7f8"
datacite_json_sha256: "5accaf341e78d3204bafc044a1d9a656ec4fb2d241c3f71d12589596a5310554"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "directly relevant"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Tracking States or Tracking Cosets? An Algebraic Account of Learned State Tracking

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> State tracking requires composing a sequence of updates, but accuracy alone does not reveal what a model has learned. We study neural networks trained to predict the running product of group elements. We identify quotient solutions in Transformers, where models recover the quotient class while predicting nearly uniformly among its members. The reciprocal of class size predicts partial accuracy without a fitted parameter, extending parity-based accounts to non-parity quotients. Our baseline Transformers' predictions change little under prefix reordering beyond the exact-tracking frontier. We prove that, for finite groups under uniform i.i.d. full-group inputs, optimal order-blind exact accuracy converges to the reciprocal of abelianization class size as prefix length grows, consistent with the observed abelianization plateaus. Sequential updates permit more: any partition into right cosets of a subgroup, normal or not, survives sequential updates. In our census of standard Transformers, every recovered coset partition comes from a normal subgroup, whereas parameter-matched recurrent networks pass through both normal and non-normal right-coset stages during training. On $A_5$, we identify low-dimensional subspaces of the recurrent state that encode non-normal cosets. In the three-dimensional cases, coset mean vectors form approximate dodecahedra, and swapping the state components in these subspaces transfers the donor's coset state through a shared input suffix. Our results connect partial accuracy, learning stages, and internal computation through the subgroup cosets that models learn to track.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Read first**
- Ledger section: **Representation geometry, SAEs, spectral features, and optimizer mechanics**
- Listing status: New; v1; abstract
- Digest link title: "Tracking States or Tracking Cosets? An Algebraic Account of Learned State Tracking"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** Group-product tasks reveal learned quotient/coset states; recurrent-state subspace swaps transfer donor coset information through a shared suffix.

**Digest use / limitation:** Connects training stage, algebraic state and causal use. Non-normal subgroups here have nothing to do with non-normal matrix amplification.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.29951`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.29951
- Latest versioned abstract: https://arxiv.org/abs/2609.29951v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.29951v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.29951
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.29951
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `65eccc8a2adbf786312d44f19ea5a5b88b6a461d8beb1634d5cb85627ef5c7f8`
- Retrieved DataCite JSON SHA-256: `5accaf341e78d3204bafc044a1d9a656ec4fb2d241c3f71d12589596a5310554`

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

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **directly relevant**.
- Reason: Recurrent-state subspace swaps transfer donor coset information through a shared suffix, verified against an exact algebraic ground truth (running products in finite groups; A5 non-normal cosets in low-dimensional subspaces). This is the same estimand as belief-transport Step 4: does a transplanted internal state carry information the recipient did not hold, scored against a generator you own. Also supplies a census result: Transformers recover only normal-subgroup coset partitions, recurrent nets pass through non-normal stages.
- Limit: Population is small Transformers/RNNs trained from scratch on group products, not a released cross-model bridge; the swap is within one model's recurrent state, not a projector write into another model's cache.
