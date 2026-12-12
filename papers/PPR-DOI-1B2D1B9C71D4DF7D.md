---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1B2D1B9C71D4DF7D
title: "How Sensitive Are LLM Leaderboard Claims to Hidden Model Selection?"
authors: ["Chen Yang", "Xianyang Zhang", "Jun Chen"]
year: 2026
doi: "10.48550/arxiv.2609.28177"
doi_type: arxiv-repository-doi
arxiv: "2609.28177v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.28177"
latest_url: "https://arxiv.org/abs/2609.28177"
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
digest_dates: ["2026-09-24"]
digest_priority: "Promote audit"
digest_section: "Benchmarks, stopping, detectability, and evaluation integrity"
digest_announcement: "Cross-list"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.28177", "https://arxiv.org/abs/2609.28177", "https://arxiv.org/pdf/2609.28177", "https://api.datacite.org/dois/10.48550/arxiv.2609.28177"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "886e7532ebfc01c8dfc952c4ead68e92cf8b75f5b73f88a109f5592ba8804284"
datacite_json_sha256: "c26ea15edb90b3bfc00a5c1db4ecf2ef24069849630c8a3b3ea3076fcfc233e7"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# How Sensitive Are LLM Leaderboard Claims to Hidden Model Selection?

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> LLM leaderboard gains can reflect selection among privately evaluated model variants, yet neither the number of variants nor their dependence is public. We ask how many hidden variants a published margin can support while retaining statistical evidence of a provider's advantage over a fixed comparator. For a fixed candidate family under a Gaussian margin model, we derive a sensitivity curve that reports this maximum count as a function of a lower bound on within-family correlation. The relevant correlation must match the score used for ranking and the sampling model: in a controlled family, pooled item correlation is 0.90, whereas composite-score correlation is 0.46 under item resampling and 0.92 when MMLU subjects are resampled. An item-based audit of 394 adjacent-rank claims on the Open LLM Leaderboard finds that 391 lack statistical support even before accounting for selection. Among claims that pass the uncorrected test, certification can depend on assumptions about the hidden family's correlation. The resulting curves make these assumptions explicit without estimating the unobserved search size.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote audit**
- Ledger section: **Benchmarks, stopping, detectability, and evaluation integrity**
- Listing status: Cross-list

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** Audits 394 adjacent leaderboard claims under a Gaussian margin model; 391 lack support even before hidden model-selection correction.

**Digest use / limitation:** Include model/search multiplicity and score-level dependence when reporting small gains; the conclusion is conditional on the declared audit model.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.28177`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.28177
- Latest versioned abstract: https://arxiv.org/abs/2609.28177v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.28177v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.28177
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.28177
- Published: `2026-09-23`; latest update: `2026-09-23`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `886e7532ebfc01c8dfc952c4ead68e92cf8b75f5b73f88a109f5592ba8804284`
- Retrieved DataCite JSON SHA-256: `c26ea15edb90b3bfc00a5c1db4ecf2ef24069849630c8a3b3ea3076fcfc233e7`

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
- Reason: outside the frozen C2C proposition: benchmarks/stopping lane
