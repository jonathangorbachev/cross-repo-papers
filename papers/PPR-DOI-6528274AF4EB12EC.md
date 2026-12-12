---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6528274AF4EB12EC
title: "SkillApt: Learning When to Activate Agent Skills from Counterfactual Evidence"
authors: ["Shuang Guo"]
year: 2026
doi: "10.48550/arxiv.2609.26863"
doi_type: arxiv-repository-doi
arxiv: "2609.26863v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.26863"
latest_url: "https://arxiv.org/abs/2609.26863"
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
categories: ["cs.MA"]
primary_category: "cs.MA"
digest_dates: ["2026-09-24"]
digest_priority: "Read first"
digest_section: "Data value, curriculum, acquisition, and learnability"
digest_announcement: "New listing"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.26863", "https://arxiv.org/abs/2609.26863", "https://arxiv.org/pdf/2609.26863", "https://api.datacite.org/dois/10.48550/arxiv.2609.26863"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "7f557f335f2f619a4ee0692e2d96e277c1930d798f739e49433b907942530f8f"
datacite_json_sha256: "de1f3de39b6cdbdfed11278764fc5cf3a7a22ffea622de29388daac886218afa"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# SkillApt: Learning When to Activate Agent Skills from Counterfactual Evidence

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Large language model agents increasingly retrieve reusable Skills and inject them into the active context. However, a retrieved Skill can be relevant yet unnecessary, costly, or even harmful in the current execution state. We present SkillApt, a post-retrieval activation framework that decides whether a retrieved Skill should actually be loaded. SkillApt builds execution evidence from matched WITH/WITHOUT runs and uses outcomes from similar historical states to make a LOAD/ABSTAIN decision for each candidate Skill. On the frozen confirmatory SRA-Bench evaluation, SkillApt-E achieved the same observed accuracy as BM25 Top-1 (0.838 vs. 0.838) while reducing the Skill activation rate from 100% to 31.5% and mean token usage by 74.3%. Further diagnostics show that both Skill utility and the learnability of its activation boundary vary across base models. These results suggest that Skill retrieval and Skill activation should be treated as separate decisions: retrieval identifies which Skill may be relevant, while SkillApt determines whether using it is worthwhile in the current state.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Read first**
- Ledger section: **Data value, curriculum, acquisition, and learnability**
- Listing status: New listing

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** SkillApt uses matched WITH/WITHOUT skill runs for LOAD/ABSTAIN; matches observed accuracy 0.838 while reducing activation to 31.5% and mean tokens by 74.3%.

**Digest use / limitation:** A close model/state-conditional utility controller at inference, not training. Equal observed accuracy is not proof of equivalence.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.26863`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.26863
- Latest versioned abstract: https://arxiv.org/abs/2609.26863v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.26863v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.26863
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.26863
- Published: `2026-09-22`; latest update: `2026-09-22`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `7f557f335f2f619a4ee0692e2d96e277c1930d798f739e49433b907942530f8f`
- Retrieved DataCite JSON SHA-256: `de1f3de39b6cdbdfed11278764fc5cf3a7a22ffea622de29388daac886218afa`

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
