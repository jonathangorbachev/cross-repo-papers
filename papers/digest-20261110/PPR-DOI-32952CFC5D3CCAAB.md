---
type: paper
provenance: external-literature
paper_id: PPR-DOI-32952CFC5D3CCAAB
title: "DISCOVER: Online Variance-Guided Data Discovery for Budgeted Multimodal GRPO"
authors: ["Peyman Gholami", "Shivam Chandhok", "Saber Malekmohammadi", "Shayan Shams", "Robert Xiao", "Leonid Sigal"]
year: 2026
doi: "10.48550/arxiv.2611.11145"
doi_type: arxiv-repository-doi
arxiv: "2611.11145v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11145"
latest_url: "https://arxiv.org/abs/2611.11145"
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
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e"
datacite_json_sha256: "2f2bd53246cc10f18af6201a691f2613aa1390486c5377e23a76268acdd0e2f0"
arxiv_abs_html_sha256: "916c06141dc20e5e8616bbe8e6409c43a801778e1187f74d88c4d7b90e094d34"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# DISCOVER: Online Variance-Guided Data Discovery for Budgeted Multimodal GRPO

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

- `Digest: November 10`; ledger line 290; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **DISCOVER: Online Variance-Guided Data Discovery for Budgeted Multimodal GRPO** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): DISCOVER-10% averaged 13.25 across the four benchmarks over three seeds on ViRL39K, 32.4% above Random-10% (10.01), while verifying 10.00% of the pool as unique prompts (1.16% selector-first) and generating only 0.09xN selector rollouts. Its ablations put the gain on online KNN transfer and refresh: one-shot KNN 10.03, coverage only 8.23 and random scoring 10.02 against 13.12 for the full method in the single seed-I run. ([full text](https://arxiv.org/pdf/2611.11145v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This is a direct comparator for prospective data selection with a real budget: the utility is defined for the current policy, refreshed as the policy moves, and every selection cost is counted against a unique-prompt budget. Its evidence is one 2B model, one run per ablation, and three seeds at the 10% and 5% budgets on ViRL39K, so the selector ranking is not established for other model families or tasks. ([full text](https://arxiv.org/pdf/2611.11145v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- DISCOVER-10% beat budget-matched random selection on ViRL39K, averaged over three training seeds. — 13.25 four-benchmark average, +32.4% relative over Random-10% (10.01) and +68.6% over the Qwen3-VL-2B base (7.86). (p. 7): "D ISCOVER reaches a 13.25 four-benchmark average, a +32.4% relative
improvement over Random-10% (10.01) and a +68.6% improvement over the Qwen3-VL-2B base
model (7.86)."
- The same method also led on VLAA-Thinking against the corresponding random baseline and all other baselines. — 13.19 on VLAA-Thinking, +16.5% above Random-10% (11.32). (p. 7): "On VLAA-Thinking, D ISCOVER reaches 13.19, +16.5% above the corresponding
Random-10% (11.32) and all other baselines."
- The gain came at a strict unique-prompt verification budget, with only a small selector-first share. — 1.16% Selector-first (450 REPR prompts) and 8.84% Training-first, exactly 10.00% total verified exposure on ViRL39K. (p. 21): "For D ISCOVER-10% on
ViRL39K, the acquisition split is 1.16% Selector-first (450 REPR prompts; K=150, R=3) and 8.84%
Training-first, for exactly 10.00% total verified exposure."
- On a held-out ViRL39K audit fold the trained policy improved both overall accuracy and accuracy on image-dependent prompts. — 41.4% to 58.3% on all audited prompts (+16.9 pp, 95% CI [13.8, 19.9]) and 63.0% to 79.5% on image-dependent prompts (+16.6 pp, [11.4, 21.7]). (p. 9): "Accuracy rises
from 41.4% to 58.3% on all audited prompts (+16.9 pp, 95% paired-bootstrap CI [13.8, 19.9]) and
from 63.0% to 79.5% on image-dependent prompts (+16.6 pp, [11.4, 21.7])."
- On a held-out prompt set excluded from training and from the selector's observations, the neighbor-predicted utility ranked realized utility, and the highest-ranked decile realized more. — Highest-ranked 10% have 48% higher realized utility than the held-out-set average, 95% bootstrap interval [17%, 80%]. (p. 10): "D ISCOVER’s highest-ranked 10% have 48% higher realized utility than the held-out-set average (95%
bootstrap interval [17%, 80%])."

- Boundary (search pipeline): It does not establish that reward variance is the right utility - the text-only audit found 24.2% of prompts solvable without the image and no monotonic relation between text-only reward and with-image variance - nor that the gains extend beyond the four multimodal math benchmarks. The ablation and VLAA-Thinking results are single runs, and the 5% budget was noisier and not reliably better than 10%.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.11145v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.11145
- Versioned PDF: https://arxiv.org/pdf/2611.11145v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-22.xml` (SHA-256 `4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11145 (captured bytes SHA-256 `2f2bd53246cc10f18af6201a691f2613aa1390486c5377e23a76268acdd0e2f0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 290

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

