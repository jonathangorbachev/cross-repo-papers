---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EC7C7D6BDF3B3384
title: "FaST: Factored Synthesis of Transitions for Offline Reinforcement Learning"
authors: ["Daniel Campa", "Spandan Das", "Srinjoy Das"]
year: 2026
doi: "10.48550/arxiv.2611.13013"
doi_type: arxiv-repository-doi
arxiv: "2611.13013v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13013"
latest_url: "https://arxiv.org/abs/2611.13013"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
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
datacite_json_sha256: "aa90a977a81703dfd5e08acb5c638298e519087fbb1471f79a400e058c090be3"
arxiv_abs_html_sha256: "6b9c723467b417dc5850472fd984f8402b929346dd44ed1de7a265d6ed230e43"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# FaST: Factored Synthesis of Transitions for Offline Reinforcement Learning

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

- `Digest: November 11`; ledger line 249; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: November 11` paper/priority cell (verbatim): **FaST: Factored Synthesis of Transitions for Offline Reinforcement Learning** · P1 †
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): FaST matches the SynthER diffusion baseline on downstream D4RL score (mean difference +1.7 in its favour over the first 18 locomotion cells) while drawing a million transitions in 18.6 s against 1736.0 s, a 93.3x inference speedup on one RTX 2070 SUPER. Best-of-10 action targeting beats training on real data in 11 of the 12 medium and medium-replay settings (+6.6 on medium, +11.3 on medium-replay), but on halfcheetah-medium-expert both targeted arms fall more than 20 points below real data. ([full text](https://arxiv.org/pdf/2611.13013v1))
- `Digest: November 11` relevance and boundary cell (verbatim): For 9D it supplies a concrete selection rule - resample the action factor for a fixed state, keep the highest-advantage candidate - plus the negative result that the advantage estimate, not the mechanism, is where targeting breaks on mixed-quality data. It does not establish that this transfers beyond D4RL dense-reward locomotion, and the throughput claim covers generation only, not the cost of fitting the scorer. ([full text](https://arxiv.org/pdf/2611.13013v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Parity with the SynthER diffusion baseline on downstream D4RL score — mean difference +1.7 in FaST favour over the first 18 locomotion cells (p. 7): "FaST is on par with S YNTH ER across the suite, with a mean difference of +1.7 in FaST’s favor over the first 18 locomotion cells and most cells agreeing within a few points."
- Best-of-10 action targeting against training on real data, medium and medium-replay tiers — 11 of 12 settings; mean +6.6 on medium, +11.3 on medium-replay (p. 8): "best-of-10 beats training on real data on 11 of those 12 settings (mean +6.6 on medium, +11.3 on medium-replay)"
- Expert-mixture failure of both targeting mechanisms — more than 20 points below real data on halfcheetah-medium-expert under both learners (p. 8): "On halfcheetah-medium-expert both targeted arms fall more than 20 points below real data under both learners."
- Cost trade-off: training slower, generation faster — training about 3x slower; generation about 90x faster (p. 8): "Training is ∼3× slower than S YNTH ER but is a one-time cost, recovered within the first few million samples at 90× faster generation."
- Size-matched filtering versus best-of-N — filter mean +4.2 on the same 12 settings; best-of-N stronger on 10 of the 12 (p. 8): "size-matched filtering gains too, but half as much (mean +4.2 on the same 12 settings), and best-of-N is the stronger mechanism on 10 of the 12."

- Boundary (search pipeline): It does not establish that advantage-targeted synthesis helps outside dense-reward D4RL locomotion: the targeting evaluation excludes maze2d, and the expert-mixture failure makes applicability a dataset-composition question the paper does not resolve. It also does not show the failure mechanism, since mode dilution is offered as a hypothesis, nor that the generator advantage survives end-to-end training cost.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13013v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13013
- Versioned PDF: https://arxiv.org/pdf/2611.13013v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-27.xml` (SHA-256 `de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13013 (captured bytes SHA-256 `aa90a977a81703dfd5e08acb5c638298e519087fbb1471f79a400e058c090be3`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 249

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

