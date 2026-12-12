---
type: paper
provenance: external-literature
paper_id: PPR-DOI-91A6DAFE48C05E4C
title: "D-Scope: Decomposing and Steering Diffusion Transformers with Sparse Autoencoders"
authors: ["Xinyue Xu", "Jiahao Zhang", "Lijie Hu", "Peter Hase", "Hao Wang"]
year: 2026
doi: "10.48550/arxiv.2609.39625"
doi_type: arxiv-repository-doi
arxiv: "2609.39625v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.39625"
latest_url: "https://arxiv.org/abs/2609.39625"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: arxiv-preprint
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CV", "cs.AI"]
primary_category: "cs.CV"
digest_date: October 1
digest_section: "Mechanistic interpretability"
digest_priority: P1
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "5e03f60071c9e7348d564f2e4340103989ea10abe394ea5714dcf968f4c91063"
datacite_json_sha256: "962c1f240a8ce8fb980d3cc224ef39dd97fdf1cf45e3928106842990a365ea8f"
arxiv_abs_html_sha256: "6b27e23cd031fce2dce4b52c043b70f5bdf40a3e3a985ac28f1041193a88e69d"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# D-Scope: Decomposing and Steering Diffusion Transformers with Sparse Autoencoders

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label.
> The paper text, tables, figures, methods and results have **not** been audited for this note. The digest row is
> user-supplied triage by the digest author, not evidence and not a quotation from the paper. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- Digest date: October 1; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by digest author
- Digest title: D-Scope: Decomposing and Steering Diffusion Transformers with Sparse Autoencoders
- Version/evidence cell: v1; targeted full text
- Digest finding: D-Scope retrieves SAE decoder directions from visual evidence and tests spatially masked diffusion steering, finding that high reconstruction fidelity can coexist with low feature utilization and evidence coverage. [arXiv:2609.39625](https://arxiv.org/html/2609.39625v1) Contrastive retrieval improves regional target alignment over direct retrieval in the evaluated configurations, but outside-region preservation does not improve consistently and reported outputs use per-case best-of-sweep strength selection. [arXiv:2609.39625](https://arxiv.org/html/2609.39625v1)
- Digest relevance and boundary: Separate feature reconstruction, semantic retrieval, causal control, and collateral damage in any SAE-based data-value experiment; freeze strength selection before sealed evaluation. SigLIP 2 supplies retrieval, scoring, and strength selection, the dense oracle uses target-generation activations, and uncertainty is aggregated over three generation seeds rather than independent model retrainings. [arXiv:2609.39625](https://arxiv.org/html/2609.39625v1)

The digest's finding and boundary cells are frozen user-supplied triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2609.39625
- Versioned PDF: https://arxiv.org/pdf/2609.39625v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `5e03f60071c9e7348d564f2e4340103989ea10abe394ea5714dcf968f4c91063`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.39625 (captured bytes SHA-256 `962c1f240a8ce8fb980d3cc224ef39dd97fdf1cf45e3928106842990a365ea8f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 160

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

