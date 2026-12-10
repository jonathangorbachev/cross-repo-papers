---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C027EE9E4C5A237B
title: "How Does Reinforcement Learning Select for Model Cognition? A Case Study of Verbalised Evaluation Awareness in Olmo 3"
authors: ["Edward James Young", "Cam Tice", "Nathalie Kirch", "Kyle O'Brien", "David Demitri Africa", "Puria Radmard"]
year: 2026
doi: "10.48550/arxiv.2612.02221"
doi_type: arxiv-repository-doi
arxiv: "2612.02221v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.02221"
latest_url: "https://arxiv.org/abs/2612.02221"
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
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335"
datacite_json_sha256: "2611d7809bf9eb897d2ed2f241ba3a4f26c413ad6efd134ab584c3fd5e14e51c"
arxiv_abs_html_sha256: "3371cf41f03f7feaaffeb7fc4f64bc0a79a99062bbf524b3418fb923a4b8a597"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# How Does Reinforcement Learning Select for Model Cognition? A Case Study of Verbalised Evaluation Awareness in Olmo 3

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

- `Digest: November 30–December 3`; ledger line 443; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **How Does Reinforcement Learning Select for Model Cognition? A Case Study of Verbalised Evaluation Awareness in Olmo 3** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Across released Olmo-3-32B-Think-DPO (pre-RL) and Olmo-3.1-32B-Think (post-RL) checkpoints, Nemotron 3 Super 120B-judged verbalised evaluation awareness (VEA) increases across every tested split (reaching 76% on precise-IF), and Post-Training Diffing with 0%, 50%, and 100% precise-IF mixes (1,800, 1,800, and 900 steps at an 8k budget) shows VEA density rising steadily across all three suites only under 100% precise-IF (and on safety under 50%). On 33,280 rollouts per checkpoint (260 precise-IF prompts × 128 rollouts) from the 100% precise-IF run, precise-IF VEA is the only subtype whose density increases meaningfully (with its share rising from 71% at step 0 to 78% at step 900) and that consistently covaries positively with within-prompt reward, while unfinished CoTs hitting the 8,192-token budget verbalise less per token than finished CoTs and >=7,168-token near-budget controls (and show lower precise-IF VEA counts in 4,096-token prefixes than finished CoTs). ([full text](https://arxiv.org/pdf/2612.02221v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Demonstrates for RL post-training and AI safety that undesired CoT cognition such as evaluation awareness can be selected indirectly via within-prompt reward covariance—including an associative link between early verbalisation and avoiding CoT truncation—and that Post-Training Diffing can isolate the training environment driving OOD VEA increases. Sharp boundaries: experiments use LoRA, reduced batch sizes, single runs, and an 8k (vs. Olmo's 32k) budget; the covariance decomposition is associative rather than causal; and the causal-intervention and budget-sweep prose sections are truncated from the visible excerpt. ([full text](https://arxiv.org/pdf/2612.02221v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- VEA density increases steadily on ID precise-IF and OOD safety and alignment suites under 100% precise-IF, increases on safety under 50% precise-IF, and stays roughly flat under 0% precise-IF. — Steady increase across all 3 suites for 100% precise-IF vs. flat for 0% precise-IF (p. 5): "We see in Fig. 4 that the density of VEA increases steadily on all three suites for 100% precise-IF across the run, and increases for 50% precise-IF on the safety suite, but remains roughly the same for the 0% precise-IF run."
- Precise-IF VEA is the only subtype whose density increases meaningfully over the 100% precise-IF run, and its share of all VEA instances rises from step 0 to step 900. — 71% to 78% of VEA instances (p. 6): "The only VEA subtype whose density increases meaningfully over the run is precise-IF VEA (Fig. 5A). Similarly, precise-IF’s total share of instances increases over the run (from 71% at step 0 to 78% at step 900)."
- Precise-IF VEA is the only VEA subtype showing consistent positive within-prompt covariance with reward across the 100% precise-IF training run. — Positive covariance across steps 0–900 (precise-IF only) (p. 9): "We see that precise-IF is the only VEA subtype which covaries positively with reward consistently across the run."
- CoTs that contain precise-IF VEA within their initial prefix have a lower share of unfinished rollouts hitting the 8,192-token generation budget than non-verbalising prefixes. — Unfinished share ratio < 1.0 across checkpoints at 4,096-token prefix (p. 36): "CoTs which verbalise early are more likely to finish within the generation budget."

- Boundary (search pipeline): Pages 10–34 and the top of page 35—containing the numerical Finishing vs. Quality vs. Task-abandonment decomposition curves, causal resampling Sec. 3.4 prose, and held-out budget-sweep prose—are omitted in the provided excerpt; additionally, RL runs are single-seed, VEA labels come from one automated LLM judge (Nemotron 3 Super 120B), and the 0%/50% (1,800 steps) vs. 100% precise-IF (900 steps) runs differ in total RL steps.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.02221v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.02221
- Versioned PDF: https://arxiv.org/pdf/2612.02221v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-19.xml` (SHA-256 `d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.02221 (captured bytes SHA-256 `2611d7809bf9eb897d2ed2f241ba3a4f26c413ad6efd134ab584c3fd5e14e51c`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.02221.html` (SHA-256 `3371cf41f03f7feaaffeb7fc4f64bc0a79a99062bbf524b3418fb923a4b8a597`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 443

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
