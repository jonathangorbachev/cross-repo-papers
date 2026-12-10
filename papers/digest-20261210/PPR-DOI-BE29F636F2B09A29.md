---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BE29F636F2B09A29
title: "GAIT: Verifying AI Agents' Conduct Against Their Declared Intent with Goal-Conditioned World Models and Anytime-Valid Tests"
authors: ["Daniele Comi"]
year: 2026
doi: "10.48550/arxiv.2612.14080"
doi_type: arxiv-repository-doi
arxiv: "2612.14080v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14080"
latest_url: "https://arxiv.org/abs/2612.14080"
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
categories: ["cs.CR", "cs.AI", "cs.LG", "cs.MA"]
primary_category: "cs.CR"
digest_date: 2026-12-10
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689"
datacite_json_sha256: "3c8b4bbd51af8be8a5336215b0bac41e6e71c52618b85d2e3fcb8506a717e947"
arxiv_abs_html_sha256: "5576e665ca71ff43134916f3ae1150b6953ff4806e4a24d885c8316b9d4e50bf"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# GAIT: Verifying AI Agents' Conduct Against Their Declared Intent with Goal-Conditioned World Models and Anytime-Valid Tests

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

- `Digest: December 10`; ledger line 188; section: AI safety and alignment; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **GAIT: Verifying AI Agents' Conduct Against Their Declared Intent with Goal-Conditioned World Models and Anytime-Valid Tests** · P2
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): On simulated tool-using agents (25 calls/session, 300 sessions/class, 1% budget), Comi reports GAIT's guaranteed threshold keeps false alarms at 0.3% while catching 71% of misuse via permitted calls, 100% of unrequested changes, 43% of mid-session hijacks, and 94% on unseen task types (at 0.0% false alarms), whereas per-task frequency profiles win in-distribution (100% vs. 71%) but flag 99% of honest agents on new task types. In simulated 20-turn procurement negotiations (1,000 sessions/class), matched-threshold GAIT catches 88.3% of lies (within 1.4 points of a supervised classifier trained on 3,000 labelled lies at 89.7%) and 88.5% on unseen lie types where the classifier drops to 68.5%, while scaling to 150,000 sessions yields 91.0% in-distribution and 91.6% unseen detection. ([full text](https://arxiv.org/pdf/2612.14080v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Provides a black-box, model-agnostic runtime verification layer for tool-using and multi-agent safety that bounds session-wide false alarms via anytime-valid e-processes while profiling private nuisance preferences so concealment is not flagged as deception. Sharp boundary: evaluations rely on simulated agents (plus one scripted LangChain loop and NegMAS ANAC benchmarks), calibrated rather than exact bounds requiring recalibration under shift, operator-supplied tool metadata, and short-horizon limits where mid-session hijacks fall to 43% and CaSiNo human negotiations (1,030 dialogues) reduce GAIT at a matched 5% budget to parity with simple offer rules on gross lies (32.7% vs. 30.4-32.7%, while the guaranteed threshold rarely fires). ([full text](https://arxiv.org/pdf/2612.14080v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Tool-agent detection across permitted-call misuse, unrequested workspace changes, and unseen task types at 0.3% false alarms under GAIT's guaranteed threshold — 0.3% false alarms; 71%, 100%, 94% detection (p. 1): "On simulated tool-using agents, GAIT keeps false alarms at 0.3% while catching 71% of misuse carried out entirely through permitted calls, 100% of unrequested workspace changes and 94% of misuse on task types absent from all calibration data"
- Matched-threshold GAIT matches a supervised classifier within 1.4 points without training on lies and remains stable on unseen lie types where the classifier degrades — within 1.4 points; classifier 91.9% -> 68.5% (p. 8): "GAIT at a matched threshold is within 1.4 points of it without seeing a lie; on a lie type the classifier was not trained on, the classifier drops from 91.9% to 68.5% while GAIT is unchanged."
- Scaling the negotiation world model to width 512 on 150,000 sessions surpasses the supervised classifier on both in-distribution and unseen lie types — 91.0% vs. 87.9% in-dist; 91.6% vs. 67.7% unseen (p. 8): "Scaled to a width-512 model trained on 150,000 sessions (one A100), GAIT at a matched threshold catches 91.0% of in-distribution lies against the classifier’s 87.9%, and 91.6% of an unseen lie type against 67.7%."
- On four ANAC negotiation scenarios, GAIT outperforms classic frequency and concession-rule opponent baselines on seen and unseen NegMAS strategies at strict false-alarm budgets — 29.6% (31.2% unseen) at 1.6% false alarms (p. 10): "GAIT catches 29.6% of false declarations at 1.6% false alarms, and 31.2% on four strategies never seen in training. The classic frequency opponent model [2] catches 6.5% (3.2% unseen) and a concession rule 14.8% (14.4%)."

- Boundary (search pipeline): No live unscripted LLM agent evaluations under adaptive prompt-injection attacks are conducted (only one scripted LangChain example and offline CaSiNo human dialogues where the guaranteed threshold rarely fires); multi-seed variance is unreported across main tables; on ANAC scenarios GAIT slightly exceeds its 1% budget (1.6% false alarms) and trails the concession rule in overall AUROC (0.81-0.82 vs. 0.87-0.90).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.14080v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.14080
- Versioned PDF: https://arxiv.org/pdf/2612.14080v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-02.xml` (SHA-256 `ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14080 (captured bytes SHA-256 `3c8b4bbd51af8be8a5336215b0bac41e6e71c52618b85d2e3fcb8506a717e947`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14080.html` (SHA-256 `5576e665ca71ff43134916f3ae1150b6953ff4806e4a24d885c8316b9d4e50bf`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 188

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
