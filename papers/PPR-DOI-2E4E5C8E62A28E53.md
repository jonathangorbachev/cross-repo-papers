---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2E4E5C8E62A28E53
title: "Energy-guided Recursive Model"
authors: ["Yifei Zhao", "Ying Tang"]
year: 2026
doi: "10.48550/arxiv.2607.10128"
doi_type: arxiv-repository-doi
arxiv: "2607.10128v3"
arxiv_version: v3
prior_arxiv_versions: ["2607.10128v1", "2607.10128v2"]
url: "https://doi.org/10.48550/arxiv.2607.10128"
latest_url: "https://arxiv.org/abs/2607.10128"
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
digest_dates: ["2026-09-24"]
digest_priority: "Read first; revised"
digest_section: "Energy-based models, statistical mechanics, stochastic dynamics, and spectral learning"
digest_announcement: "Revision"
source_paths: ["https://export.arxiv.org/api/query?id_list=2607.10128", "https://arxiv.org/abs/2607.10128", "https://arxiv.org/pdf/2607.10128", "https://api.datacite.org/dois/10.48550/arxiv.2607.10128"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "25d0df951363f217b828a0c8d612a2e4c0ff5b03b850a37bb136de5204afb68a"
datacite_json_sha256: "88771236862792a2a1449fad3547c1353a088a047ce66618c35829ea2bc88abb"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Energy-guided Recursive Model

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Recursive models show promise on reasoning and language tasks, yet their test-time scaling lacks a principled criterion for selecting trajectories or determining recurrent depth. We introduce \textbf{Energy-guided Recursive Model (ERM)}, which uses Hopfield-type memories of valid local and global structures to assign intrinsic energies to candidate trajectories. These energies guide candidate selection and suggest an effective range of recurrent depths, implying that deeper recurrence does not necessarily improve reasoning accuracy. They also enable sampling methods such as parallel tempering to improve exploration. For reasoning tasks, ERM achieves optimal solutions on Sudoku ($98.97\%$), Pencil Puzzle Bench (PPBench, $88.04\%$) and Maze ($99.30\%$), reaching the best accuracy in recursive modeling. On language modeling, ERM reduces RedPajama-V2 perplexity by $1.74\%$ with marginal inference overhead. The results support energy guidance as a practical framework for improving test-time scaling in recursive models.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Read first; revised**
- Ledger section: **Energy-based models, statistical mechanics, stochastic dynamics, and spectral learning**
- Listing status: Revision

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** ERM uses Hopfield-type local/global structure memories to assign trajectory energies, guide recurrent candidate selection, and support parallel tempering.

**Digest use / limitation:** The clearest direct energy-model item today. Its object is a reasoning trajectory, not the post-training state induced by a candidate datapoint.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2607.10128`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2607.10128
- Latest versioned abstract: https://arxiv.org/abs/2607.10128v3
- Latest versioned PDF: https://arxiv.org/pdf/2607.10128v3
- Official export API record: https://export.arxiv.org/api/query?id_list=2607.10128
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.10128
- Published: `2026-07-11`; latest update: `2026-09-23`
- Version history on live page: v1; v2; v3
- Retrieved arXiv abstract-page HTML SHA-256: `25d0df951363f217b828a0c8d612a2e4c0ff5b03b850a37bb136de5204afb68a`
- Retrieved DataCite JSON SHA-256: `88771236862792a2a1449fad3547c1353a088a047ce66618c35829ea2bc88abb`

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
- Reason: outside the frozen C2C proposition: EBM/statistical-mechanics lane
