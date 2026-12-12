---
type: paper
provenance: external-literature
paper_id: PPR-DOI-37996BA2AA40D49D
title: "MemoWM: How World Models Change What Agents Need to Remember"
authors: ["Bingfan Zeng", "Zhisheng Chen", "Chenbo Sang", "Zhengwei Xie", "Jinpeng Wang", "Xiangchen Guan", "Rui Qian", "Zheng Lu", "Jingwei Song"]
year: 2026
doi: "10.48550/arxiv.2610.10778"
doi_type: arxiv-repository-doi
arxiv: "2610.10778v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10778"
latest_url: "https://arxiv.org/abs/2610.10778"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b"
datacite_json_sha256: "cf31d5e03470d8c4527b0dc78875567527a2397ff3260d794698db38fe52e044"
arxiv_abs_html_sha256: "4b12cf29ad109c2997251b0090d4cb2a2ea6b62b22730b239e3d0b0f8978d452"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# MemoWM: How World Models Change What Agents Need to Remember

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

- `Digest: October 7–8`; ledger line 263; section: CELL and 9D memory architecture; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **MemoWM: How World Models Change What Agents Need to Remember** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Across five long-term agent-memory benchmarks MemoWM reports 42.42% average answer accuracy, 2.62 points above the strongest baseline, at 53.9% less experience-specific storage than MIRIX; under matched distortion its gated retention uses 2,354.2 bits/state against 17.0-25.5% overheads for state-independent or coordinate-independent gates. ([full text](https://arxiv.org/pdf/2610.10778v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): It answers what to store once a world model predicts the environment, directly relevant to World 3-style persistent-memory evaluation; it is web/GUI-agent evidence and does not establish carry-over to embodied or robot memory or the value of an individual stored experience. ([full text](https://arxiv.org/pdf/2610.10778v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Headline accuracy and storage across the five benchmarks — 42.42%; +2.62 pp; -53.9% (p. 1): "MemoWM
achieves 42.42% average answer accuracy, exceeding the strongest baseline by
2.62 percentage points, while reducing average experience-specific storage by
53.9% relative to MIRIX"
- Highest mean accuracy at the lowest experience-specific storage — 42.42% (p. 7): "It obtains the highest mean answer accuracy (42.42%, Table 1) while using the lowest
experience-specific storage on every benchmark."
- Matched-distortion task-aware gating has the lowest rate — +17.0% (Static-e), +25.5% (Uniform-V) overhead (p. 9): "Under matched
distortion, MemoWM has the lowest rate
(Table 3). Static-e and Uniform-V incur 17.0%
and 25.5% overhead, respectively"
- World-model reconstruction vs previous-state copying — 0.1280 -> 0.0867 bit; 57.10% -> 60.18% (p. 9): "it reduces answerNLL distortion from 0.1280 to 0.0867 bit and improves final accuracy from 57.10% to 60.18%"
- Larger world models lower the recurring coding rate — ~4,510 -> 4,070 bits/transition (p. 8): "the coding rate
drops from about 4,510 to 4,070 bits/transition"
- Closed-loop reconstruction stability over 40 rollout steps — 0.006-0.021 bit; 4.4-23.1 bits/state (p. 9): "closed-loop reconstruction adds only 0.006–0.021 bit of answerNLL distortion and 4.4–23.1 bits/state of storage"

- Boundary (search pipeline): It does not establish that the task-impact retention prior transfers to embodied or robot memory, nor that omitting coordinates preserves closed-loop task success outside the five tested web/GUI benchmarks. It shows a storage/accuracy trade-off under ideal (plus one verified physical) code accounting, not an unbiased estimate of the value of an individual stored observation for a particular learner.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.10778v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.10778
- Versioned PDF: https://arxiv.org/pdf/2610.10778v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-17.xml` (SHA-256 `f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10778 (captured bytes SHA-256 `cf31d5e03470d8c4527b0dc78875567527a2397ff3260d794698db38fe52e044`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 263

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

