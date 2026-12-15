---
type: paper
provenance: external-literature
paper_id: PPR-DOI-286319DF6B5BFF25
title: "ReCoIL: Recognition-Control Inertia in Looped Language Models"
authors: ["Wang Rui"]
year: 2026
doi: "10.48550/arxiv.2612.20316"
doi_type: arxiv-repository-doi
arxiv: "2612.20316v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20316"
latest_url: "https://arxiv.org/abs/2612.20316"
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
categories: ["cs.CL", "cs.AI", "cs.LO"]
primary_category: "cs.CL"
digest_date: 2026-12-15
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "d33af794c880bc3b97dea630b992e3138af4cb35a952f677cbc5061c621b4292"
datacite_json_sha256: "67ee2fcde10af5bc20c0063e2e60aa5999b84634f2b7148d7a2208ecc13ba0cc"
arxiv_abs_html_sha256: "2e88c11c6ba145d7b198a44dcd201529e989a9436bf7a81903c2e4828db38f2b"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# ReCoIL: Recognition-Control Inertia in Looped Language Models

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

- `Digest: December 15`; ledger line 205; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **ReCoIL: Recognition-Control Inertia in Looped Language Models** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Probing Ouro-2.6B-Thinking (D = 4 loops) on Payphone-Unans, the author reports that at the commitment point the few-shot teacher itself continues the answer at probability 0.775 while refusal tokens stay below 10−5; five on-policy distillation configurations yield zero clean abstentions and three structural probes (commit-token truncation, opening-token gate mass, and per-loop logit re-weighting) fail to recover an abstention signal above the base rate. Pre-Commitment Distillation—cutting student rollouts at the first repeated 8-gram (200–317 tokens across 12 rollouts), splicing a teacher refusal tail, and weighting EOS by λeos = 5—yields 16/16 clean abstentions on Payphone (versus 0/16 for OPSD and 0/16 with 15/16 hit-cap loops without EOS weighting), raises clean abstention 40× on 50 MiP insufficient variants, cuts the 768-token hit-cap rate on 133 MMLU Math insufficient items from 96% to 10%, and keeps false abstention at 2.4% on held-out AbstentionBench answerable items. ([full text](https://arxiv.org/pdf/2612.20316v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Matters to post-training, epistemic safety, and reasoning-trace control by showing how low-KL teacher agreement traps on committed prefixes defeat on-policy distillation on long traces and how pre-commitment slicing with EOS weighting restores calibrated abstention. Main quantitative claims rest on a LoRA adapter trained on 12 rollouts of a single Payphone-Unans item in Ouro-2.6B-Thinking (pages 12–32 with full tables are omitted, plus a 1.4B scale check in Appendix D), and the author notes that ARLoop-1.2B lacks extended reasoning so the 8-gram trigger cannot be tested on it rather than failing. ([full text](https://arxiv.org/pdf/2612.20316v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- At the commitment point on a student prefix, the few-shot teacher itself continues the answer rather than abstaining — teacher top-1 continuation p = 0.775 (abstention < 10−5) (p. 4): "At the commitment point the teacher does not merely fail to prefer abstention; it continues the answer with probability 0.775."
- PCD achieves clean abstention on the training item where five on-policy baselines produce zero abstentions — 16/16 clean abstentions vs 0 across five on-policy baselines (p. 2): "On the training item it achieves clean abstention with zero infinite loops, against zero abstentions across five on-policy baselines."
- Training on a single item transfers to held-out MiP minimal pairs and MMLU Math insufficient items — 40× MiP clean abstention rise; MMLU Math hit-cap 96% -> 10% (p. 2): "on 50 MiP paired items [12] clean abstention on insufficient variants rises 40×, and on the MMLU maths insufficient subset [13] the hit-cap rate falls from 96% to 10% at the 768-token cap used throughout."
- Both pre-commitment cutting and EOS weighting are required for clean abstention without looping — OPSD 0/16, no-EOS splice 0/16 (15/16 loop), full PCD 16/16 clean abstention (p. 11): "Post-commitment supervision (OPSD) never abstains; adding the refusal tail without EOS weighting produces refusal direction but every trace loops to the cap; only the pre-commitment cut with EOS weighting yields clean abstention."

- Boundary (search pipeline): The visible excerpt omits pages 12–32 containing the detailed benchmark tables (including GPQA insufficient items, depth-modulation curve, cut-position ablation numbers, and the 1.4B scale check), and all main results derive from a single LoRA adapter trained on 12 rollouts of one math word problem (Payphone-Unans) in one model family (Ouro-2.6B-Thinking), with 15 failure cases remaining on the 50 MiP pairs.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.20316v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.20316
- Versioned PDF: https://arxiv.org/pdf/2612.20316v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-04.xml` (SHA-256 `d33af794c880bc3b97dea630b992e3138af4cb35a952f677cbc5061c621b4292`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.20316 (captured bytes SHA-256 `67ee2fcde10af5bc20c0063e2e60aa5999b84634f2b7148d7a2208ecc13ba0cc`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.20316.html` (SHA-256 `2e88c11c6ba145d7b198a44dcd201529e989a9436bf7a81903c2e4828db38f2b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 205

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
