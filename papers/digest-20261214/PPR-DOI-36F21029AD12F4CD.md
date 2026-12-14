---
type: paper
provenance: external-literature
paper_id: PPR-DOI-36F21029AD12F4CD
title: "One-Layer Transformers Provably Learn In-Context K-Nearest Neighbor Prediction with Chain-of-Thought"
authors: ["Lyumin Wu", "Yuan Cao"]
year: 2026
doi: "10.48550/arxiv.2610.16798"
doi_type: arxiv-repository-doi
arxiv: "2610.16798v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.16798"
latest_url: "https://arxiv.org/abs/2610.16798"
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
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-14
digest_section: "Model dynamics and physics"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c"
datacite_json_sha256: "87aebbd63ce1b445048457a3235ac9c38bc683ebb85aff353c5c1936b07a38d2"
arxiv_abs_html_sha256: "08cfdadbf2e2e31e07517dc7dd8f6ae20bc029a46090f56bde60a39829f98e53"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# One-Layer Transformers Provably Learn In-Context K-Nearest Neighbor Prediction with Chain-of-Thought

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label. This digest is **first-party**: produced by this vault's own
> literature-window-digests pipeline (screening and annotation drafted by agent readers, parent-verified),
> not supplied by an outside author; its cells remain triage, not evidence. The paper text, tables, figures,
> methods and results have **not** been audited for this note. Repository DOI establishes no journal
> publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- `Digest: December 14`; ledger line 171; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **One-Layer Transformers Provably Learn In-Context K-Nearest Neighbor Prediction with Chain-of-Thought** · P2
- `Digest: December 14` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: December 14` finding cell (verbatim): Proves a negative result that one-layer softmax-attention transformers without Chain-of-Thought (CoT) fail to extend 1-NN in-context prediction to odd K>1 nearest neighbors even on well-separated binary classification tasks, due to difficulty attending to the 2nd through K-th neighbors. Constructs an explicit one-layer transformer solving K-NN via CoT, proves gradient descent recovers it under stylized training, and shows generalization to a broader test class. ([abstract](https://arxiv.org/abs/2610.16798))
- `Digest: December 14` relevance and boundary cell (verbatim): Relevant to model dynamics and reasoning theory by formally separating single-pass versus CoT-augmented one-layer attention and proving gradient-descent learnability. Abstract-only: restricted to a stylized one-layer analytical setup with no empirical verification, convergence rates, or multi-layer scaling. ([abstract](https://arxiv.org/abs/2610.16798))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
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

- Current record page: https://arxiv.org/abs/2610.16798
- Versioned PDF: https://arxiv.org/pdf/2610.16798v2
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-00.xml` (SHA-256 `4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.16798 (captured bytes SHA-256 `87aebbd63ce1b445048457a3235ac9c38bc683ebb85aff353c5c1936b07a38d2`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2610.16798.html` (SHA-256 `08cfdadbf2e2e31e07517dc7dd8f6ae20bc029a46090f56bde60a39829f98e53`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 171

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
