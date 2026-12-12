---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9FB269E65F4D602F
title: "SAGE: Mitigating Long-Horizon Reasoning Biases via Topological Guidance"
authors: ["Xinyue Zeng", "Jiawei Zhang", "Yujun Yan", "Dawei Zhou"]
year: 2026
doi: "10.48550/arXiv.2609.30192"
doi_type: arxiv-repository-doi
arxiv: "2609.30192v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.30192"
latest_url: "https://arxiv.org/abs/2609.30192"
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
digest_priority: "Watch"
digest_section: "Reasoning, causal audits, validation, and selective compute"
digest_announcement: "New; v1; abstract"
digest_link_title: "SAGE: Mitigating Long-Horizon Reasoning Biases via Topological Guidance"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.30192", "https://arxiv.org/abs/2609.30192", "https://arxiv.org/pdf/2609.30192", "https://api.datacite.org/dois/10.48550/arXiv.2609.30192"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "bbc6b2834e837d106de855d3bcb8c02e95e05b1dd83e572c7042de5017b5060b"
datacite_json_sha256: "f746e0542f76192c0e635627c0646394e24bdb089288e1712280fc44316771b7"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# SAGE: Mitigating Long-Horizon Reasoning Biases via Topological Guidance

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Long-horizon reasoning remains a central challenge for large language models (LLMs) under sparse-reward regimes. We argue that this brittleness arises from two biases induced by complex reasoning spaces: an exploration bias, where models are drawn toward locally plausible but structurally unstable branches, and a compounding bias, where small local deviations accumulate across depth and suppress rare rewards. We introduce Symbolic Closure Analysis (SCA) as a theoretical lens characterizing how branching structures and sparse rewards induce these biases in long-horizon reasoning with local admissibility, and as a design principle for structural priors in less formal reasoning tasks. Motivated by this analysis, we propose SAGE (Structural Admissibility-Guided Exploration), a unified framework that injects structural guidance to alleviate exploration bias and compounding bias in long-horizon reasoning. SAGE combines two complementary structural guidance: algebraic sparsification, which projects locally admissible candidates onto operator-indexed algebraic subspaces to suppress spurious branching and mitigate exploration bias, and hyperbolic structural guidance, which embeds reasoning states into a negatively curved space to provide dense depth-wise signals and mitigate compounding bias. Across 12 benchmarks and 7 model families, SAGE outperforms competitive baselines. In particular, SAGE achieves up to an 8-fold improvement on the Andrews-Curtis problem, an open real-world long-horizon task. Code is available at: https://github.com/Susan571/SAGE-NeurIPS2026.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Watch**
- Ledger section: **Reasoning, causal audits, validation, and selective compute**
- Listing status: New; v1; abstract
- Digest link title: "SAGE: Mitigating Long-Horizon Reasoning Biases via Topological Guidance"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** SAGE uses algebraic sparsification and hyperbolic guidance for long-horizon reasoning, reporting benefits across 12 benchmarks and seven model families.

**Digest use / limitation:** Structural priors merit testing; the broad empirical gains do not establish the same mechanism across all informal tasks.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.30192`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.30192
- Latest versioned abstract: https://arxiv.org/abs/2609.30192v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.30192v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.30192
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.30192
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `bbc6b2834e837d106de855d3bcb8c02e95e05b1dd83e572c7042de5017b5060b`
- Retrieved DataCite JSON SHA-256: `f746e0542f76192c0e635627c0646394e24bdb089288e1712280fc44316771b7`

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
