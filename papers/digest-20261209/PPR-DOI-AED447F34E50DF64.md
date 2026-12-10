---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AED447F34E50DF64
title: "LLM Evaluation Discrepancies and How to Prevent Them"
authors: ["Stylianos Psychias", "Hanna Hubarava", "Juri Opitz", "Pius von Däniken", "Andrianos Michail"]
year: 2026
doi: "10.48550/arxiv.2612.11906"
doi_type: arxiv-repository-doi
arxiv: "2612.11906v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11906"
latest_url: "https://arxiv.org/abs/2612.11906"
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
categories: ["cs.SE", "cs.AI"]
primary_category: "cs.SE"
digest_date: 2026-12-09
digest_section: "Broader very interesting machine learning"
digest_listing_type: Cross-list
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a"
datacite_json_sha256: "c688de676dce4d67f57c317ee2a29f0e08945b95977f412e77918a2c2edb6ab1"
arxiv_abs_html_sha256: "67001b193226cf2d56b7ff478adc8a7c5bd7e39c93aea1db73d83d6bd1479e37"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# LLM Evaluation Discrepancies and How to Prevent Them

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

- `Digest: December 9`; ledger line 247; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **LLM Evaluation Discrepancies and How to Prevent Them** · P1
- `Digest: December 9` status/evidence cell (verbatim): Cross-list; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Harmonizing 46,559 evaluation records from 12 public sources (7,398 models, 1,954 benchmarks), the authors report that no source records scoring_mode and none of the 10 leaderboard APIs expose the evaluation harness, leaving the harness unknown for 98% of the 214 cross-source collisions (out of 291 total, 0.69% of pairs) differing by more than 1 pp while 58% of all collisions differ by more than 5 pp (including a 34.1 pp Gemma-2-9B BBH gap and a 46.6 pp Belebele gap). In 200-item factorial runs across four instruction-tuned models, prompt format explains 27% of 5-shot GSM8K score variance (temperature less than 1%, dropping Qwen2.5-14B-Instruct at temperature 0.0 from 58.5% plain to 2.5% CoT via #### parser misses) and 15.6% on 3-shot BBH (temperature 2.7%), while eight judges on 275 fixed MT-Bench responses yield a mean per-contestant spread of 1.66 points (max 1.80) on a 10-point scale. ([full text](https://arxiv.org/pdf/2612.11906v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Critical evaluation-methodology evidence showing that cross-source score discrepancies and apparent agreements frequently stem from unrecorded parsers, scoring modes, judge models, or copied scores, motivating the 13-field EvalSpec-R standard. Bounded by non-exhaustive manual selection of 100 prominent arXiv papers with audited extraction recall of 81.4% for scores and 71.5% for attributable harnesses (and 42.3% of audited metadata values unstated in a 6-paper check), plus main factorial runs limited to four 7B–14B instruction-tuned models on 200-item subsets. ([full text](https://arxiv.org/pdf/2612.11906v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Only 0.69% of model-benchmark pairs appear in multiple sources, most disagree by >5 pp, and 98% of disagreements >1 pp lack a recorded harness. — 0.69% overlap; 58% >5 pp gap; 98% missing harness (>1 pp) (p. 1): "Only 0.69% of model–benchmark pairs appear in more than one source, and 58% of those differ by more than 5 pp. For 98% of the disagreements above 1 pp, the harness is unknown, so their cause cannot be traced from the records (§3.3)."
- Prompt format accounts for 27% of score variance on 5-shot GSM8K in the controlled factorial grid. — 27% variance explained (95% CI [14.4%, 44.9%]) (p. 9): "On five-shot GSM8K, prompt format explained approximately 27% of score variance (F = 13.0, p < 0.001; bootstrap 95% CI [14.4%, 44.9%])."
- Qwen2.5-14B drops from 58.5% (plain) to 2.5% (CoT) on 5-shot GSM8K solely due to missing the answer parser delimiter. — 58.5% (plain) vs. 57.0% (instruct) vs. 2.5% (CoT) (p. 9): "For Qwen2.5-14B at temperature 0, accuracy was 58.5% with the plain prompt and 57.0% with the instruction prompt, but 2.5% with the CoT prompt: the responses often contained correct solutions but omitted the delimiter that the answer parser expects"
- Expanding the MT-Bench judge panel to eight models yields a mean per-contestant spread of 1.66 and maximum of 1.80 on a 10-point scale. — mean 1.66, max 1.80 (8 judges) vs. 1.08/1.35 (4 judges) (p. 33): "The judge-induced spread increases with the wider panel (mean 1.66, max 1.80 on the ten-point scale, vs. 1.08/1.35 for four judges), because the added families rate systematically more generously than Claude-Haiku and Gemini."

- Boundary (search pipeline): Full middle appendix sections (pages 12–30) were omitted in the prompt text, though main-text and visible appendix controls are complete. In the main factorial grid, MMLU used only one seed and one temperature (24 runs) and GSM8K/BBH used 200-item subsets; moreover, 42.3% (2,577/6,093) of audited paper-extracted metadata fields were unstated and filled by pipeline defaults or guesses, and the Gemini 3.5 Flash metadata audit measures inter-model agreement rather than human ground truth.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11906v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11906
- Versioned PDF: https://arxiv.org/pdf/2612.11906v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-01.xml` (SHA-256 `58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11906 (captured bytes SHA-256 `c688de676dce4d67f57c317ee2a29f0e08945b95977f412e77918a2c2edb6ab1`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.11906.html` (SHA-256 `67001b193226cf2d56b7ff478adc8a7c5bd7e39c93aea1db73d83d6bd1479e37`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 247

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
