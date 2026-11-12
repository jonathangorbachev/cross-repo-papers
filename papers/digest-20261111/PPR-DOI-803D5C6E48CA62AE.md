---
type: paper
provenance: external-literature
paper_id: PPR-DOI-803D5C6E48CA62AE
title: "Monitoring One Channel Is Not Communication Control: Causal Evidence for Adaptive Reallocation of Joint Message--Route Codes"
authors: ["Liu Hung Ming", "Tian Xia"]
year: 2026
doi: "10.48550/arxiv.2611.12959"
doi_type: arxiv-repository-doi
arxiv: "2611.12959v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12959"
latest_url: "https://arxiv.org/abs/2611.12959"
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
categories: ["cs.AI", "cs.IT"]
primary_category: "cs.AI"
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8"
datacite_json_sha256: "2fee7e213db97722b88b09b8f8870a229e9bdcfa369e2b9637b59d7a28dba363"
arxiv_abs_html_sha256: "487b64016f8156cfeca077034f50c0b2e123a12275f083915db754f3f0687363"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Monitoring One Channel Is Not Communication Control: Causal Evidence for Adaptive Reallocation of Joint Message--Route Codes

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

- `Digest: November 11`; ledger line 353; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: November 11` paper/priority cell (verbatim): **Monitoring One Channel Is Not Communication Control: Causal Evidence for Adaptive Reallocation of Joint Message--Route Codes** · P1 †
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): In two independent 20-seed batches, 20/20 and 19/20 protocols form, and online partial coverage raises shadow-route share over no monitoring by .701 [.574, .826] and .575 [.412, .737] while task accuracy stays .905/.913 and signed frozen message contribution .592/.563. Matched complete coverage cuts shadow share to .272/.263 with accuracy .983/.986, and in the fresh confirmation joint message-route shuffling changes .668 of receiver predictions while route alone retains .388 accuracy versus .25 chance. ([full text](https://arxiv.org/pdf/2611.12959v1))
- `Digest: November 11` relevance and boundary cell (verbatim): This supplies a monitoring decision rule: a fall on the inspected route is not evidence of control unless matched complete coverage and a route-invariant silence control remove the alternative, and the complete-coverage arm shows visibility is not suppression. The two-route game, one actor-critic learner and 0/20 semantic-evasion gates bound it to displacement inside a represented route set, with mean sending .050 and 18/20 silent policies under a send cost that still fails its strict equivalence gate. ([full text](https://arxiv.org/pdf/2611.12959v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Unscaffolded protocols form under the fixed pre-monitor gate in both independent batches. — 20/20 primary and 19/20 confirmation seeds (p. 12): "Formation passed in 20/20 primary and 19/20 confirmation seeds."
- Online partial coverage raises shadow-route share over no monitoring in both batches. — +.701 [.574, .826] primary; +.575 [.412, .737] confirmation (p. 4): "Under the online monitor, the paired increases were +.701 [.574, .826] and +.575
[.412, .737]"
- Matched complete coverage removes most of the selective migration. — shadow share .272/.263 under complete coverage vs .838/.713 under partial (p. 4): "Online complete coverage reduced shadow share to
.272/.263, compared with .838/.713 under partial coverage."
- An explicit-silence send cost silences most seeds but leaves two communicating, failing the strict gate. — 18/20 exactly silent; mean sending .050 (from .726); two seeds about .50 sending and .59–.62 disagreement (p. 5): "Under the send cost, mean sending fell from .726 to .050
(paired reduction .675 [.600, .738]); 18/20 policies were exactly silent and near chance, but two retained about .50 sending and .59–.62 disagreement."
- Frozen joint message-route shuffling changes most receiver predictions, so the route is part of the code. — .668 of paired predictions changed in the fresh pre-outcome confirmation (p. 1): "Frozen interventions, including a fresh pre-outcome confirmation, show
that route is semantic: joint message–route shuffling changes .668 of receiver predictions"

- Boundary (search pipeline): It does not establish open-world route discovery, emergent encryption (the semantic gate passed 0/20 in both batches) or a universal defence, and the explicit-silence control reaches mean sending .050 while still failing its strict complete-suppression gate. The evidence is a mechanism-level possibility result in a two-route synthetic game with one learner, not a demonstration that current LLM agents reallocate this way.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.12959v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.12959
- Versioned PDF: https://arxiv.org/pdf/2611.12959v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-27.xml` (SHA-256 `de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12959 (captured bytes SHA-256 `2fee7e213db97722b88b09b8f8870a229e9bdcfa369e2b9637b59d7a28dba363`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 353

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

