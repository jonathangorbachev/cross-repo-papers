---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5F95E4E7939FBFF0
title: "CausalNTP: A World-Model Recipe for Causal Next-Token Prediction under Noisy Training-data"
authors: ["Devansh Arpit"]
year: 2026
doi: "10.48550/arxiv.2611.28369"
doi_type: arxiv-repository-doi
arxiv: "2611.28369v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.28369"
latest_url: "https://arxiv.org/abs/2611.28369"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b"
datacite_json_sha256: "af3c266b97613832ee8f37192610243b67e57f9e252007c73493334c41928263"
arxiv_abs_html_sha256: "972d981fc06d55e321705ce3a27f3adf7e0d9789eff24338d387e5c8f301885f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# CausalNTP: A World-Model Recipe for Causal Next-Token Prediction under Noisy Training-data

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

- `Digest: November 30–December 3`; ledger line 133; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **CausalNTP: A World-Model Recipe for Causal Next-Token Prediction under Noisy Training-data** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Formalizing next-token prediction (NTP) over causal DAGs shows standard NTP fails to ignore spurious left-context tokens regardless of scale, whereas the authors' objective and its Occam-minimal circuit realization read only causal parents even under corrupted training targets and out-of-distribution inputs. Its practical approximation, CausalNTP, lifts GSM8K accuracy under adversarial hints and irrelevant context from 60.0% to 70.6% with clean targets and from 44.1% to 59.9% when 10% of training targets are wrong. ([abstract](https://arxiv.org/abs/2611.28369))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Links pre/mid-training objective design to out-of-distribution robustness and resistance to spurious context cues under noisy supervision. Abstract-only: omits the concrete CausalNTP loss/algorithmic overhead, base model architectures, clean-input GSM8K accuracy, and evaluations outside GSM8K. ([abstract](https://arxiv.org/abs/2611.28369))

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

- Current record page: https://arxiv.org/abs/2611.28369
- Versioned PDF: https://arxiv.org/pdf/2611.28369v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-06.xml` (SHA-256 `5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.28369 (captured bytes SHA-256 `af3c266b97613832ee8f37192610243b67e57f9e252007c73493334c41928263`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.28369.html` (SHA-256 `972d981fc06d55e321705ce3a27f3adf7e0d9789eff24338d387e5c8f301885f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 133

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
