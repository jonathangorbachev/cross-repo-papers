---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8BEB9FA7B3B425D4
title: "SCOPE: Certified Theorem Proving with a Language Model as the Policy Planner"
authors: ["Hanchao Zhou", "Jialei Li"]
year: 2026
doi: "10.48550/arxiv.2610.08319"
doi_type: arxiv-repository-doi
arxiv: "2610.08319v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.08319"
latest_url: "https://arxiv.org/abs/2610.08319"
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
digest_date: October 7
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "ee594e12483822fb31ead0f2a78bb9848cd39069e346688d91a8c94c8f15912b"
datacite_json_sha256: "14fe426dd7871546d8730d2ecafe4e04e7da009fa362da657ecaab6720a6465a"
arxiv_abs_html_sha256: "b6d133bc6a4ce8749b6ae71ebfaced8cf163877790d80721e9d5624b64386f01"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# SCOPE: Certified Theorem Proving with a Language Model as the Policy Planner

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

- `Digest: October 7`; ledger line 494; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **SCOPE: Certified Theorem Proving with a Language Model as the Policy Planner** · P1
- `Digest: October 7` status/evidence cell (verbatim): New; v1; targeted full text
- `Digest: October 7` finding cell (verbatim): Reports direct free-text generation collapses on multi-step numeric proofs — token accuracy 0.9637 with 0/218 certified — while the compiler architecture certifies 191/218 (87.6%) with a 135M backbone and 6.12 decision actions per problem; the state-shift factorial moves 117/218 to 191/218 (+74 problems) and up-weighting the chain-end loss lowers it (117 to 110). On Lean-Workbook 2,132 of 3,536 gradeable admissible problems certify (60.29%), and 7B DeepSeek-Prover-V1.5-RL certifies 18/218 (V2-7B: zero on 0/218 and 0/500). ([full text](https://arxiv.org/pdf/2610.08319v1))
- `Digest: October 7` relevance and boundary cell (verbatim): Direct comparator for the formal-reasoning program, with a copyable audit protocol (frozen review, rechecks, reverse verification) and the lesson that token accuracy is not a performance measure when validity is conjunctive. Numbers are confined to generated discrete-math families and a frozen Lean setup; the external comparison is unmatched on tools and interface. ([full text](https://arxiv.org/pdf/2610.08319v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Law 1 (direct generation): token accuracy 0.9637 on held-out training-distribution data coexists with 0/218 certified passes on the deep-chain suite. — 0.9637 vs 0/218 (p. 10): "the model’s token accuracy on a
held-out set from the training distribution is 0.9637, in sharp
contrast to the zero pass rate."
- Power law: with per-integer accuracy 0.7919 and about 14.9 content integers per proof the predicted control-set pass rate is about 0.031; the measured one pass in 20 matches the prediction. — 0.031 (p. 11): "Substituting
p = 0.7919 and k = 14.9 gives a pass rate of about 0.031,
i.e., less than one expected pass in 20 problems; the measured
one pass matches the prediction"
- Controlled corruption over 2,617 reference proofs: measured pass rate 0.558 vs theory 0.530 (about 5% relative excess); only sum-of-squares multiplier/constant positions show tolerance (25/25 single-slot corruptions survive there). — 0.558 vs 0.530 (p. 11): "The measured pass rate over the full pool is 0.558, slightly
above the theoretical value of 0.530, a relative excess of
about 5%"
- Switching proof text to the compiler raises certified passes from 1/218 to 117/218; compilation is byte-identical on all 2,399 corpus rows and certifies 218/218 given reference chains. — 1/218 → 117/218 (p. 11): "On
the same suite, the certified pass rate rises from 1/218 to
117/218 (53.7%)."
- Factorial: shifting the decision-frame state lifts the pass rate from 117/218 to 191/218; up-weighting the chain-end loss lowers it (117 to 110; 191 to 172). — +74 problems (p. 2): "shifting the state raises the pass rate from 117/218 to 191/218;
up-weighting the loss lowers it (117 to 110; with the state
shifted, 191 to 172)."
- External comparison: DeepSeek-Prover-V1.5-RL certifies 18/218; the cross-generation recheck (V2-7B) certifies zero on both the main suite and a 500-row stratified Lean-Workbook suite. — 18/218; 0/218 and 0/500 (p. 13): "Both suites yield zero certified passes (0/218 and 0/500;
Wilson 95% upper bounds 0.017 and 0.008)"

- Boundary (search pipeline): The certified numbers are bound to a constructively generated domain, a fixed template compiler, and a frozen Lean/review setup; they do not establish open-domain proving ability. The external 7B comparison is unmatched on interface, tools, and compute, so it does not show the architecture wins as a model capability — only that this output channel certifies more proofs at lower cost in these experiments. The +74-problem state-shift effect and the 87.6% headline come from single-seed 135M runs; larger-scale and multi-seed validation remain open (author-stated for scale).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.08319v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.08319
- Versioned PDF: https://arxiv.org/pdf/2610.08319v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-07.xml` (SHA-256 `ee594e12483822fb31ead0f2a78bb9848cd39069e346688d91a8c94c8f15912b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.08319 (captured bytes SHA-256 `14fe426dd7871546d8730d2ecafe4e04e7da009fa362da657ecaab6720a6465a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 494

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

