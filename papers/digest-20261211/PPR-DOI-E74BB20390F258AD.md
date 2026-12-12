---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E74BB20390F258AD
title: "Teach One Model, Read It in Another: Moving Fine-Tuned Facts Between LLMs Without Training"
authors: ["Benjamín Schindler"]
year: 2026
doi: "10.48550/arxiv.2612.15723"
doi_type: arxiv-repository-doi
arxiv: "2612.15723v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.15723"
latest_url: "https://arxiv.org/abs/2612.15723"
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
digest_date: 2026-12-11
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2"
datacite_json_sha256: "6ebd72c78fd7d1f44cb38f3d408b61a464f93872c455890f5473671a6ebea590"
arxiv_abs_html_sha256: "9b9c3de21431a9e96f0fdf8dc34ceafad7f7b739e08a7d466c8d3ed8c589a860"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Teach One Model, Read It in Another: Moving Fine-Tuned Facts Between LLMs Without Training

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

- `Digest: December 11`; ledger line 156; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Teach One Model, Read It in Another: Moving Fine-Tuned Facts Between LLMs Without Training** · P1
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): Across seven open models from five developers (30 rank-64 LoRA fits trained solely on single-token True/False verdict loss for 192 synthetic facts mixed with PopQA statements), switching the adapter on only at the person's name causes the frozen base model to rank the value labelled True first of 32 for 15–37% of facts versus 3–9% for scrambled-label fits (1.0–3.6% bare; 28 of 30 fits clear the pre-registered 10 pp threshold). In Qwen3.5-4B this write is an early-layer vector at the name—neither necessary (late-confined layers 10–31 reach 99.0, 98.3% accuracy in 1,632 steps with −1.0, 1.6 pp name gain) nor a lookup table (key deletion drops the judge's true-value choice among 32 from 65–79% to 4–8%, yet 20 steps on one fact restore the other two from 6.2% to 52.3%)—and a linear ridge map trained on about 3,000 unrelated bare names moves Qwen3.5 verdict and value-loss vectors across Qwen3.5 sizes (16–25%) and Qwen3.5-2B vectors into Olmo-3-7B-Instruct and granite-4.1-3b (16–23%) versus controls of at most 10%. ([full text](https://arxiv.org/pdf/2612.15723v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Shows for post-training, verifier/reward-model privacy, and mechanistic interpretability that single-token judgment training can leave readable, linearly transferable entity-value writes in early residual states even though deployed Qwen3.5-4B judges emit the true value on 0.0% of plain-question replies. Narrowly bounded: the store tracks labels rather than truth and favors values the base model already knows, transfer passes pre-registered criteria only pooled or narrowly (positive control fails on gemma-4-E2B-it), relation binding fails on two-city tests (work city 15.6%), and training requires known-fact or auxiliary batch mixing within 816 steps. ([full text](https://arxiv.org/pdf/2612.15723v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Grafting verdict adapters only at the person's name recovers the True-labelled value first of 32 across seven models from five developers. — 15-37% vs. 3-9% scrambled (28/30 fits >= 10 pp gain) (p. 3): "With the verdict fit switched on only at the person’s name, the frozen base model ranks the true value first of 32 for 15–37% of facts, against 3–9% for scrambled fits. Every one of the 30 fits shows a gain whose confidence interval lies above zero"
- Closed-form key deletion silences targeted people, yet 20 training steps on one fact restore their other two facts. — 6.2% -> 52.3% (+46.1 pp vs. +15.9 pp after gradient ascent) (p. 6): "After the deletion, we trained for 20 steps on one fact per targeted person and tested the person’s other two facts. Those rose from 6% to 52%, nearly three times the recovery seen after unlearning by gradient ascent."
- Linear ridge maps transfer Qwen3.5-2B per-person vectors to untrained Qwen3.5-4B without training. — 17.6% / 19.7% vs. <= 6.8% controls (transfer ratio 0.565) (p. 7): "Moved from the 2B into the untrained 4B, the verdict fit’s vectors make the 4B rank the taught value first for 18–20% of facts (Table 3, Figure 5a). No control exceeds 7%: not the bare model, a random vector, the scrambled fit’s vector or another person’s vector."
- Cross-developer vector transfer from Qwen3.5-2B into untrained Olmo-3-7B-Instruct and granite-4.1-3b recovers 16-23% of facts. — 15.6-23.4% vs. <= 9.9% controls (p. 8): "In Olmo-3-7B-Instruct and granite-4.1-3b the taught value comes first for 16–23% of facts, against controls of at most 10%. The verdict transfer into granite meets its criterion; the other three transfers meet it in part."

- Boundary (search pipeline): Effect depends on a forced-start 32-candidate logit readout (free-reply gains are 0.0-8.3 pp on five of seven models and 0.0% in deployed Qwen3.5-4B plain questioning), fails on made-up values and fails to bind relations when two cities exist per person (15.6% for work city), and training without known-fact or auxiliary batch rows fails to learn within 816 steps, leaving open whether this write arises under general verdict training recipes.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.15723v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.15723
- Versioned PDF: https://arxiv.org/pdf/2612.15723v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-01.xml` (SHA-256 `e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.15723 (captured bytes SHA-256 `6ebd72c78fd7d1f44cb38f3d408b61a464f93872c455890f5473671a6ebea590`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.15723.html` (SHA-256 `9b9c3de21431a9e96f0fdf8dc34ceafad7f7b739e08a7d466c8d3ed8c589a860`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 156

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
