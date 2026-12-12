---
type: paper
provenance: external-literature
paper_id: PPR-DOI-87CC4CEBDC713435
title: "Are Stated Reasoning Steps Causally Load-Bearing?"
authors: ["Abhiram Bhupatiraju", "Rayan Nyaupane"]
year: 2026
doi: "10.48550/arxiv.2609.27038"
doi_type: arxiv-repository-doi
arxiv: "2609.27038v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.27038"
latest_url: "https://arxiv.org/abs/2609.27038"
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
digest_dates: ["2026-09-24"]
digest_priority: "Promote"
digest_section: "Mechanistic interpretability, representation geometry, and causal diagnostics"
digest_announcement: "New listing"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.27038", "https://arxiv.org/abs/2609.27038", "https://arxiv.org/pdf/2609.27038", "https://api.datacite.org/dois/10.48550/arxiv.2609.27038"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "5637ffac7d3142be114a8a5b7a75f9146edb4c09da78bdaed0b0a7c6d831e346"
datacite_json_sha256: "39c8bc1e1e04db3e9a5c20e7d2a2633a4acb5e9179286acfa51b412af94f125c"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "directly relevant"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Are Stated Reasoning Steps Causally Load-Bearing?

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Chain-of-thought (CoT) monitoring assumes that the reasoning a model writes reflects the computation that directly produces its answer. Previous faithfulness metrics have been predominantly behavioral, as they simply edit the reasoning text and observe the resulting answer. However, our methodology aims to measure faithfulness causally at the activation level, specifically on self-generated reasoning. Unlike previous causal audits, which measure degradation, our interventions carry a known predicted target. In this way, each patch should switch the answer to a specific counterfactual entity derivable by construction. Specifically, we use synthetic multi-hop lookup tasks (2-6 hops). We patch the residual stream at the token span where the model states each intermediate step with the corresponding activations from a counterfactual run. For Qwen3-4B, 76.9% +/- 2.8% of stated steps are causally load-bearing (CLB) at the most responsive mid-network layer (random-position null: 11.3%; patching the underlying prompt fact: 83%, so stated steps carry approximately 96% of the achievable effect). Moreover, the standard behavioral test on the same items yields 88.2%, which overstates causal faithfulness by 11.4 percentage points (item-matched; 111:14 discordant pairs, p < 1e-15) and, for the easiest items, by up to 20 percentage points. This gap also has a clear capability dimension. Qwen3-1.7B is far less causally faithful overall (54.8%), with its faithfulness collapsing as reasoning depth increases (68% at 2 hops to 30% at 6), while Qwen3-4B remains relatively flat. Although stated reasoning can be causally meaningful, standard behavioral tests tend to overestimate its causal faithfulness, particularly on easier examples where model reasoning appears most fluent.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **Mechanistic interpretability, representation geometry, and causal diagnostics**
- Listing status: New listing

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** Counterfactual residual-stream patching targets a known answer; stated-step causal faithfulness is lower than the behavioral text-edit estimate on synthetic multi-hop tasks.

**Digest use / limitation:** Prefer target-correct counterfactuals over generic degradation. Layer selection and synthetic-task scope matter.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.27038`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.27038
- Latest versioned abstract: https://arxiv.org/abs/2609.27038v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.27038v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.27038
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.27038
- Published: `2026-09-22`; latest update: `2026-09-22`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `5637ffac7d3142be114a8a5b7a75f9146edb4c09da78bdaed0b0a7c6d831e346`
- Retrieved DataCite JSON SHA-256: `39c8bc1e1e04db3e9a5c20e7d2a2633a4acb5e9179286acfa51b412af94f125c`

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

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **directly relevant**.
- Reason: Activation patching with a known predicted counterfactual target, on Qwen3-4B (the C2C sender) and Qwen3-1.7B, with a random-position null (11.3%) and a prompt-fact ceiling (83%). This is the endpoint structure the belief-transport Step 4 needs: a patch must move the receiver to a specific derivable target, not merely degrade it. Also documents a behavioral-vs-causal gap of 11.4 points on item-matched pairs.
- Limit: Same model family as the sender; residual-stream patching, not cache write; task is synthetic multi-hop lookup, not the bridge's QA set.
