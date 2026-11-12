---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EF85054EECFC509E
title: "A Definition of Catastrophic Performance"
authors: ["Henrik Marklund", "Alex Infanger", "Benjamin Van Roy"]
year: 2026
doi: "10.48550/arxiv.2611.06219"
doi_type: arxiv-repository-doi
arxiv: "2611.06219v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.06219"
latest_url: "https://arxiv.org/abs/2611.06219"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-11-09
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a"
datacite_json_sha256: "bf4e81ee128fac2426c066995a13900186d2309d9c63a2dde47dd9d5095fce78"
arxiv_abs_html_sha256: "7a57f289058e7305fdf4540c9feb68149af334adea1219232469cf580fc55e13"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# A Definition of Catastrophic Performance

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

- `Digest: November 9`; ledger line 416; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **A Definition of Catastrophic Performance** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; targeted full text; Mon listing; prior digest; prior search
- `Digest: November 9` finding cell (verbatim): The paper defines performance as eta-catastrophic when V <= eta V_perp + (1 - eta) V_empty for eta in [0,1], with baseline value from the no-agent trajectory and orthogonal value from the simplest trajectory distribution independent of the true reward, and states the definition is meaningful only when V_empty exceeds V_perp. In its gridworld example (n = 48, sigma = 5, gamma = 0.9, q = p = 0.2) baseline value is about 7.8 against orthogonal value 0, split into about 4.1 from the contemporary state and about 3.7 from continued human activity. ([full text](https://arxiv.org/pdf/2611.06219v2))
- `Digest: November 9` relevance and boundary cell (verbatim): The paper supplies a definition and an exactly computed toy example, not an estimator: orthogonal value rests on a minimum-description-length choice that depends on the programming language, and the Minecraft argument is explicitly informal. It can therefore specify what a 9D safety measurement would have to compare against, but not yet turn that measurement into a decision about which intervention is safe. ([full text](https://arxiv.org/pdf/2611.06219v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The definition is only meaningful when the no-agent baseline exceeds the orthogonal floor, which the paper treats as the typical case. — eta-catastrophic if V <= eta V_perp + (1 - eta) V_empty; requires V_empty > V_perp (p. 7): "This definition is only meaningful if the baseline value V ∅ exceeds the orthogonal value V ⊥ ."
- The didactic gridworld is instantiated at a specific parameter setting. — n = 48, sigma = 5, gamma = 0.9, q = p = 0.2 (p. 9): "To make things even more concrete, let us assume the following parameter values: n = 48, σ = 5,
γ = 0.9, q = p = 0.2."
- The uniform distribution over Minecraft states has a very short program, which is the basis of the informal catastrophe argument. — L_uniform = 12 symbols (p. 12): "Luniform = 12."
- The appendix proves a complexity bound implying that a simple distribution cannot concentrate mass on rare, complex states. — complex states must appear late in the probability ordering (Lemma 3, Proposition 3) (p. 21): "The preceding lemma implies that complex elements must have high probability index."
- The authors concede that baseline value need not exceed orthogonal value in every environment. — contrived examples can make the gap negative (p. 9): "recognizing that there exist contrived examples where the gap can be negative."

- Boundary (search pipeline): Does not establish that baseline value exceeds orthogonal value in realistic environments, nor that any real agent's performance falls in the eta-catastrophic region, and it provides no operational estimator for orthogonal value. The Minecraft argument is informal and language-dependent, so it does not show that a simple trajectory distribution is catastrophic in any deployed system.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.06219v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.06219
- Versioned PDF: https://arxiv.org/pdf/2611.06219v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-12.xml` (SHA-256 `d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.06219 (captured bytes SHA-256 `bf4e81ee128fac2426c066995a13900186d2309d9c63a2dde47dd9d5095fce78`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 416

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

