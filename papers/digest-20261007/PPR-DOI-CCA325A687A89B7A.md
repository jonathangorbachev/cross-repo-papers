---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CCA325A687A89B7A
title: "A theory of platonic representations in language models"
authors: ["Darshil Doshi", "Wenjie Zhou", "Corinna Elena Wegner", "Daniel J. Korchinski", "Santiago Acevedo", "Matthieu Wyart"]
year: 2026
doi: "10.48550/arxiv.2610.07168"
doi_type: arxiv-repository-doi
arxiv: "2610.07168v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07168"
latest_url: "https://arxiv.org/abs/2610.07168"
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
categories: ["cs.LG", "cs.CL", "stat.ML"]
primary_category: "cs.LG"
digest_date: October 7
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f"
datacite_json_sha256: "223e0684473d68c4e203d48b94755098c98a176e231a87e0514d083e53a86ada"
arxiv_abs_html_sha256: "17154852ae3504bdc07ee0bb8f3e587e358fa6bb34b59f7627972f80b33485d1"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# A theory of platonic representations in language models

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

- `Digest: October 7`; ledger line 457; section: Representation-space visualization and mechanistic interpretation; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **A theory of platonic representations in language models** · P3 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): The authors generate synthetic languages from probabilistic context-free grammars sharing upper-level but not lower-level production rules and show that encoding the belief-propagation messages of the Bayes-optimal next-token predictor in successive layers yields analytical predictions agreeing well with trained transformers, explaining mid-layer cross-lingual similarity peaks and their strengthening with language proximity, model quality, and data exposure. The framework distinguishes similarity (shared neighborhood geometry) from alignment (shared coordinates, predicted when code-switched data is abundant) and predicts that subtracting each layer's component linearly predictable from the preceding layer increases cross-lingual similarity, which the authors confirm in pretrained LLMs. ([abstract](https://arxiv.org/abs/2610.07168))
- `Digest: October 7` relevance and boundary cell (verbatim): It is a theory item at the edge of 9D's representation program, giving layerwise predictions about when coordinate alignment arises across languages. Abstract-only: no model scales, layer counts, or effect sizes are reported, the synthetic-grammar setting cannot establish that the account holds for natural-language training, and no learning or closed-loop consequences are tested. ([abstract](https://arxiv.org/abs/2610.07168))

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

- Current record page: https://arxiv.org/abs/2610.07168
- Versioned PDF: https://arxiv.org/pdf/2610.07168v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-03.xml` (SHA-256 `cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07168 (captured bytes SHA-256 `223e0684473d68c4e203d48b94755098c98a176e231a87e0514d083e53a86ada`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 457

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

