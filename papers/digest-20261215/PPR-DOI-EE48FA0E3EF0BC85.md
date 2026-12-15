---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EE48FA0E3EF0BC85
title: "How Many Bits Do Activation Crossings Reveal in ReLU Training?"
authors: ["Jiaxuan Guo", "Youran Sun", "Jingxin Yang", "Fritz B. Prinz"]
year: 2026
doi: "10.48550/arxiv.2612.21363"
doi_type: arxiv-repository-doi
arxiv: "2612.21363v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21363"
latest_url: "https://arxiv.org/abs/2612.21363"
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
categories: ["cs.LG", "cs.IT", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-15
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c"
datacite_json_sha256: "98cdaf6352923cb8bfffd4b59fb25024c064b0964c407cdc382a6e4e0ca5318e"
arxiv_abs_html_sha256: "6ccf7327ccc0ae64d2b855fcf20ef184d3da5419663b57107645f161730ab709"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# How Many Bits Do Activation Crossings Reveal in ReLU Training?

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

- `Digest: December 15`; ledger line 277; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **How Many Bits Do Activation Crossings Reveal in ReLU Training?** · P2
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): The authors quantify how many bits beyond the initial function and NTK are needed to predict two-given-task gradient-step training (step size hm) of a width-m two-layer ReLU network under weight perturbations up to zeta (with 1+W/zeta <= m^{O(1)}), proving an O((1+k) log m) upper bound when moved weights have at most k activation-crossing units. For one input with labels +/-1 and h <= 1/16, networks sharing function and NTK but differing on 2 <= k <= m crossing units need order k log m bits at error proportional to k/m, whereas non-crossing networks need zero bits on collinear origin-passing inputs but order log m bits after one step on other unit-ball inputs. ([abstract](https://arxiv.org/abs/2612.21363))
- `Digest: December 15` relevance and boundary cell (verbatim): Information-theoretic boundary separating NTK kernel behavior from finite-width feature learning in mean-field ReLU training dynamics. Abstract-only: limited to width-m two-layer ReLU networks and single-step updates without empirical validation or deep-network extensions. ([abstract](https://arxiv.org/abs/2612.21363))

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

- Current record page: https://arxiv.org/abs/2612.21363
- Versioned PDF: https://arxiv.org/pdf/2612.21363v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-06.xml` (SHA-256 `c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.21363 (captured bytes SHA-256 `98cdaf6352923cb8bfffd4b59fb25024c064b0964c407cdc382a6e4e0ca5318e`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.21363.html` (SHA-256 `6ccf7327ccc0ae64d2b855fcf20ef184d3da5419663b57107645f161730ab709`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 277

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
