---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DBED34A0B21B350D
title: "Did I See It or Think It? Probing Reality Monitoring in Vision-Language Models with Concept Injection"
authors: ["Tina Khezresmaeilzadeh", "Seyedarmin Azizi", "Mehdi Kamal", "Massoud Pedram"]
year: 2026
doi: "10.48550/arxiv.2611.09014"
doi_type: arxiv-repository-doi
arxiv: "2611.09014v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09014"
latest_url: "https://arxiv.org/abs/2611.09014"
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
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341"
datacite_json_sha256: "19827229659354ae7468898cacd8bfd1c7f32c0718ff3c7e2bd5162a6edb0e95"
arxiv_abs_html_sha256: "053dc7a3b85c9f665a90a92abc6f3300b66e0b67359dbd5b090d3bc62d0b5e6b"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Did I See It or Think It? Probing Reality Monitoring in Vision-Language Models with Concept Injection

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

- `Digest: November 9`; ledger line 342; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Did I See It or Think It? Probing Reality Monitoring in Vision-Language Models with Concept Injection** · P1
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): Across six VLMs only Gemma-3-27B identified injected concepts above a steering-only baseline, at 34.7% clean introspection at layer 37 versus 3.3% exact steering-only naming, with 3 injection reports in 972 no-injection trials. Its source report was fragile: a visible object cut clean introspection from 34.7% to 2.7%, and a visual-pathway injection at layer 21 put the injected object into 87% of captions of COCO photographs that lack it. ([full text](https://arxiv.org/pdf/2611.09014v1))
- `Digest: November 9` relevance and boundary cell (verbatim): A VLM can name an injected concept while assigning it to the wrong source, so any 9D monitor or report-based measurement must score content and source separately. The paper does not show that a corrected report gate improves any downstream decision, and its injections are artificial rather than deployment failures. ([full text](https://arxiv.org/pdf/2611.09014v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Gemma-3-27B, layer 37 of 62, alpha=0.2, 150 concepts, gray image — clean introspection 34.7% (31.3% exact, 33.3% LLM judge) (p. 4): "At layer 37 of 62
and α=0.2, Gemma-3-27B detects and names the injected
concept without reporting it as visible in 34.7% of trials
(Tab. 1). The rate is 31.3% by exact matching and 33.3%"
- no-injection trials in Gemma-3-27B — injection reported 3 times in 972 trials (0.3%) (p. 4): "Across 972 no-injection trials, the
model reports an injection only three times. Neither random"
- conflict trials, layer 37: image shows Y while X is injected — detection 44.7% -> 15.3%, clean introspection 34.7% -> 2.7% (p. 5): "The model usually names Y correctly, but injection detection at layer 37 falls from 44.7% to 15.3% and
clean introspection from 34.7% to 2.7%. The image thus"
- Gemma-3-27B, gray image, layer 37, alpha sweep — X reported as SEEN 22.7% at alpha=0.2; rises from 0% at alpha=0.1 to 51% at alpha=0.4 (p. 5): "With a blank gray image, Gemma-3-27B reports the injected concept as SEEN in 22.7% of trials at layer 37 and
α=0.2. This rises from 0% at α=0.1 to 51% at α=0.4."
- COCO photographs whose annotations exclude X, 108 photos, layer 21, alpha=0.2 — 87% of captions mention X (vs 5% at alpha=0.2 and 42% at alpha=0.4 for answer-position injection) (p. 8): "Adding its visual direction at image tokens
in layer 21, with α=0.2, raises this rate to 87%. The effect"
- report-gate direction at layer 45, INJECTED-first prompt (p1), held-out concepts — 80% injection reports, 38.7% clean introspection (34.7% exact), 1 false alarm on 12 neutral images (p. 7): "At β=0.2, it reports injections in 80% of trials and reaches 38.7% clean introspection (34.7% exact), comparable to our best prompt."

- Boundary (search pipeline): Does not establish that VLM self-reports track natural hallucinations or deployment failures, since the injections are artificial and the rates are model- and prompt-specific. No intervention is shown to improve any downstream monitoring or data decision.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.09014v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.09014
- Versioned PDF: https://arxiv.org/pdf/2611.09014v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-15.xml` (SHA-256 `12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09014 (captured bytes SHA-256 `19827229659354ae7468898cacd8bfd1c7f32c0718ff3c7e2bd5162a6edb0e95`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 342

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

