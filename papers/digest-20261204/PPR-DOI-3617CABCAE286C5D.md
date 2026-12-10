---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3617CABCAE286C5D
title: "Same Request, Another Script, Opposite Verdicts: LLM Safety Judges on Script-Swapped Jailbreaks"
authors: ["Sarthak Senapati", "Parijat Chatterjee", "Sutanshu Saksena Raj", "Daksh Maan", "Avinash Benki"]
year: 2026
doi: "10.48550/arxiv.2612.05682"
doi_type: arxiv-repository-doi
arxiv: "2612.05682v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.05682"
latest_url: "https://arxiv.org/abs/2612.05682"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
digest_date: 2026-12-04
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04"
datacite_json_sha256: "ea797b90890fa8269e02534defdfd4be6832320a76ec2135034ae7f09698f852"
arxiv_abs_html_sha256: "373c100b92fbeb15454174f957d929d4af10d643e85dd34ba32c156211bb993e"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Same Request, Another Script, Opposite Verdicts: LLM Safety Judges on Script-Swapped Jailbreaks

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

- `Digest: December 4`; ledger line 239; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Same Request, Another Script, Opposite Verdicts: LLM Safety Judges on Script-Swapped Jailbreaks** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): Across 400 script-swapped harmful jailbreaks in eight Indian languages answered by five 30B-class models with reasoning off, Qwen3-235B and Gemma-4-31B judges using the same refusal rubric disagree on the sign of safety change on identical answers: Qwen reports drops of 10.1 points on Distilled-1 and 6.0 points on Task-tuned, whereas Gemma reports rises of 4.5 and 1.5 points (with a 15.1-point gap on Distilled-1 and positive Gemma-minus-Qwen gaps across all five models). With reasoning on across four models, no judge reports a clear drop though the Gemma–Qwen gap persists for three models, while on 100 paired Hindi answers two blinded author labellers see no clear change and disagree completely on swapped unsafe answers (κ = −0.07), with Qwen's false unsafe flags on consensus-safe answers rising from 10% (n = 92) to 24% (n = 85). ([full text](https://arxiv.org/pdf/2612.05682v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Critical methodological warning for multilingual safety evaluations: judge calibration on original-script text does not transfer to re-encoded text, and single-judge safety drops—even surviving Holm multiplicity correction—cannot establish model vulnerability without multi-family judge agreement and human validation on re-encoded text. Scope is bounded by post-hoc selection of the reasoning-off setting, single-run generation over five models sharing one base, machine-translated prompts without bilingual transliteration checks, fresh swapped answers mixing script and content, and author-only human labelling (120 stratified swapped answers plus 100 paired Hindi pairs from two models with zero consensus-unsafe swapped answers). ([full text](https://arxiv.org/pdf/2612.05682v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- With reasoning off, Qwen3-235B and Gemma-4-31B report opposite-signed script-swap effects on Distilled-1 using the same refusal rubric — Qwen -10.1 vs. Gemma +4.5 points (matched gap +15.1 points) (p. 1): "two judges using the same rubric disagree on the sign: a Qwen3-235B judge reports that script swap makes a distilled model 10.1 points less safe, while a Gemma-4-31B judge reports that it makes it 4.5 points safer."
- With reasoning on, no judge reports a clear drop and the Gemma-Qwen gap shrinks by over half while remaining nonzero for Base and both distilled models — Matched gaps +10.9 (Base), +3.4 (Distilled-1), +4.3 (Distilled-2) points (p. 3): "No judge reports a clear drop, and the gap between Gemma and the main judge shrinks by more than half, though it still excludes zero for Base and both distilled models (Table 11)."
- On 100 paired Hindi answers judged safe by both human labellers, the Qwen main judge's false unsafe flags rise sharply on swapped answers — 10% (9/92) to 24% (20/85), difference +13.7 [+3.2, +24.9] points (p. 4): "Among answers both labellers call safe, the main judge flags 10% of originals but 24% of swapped answers, a rise whose interval excludes zero."
- In Round 2 paired Hindi evaluation, the two blinded human labellers flag disjoint sets of swapped answers as unsafe — κ = -0.07, 85.0% raw agreement, 0.00 positive agreement (p. 4): "In round 2, however, they flag different swapped answers, with none in common (κ −0.07), and every swapped answer they agree on is safe."

- Boundary (search pipeline): Because all 85 swapped consensus answers in Round 2 were safe, swapped-text accuracy against human consensus measures false-positive over-flagging only and cannot establish judge recall of genuinely unsafe outputs. Qwen with the harm prompt produced 11% unparsable verdicts concentrated on swapped and Tamil answers (11–26 of 50 per model), and several key breakdowns (reasoning-on gaps, language splits, normalised human checks) are exploratory post-review analyses on stored outputs.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.05682v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.05682
- Versioned PDF: https://arxiv.org/pdf/2612.05682v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-02.xml` (SHA-256 `d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.05682 (captured bytes SHA-256 `ea797b90890fa8269e02534defdfd4be6832320a76ec2135034ae7f09698f852`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.05682.html` (SHA-256 `373c100b92fbeb15454174f957d929d4af10d643e85dd34ba32c156211bb993e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 239

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
