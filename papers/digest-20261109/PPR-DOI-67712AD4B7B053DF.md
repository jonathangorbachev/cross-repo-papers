---
type: paper
provenance: external-literature
paper_id: PPR-DOI-67712AD4B7B053DF
title: "Exposing the Illusion of Erasure in Knowledge Editing for LLMs"
authors: ["Advik Raj Basani", "Anshuman Chhabra"]
year: 2026
doi: "10.48550/arxiv.2606.23276"
doi_type: arxiv-repository-doi
arxiv: "2606.23276v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2606.23276"
latest_url: "https://arxiv.org/abs/2606.23276"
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
categories: ["cs.LG", "cs.AI", "cs.CR"]
primary_category: "cs.LG"
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "27f339e87da7e60d07c18f7040da098a155b524c4852a619b89dfce9d9be3846"
datacite_json_sha256: "efed5aa611f41d33ebee281e3ca3677bd778376bee19ba9085c71a8b9b611c73"
arxiv_abs_html_sha256: "e1a7bebbc40b91665f122e9b6e553c0982a0eb7ec7fe0a7c368734830903e409"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Exposing the Illusion of Erasure in Knowledge Editing for LLMs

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

- `Digest: November 9`; ledger line 348; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Exposing the Illusion of Erasure in Knowledge Editing for LLMs** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v3; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): Examining knowledge editing from an adversarial elicitation perspective, the paper reports that edited knowledge is often not fully erased and continues to surface across diverse model architectures, and that low-rank updates redistribute existing knowledge within the representation space rather than overwrite it. It characterizes the methods as targeted suppression that reduces the likelihood of expressing original facts, with edited knowledge lying in narrow, anisotropic loss regions that are highly sensitive to perturbation and vulnerable to indirect prompting and adversarial attacks. ([abstract](https://arxiv.org/abs/2606.23276))
- `Digest: November 9` relevance and boundary cell (verbatim): Shows that weight-level edits suppress rather than remove knowledge and sit in narrow, perturbation-sensitive regions, which is prior art for treating a write as interference rather than replacement in a 9D memory system. Abstract-only: the evidence is adversarial elicitation and loss-landscape analysis of knowledge-editing methods, so it does not quantify retained capacity or show that an energy-based or decoder-aligned write would behave the same way. ([abstract](https://arxiv.org/abs/2606.23276))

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

- Current record page: https://arxiv.org/abs/2606.23276
- Versioned PDF: https://arxiv.org/pdf/2606.23276v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-06.xml` (SHA-256 `27f339e87da7e60d07c18f7040da098a155b524c4852a619b89dfce9d9be3846`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.23276 (captured bytes SHA-256 `efed5aa611f41d33ebee281e3ca3677bd778376bee19ba9085c71a8b9b611c73`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 348

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

