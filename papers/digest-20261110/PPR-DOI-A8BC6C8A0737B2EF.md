---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A8BC6C8A0737B2EF
title: "ASCENT: Scale-Complementary External State for Frozen Long-Context Language Models"
authors: ["Xingjian Zhang"]
year: 2026
doi: "10.48550/arxiv.2611.10175"
doi_type: arxiv-repository-doi
arxiv: "2611.10175v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10175"
latest_url: "https://arxiv.org/abs/2611.10175"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: "arxiv-preprint; journal-ref: Array 32 (2026) 101399"
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-11-10
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "b2592d1ab3d63cd5b134412390337c8912526faa891a603df0c2f7574445a10a"
datacite_json_sha256: "9ba673746c405d301acd4e067dd66b6e4ec255e7e668f4474c441729ec541162"
arxiv_abs_html_sha256: "798c3ff4f2f259f4c468cdd12bd3f508243dccaf0cf481ee7a0d2248cd43857c"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# ASCENT: Scale-Complementary External State for Frozen Long-Context Language Models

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

- `Digest: November 10`; ledger line 164; section: CELL and 9D memory architecture; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **ASCENT: Scale-Complementary External State for Frozen Long-Context Language Models** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): With every reader frozen, a target-blind typed-state writer plus a bounded query-conditioned readout raises official 16K BABILong QA2+QA3 accuracy over the foundation reader by 10.50, 78.88 and 82.63 points at 0.5B, 1.5B and 3B Qwen2.5. A nine-panel 3 x 3 factorial over K=2/3/5 gives co-scaled NLL gains of .388, 2.099 and 7.406 nats with model-by-state interactions .781 [.539,1.023] and .968 [.671,1.264], while at 7B the four-slot state saturates (gain .6675) and the 3B-to-7B accuracy increment is -.1588. ([full text](https://arxiv.org/pdf/2611.10175v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This prices an external state against reader scale, which is the decision a 9D memory design has to make, and it reports the unfavorable cells instead of only the favorable ones. It does not establish the effect for a learned or schema-free writer: all three schema-free writers lost to no state at every scale, so the pattern is a property of this structured schema. ([full text](https://arxiv.org/pdf/2611.10175v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Official 16K BABILong QA2+QA3 accuracy gain over the frozen foundation reader rises with reader scale — 10.50 points [.0680,.1420] at 0.5B, 78.88 [.7616,.8159] at 1.5B, 82.63 [.8097,.8428] at 3B (Table 3, Ascent minus Foundation) (p. 13): "Table 3 reports the two prespecified Qwen2.5 curves. The official 16K curve increases from 10.50 to 78.88 to 82.63 percentage points."
- Both adjacent directional accuracy contrasts survive Holm family-wise correction, the second significant but marginal. — 68.38 points (pHolm = 3.43 x 10^-11) for 0.5B to 1.5B and 3.75 points (pHolm = 0.0255) for 1.5B to 3B, detected at achieved power about .52 against a 5.25-point minimum detectable effect at 80% (Table B.1) (p. 14): "increments are 68.38 points (pHolm = 3.43 × 10−11 ) and 3.75 points (pHolm =
0.0255). Both adjacent directional contrasts remain significant under familywise correction; the second is significant but marginal (Appendix B)."
- Co-scaled negative-log-likelihood gain and both model-by-state interactions are positive with simultaneous lower bounds above zero — .388, 2.099 and 7.406 nats on the co-scaled diagonal; interactions .781 [.539,1.023] and .968 [.671,1.264], Bonferroni-simultaneous over eight estimands, nine panels of 256 rows per cell (p. 14): "The co-scaled NLL gains increase from .388 to 2.099 to 7.406 nats (Fig. 3). Their adjacent increments are 1.711 [1.540,1.882] and 5.307 [5.053,5.561]."
- At 7B the four-slot state saturates and the accuracy increment from 3B to 7B is negative — gain .6675 at 7B, 3B-to-7B increment -.1588 [-.2055,-.1120] (p. 18): "reaches its ceiling; the gain is .6675, yielding a 3B-to-7B increment of"
- Three schema-free writers are worse than no state at every scale and none satisfies the registered co-scaling rule — gains -5.25/-17.50/-16.00 (sentence window), -5.00/-16.38/-11.63 (BM25 chain) and -5.50/-11.00/-5.38 (BGE-M3 hybrid) points at 0.5B/1.5B/3B; co-scaling collapses in all three (p. 38): "At the same one-to-three-slot budget, generic state constructions rarely retain the supporting facts, so the reader answers worse from them than from the full 16K context, the gains are negative at every scale, and they do not increase with reader scale in the registered sense."

- Boundary (search pipeline): Does not establish scale complementarity as a general property of external memory: the effect is tied to a structured-fact schema, and all three schema-free writers are worse than no state at every scale. Does not test a reader trained or adapted to the state, a learned writer, or natural non-templated text. Does not establish the accuracy ordering beyond 3B; it reverses at 7B and the 7B claim rests on NLL.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.10175v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.10175
- Versioned PDF: https://arxiv.org/pdf/2611.10175v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-19.xml` (SHA-256 `b2592d1ab3d63cd5b134412390337c8912526faa891a603df0c2f7574445a10a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10175 (captured bytes SHA-256 `9ba673746c405d301acd4e067dd66b6e4ec255e7e668f4474c441729ec541162`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 164

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

