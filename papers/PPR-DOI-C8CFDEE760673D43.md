---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C8CFDEE760673D43
title: "Intrinsic-Extrinsic Coupling in Learning Dynamics"
authors: ["Qinyou Wang"]
year: 2026
doi: "10.48550/arXiv.2609.30185"
doi_type: arxiv-repository-doi
arxiv: "2609.30185v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.30185"
latest_url: "https://arxiv.org/abs/2609.30185"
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
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
digest_dates: ["2026-09-25"]
digest_priority: "Read first"
digest_section: "Data valuation, learnability, curriculum, and intervention effects"
digest_announcement: "New; v1; targeted full text"
digest_link_title: "Intrinsic-Extrinsic Coupling in Learning Dynamics"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.30185", "https://arxiv.org/abs/2609.30185", "https://arxiv.org/pdf/2609.30185", "https://api.datacite.org/dois/10.48550/arXiv.2609.30185"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "56446a3575d51a6eb68fd79e9970d2941b56dae5fd2bcd506a922bde667dec4b"
datacite_json_sha256: "d25f4a77a60a10ca4c11f3a190c18f139de04809e019527f1409c8a041f0e98a"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Intrinsic-Extrinsic Coupling in Learning Dynamics

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> A learner's current observations need not determine its response to further training. We formulate intrinsic-extrinsic coupling through the continuation-conditioned value of a constrained learning-state intervention, with observation-relative fibers describing present agreement. An executable finite-frame classifier-head write protects current logits while repairing specified historical margins under finite-precision acceptance checks. We distinguish local admissibility, continuation-conditioned intervention value, and complete-policy performance. A matched four-cell contrast identifies readout-specific non-additivity between the same intrinsic intervention and alternative external continuations. In a CLINC-derived class-incremental setting, replay changes the write's 32-update contribution from five correct predictions to zero. Nonzero interactions also occur under output distillation, with a RoBERTa backbone, and under optimizer-native SGDW dynamics. Under SGDW, correct-count interactions are negative in all three activated roots at 128 updates, showing that coupling need not imply positive synergy. The mathematical analysis distinguishes feasible local repairs and favorable terminal outputs from training-reachable repair regions. Separate coordination tests show that content controls match or exceed the development gain, while a five-root fresh-test comparison with Fiber present in every arm shows root-dependent rather than uniformly beneficial correct-count effects. On the secondary cross-entropy readout, guided allocation yields lower mean loss than standard replay in all five pairs. Together, these results make intrinsic-extrinsic coupling operational by connecting executable state geometry to continuation-conditioned value, matched interaction identification, and closed-loop coordination, while separating identified coupling from complete-policy performance.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Read first**
- Ledger section: **Data valuation, learnability, curriculum, and intervention effects**
- Listing status: New; v1; targeted full text
- Digest link title: "Intrinsic-Extrinsic Coupling in Learning Dynamics"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** Defines continuation-conditioned state-intervention value and measures four-cell non-additivity; one write adds five correct predictions without replay and zero with replay after 32 updates.

**Digest use / limitation:** Very close to the theoretical target. Identified coupling is not a successful controller: fresh-root correct-count gains are mixed, and content controls are competitive.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.30185`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.30185
- Latest versioned abstract: https://arxiv.org/abs/2609.30185v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.30185v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.30185
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.30185
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `56446a3575d51a6eb68fd79e9970d2941b56dae5fd2bcd506a922bde667dec4b`
- Retrieved DataCite JSON SHA-256: `d25f4a77a60a10ca4c11f3a190c18f139de04809e019527f1409c8a041f0e98a`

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
- Reason: continuation-conditioned intervention value is the learnability program's estimand (data → learner update), not the bridge's (write → receiver read); recorded for that program
