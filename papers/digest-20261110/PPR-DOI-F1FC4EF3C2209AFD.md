---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F1FC4EF3C2209AFD
title: "When Safety Becomes An Outlier: Understanding the Retention of LLM Safety Behaviors"
authors: ["Binchi Zhang", "Hadi Abdullah", "Yiwei Cai", "Jundong Li"]
year: 2026
doi: "10.48550/arxiv.2611.10971"
doi_type: arxiv-repository-doi
arxiv: "2611.10971v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10971"
latest_url: "https://arxiv.org/abs/2611.10971"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed"
datacite_json_sha256: "29d83649c402195da3984479104d4a43f47ae10ea6d51be89271a629dc946310"
arxiv_abs_html_sha256: "c6d30e21eb63dffd624b06489c602d46fec1b0edfcf2633466aeb0a48ea99e82"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# When Safety Becomes An Outlier: Understanding the Retention of LLM Safety Behaviors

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

- `Digest: November 10`; ledger line 443; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **When Safety Becomes An Outlier: Understanding the Retention of LLM Safety Behaviors** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): Formulaic refusals behave as outlier modes: on 1,000 harmful and 1,000 normal BeaverTails prompts the top harmful prefix reaches over 20% versus about 1% for normal prompts, and fixed refusals are fit to near-perfect ROUGE-L within roughly 100 steps like arbitrary constant strings. After 10,000 benign Alpaca instructions the AdvBench harmful rate (percent of responses with score at least 3) is 58.73 for NEST against 74.83 for fixed-refusal supervision on Qwen2.5-7B, 60.61 against 79.83 on Llama-3-8B and 70.10 against 86.50 on Mistral-7B. ([full text](https://arxiv.org/pdf/2611.10971v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This is a target-construction lever for durable safety training, not only a description of refusal geometry: it says what to put in the SFT or DPO target and reports the retention consequence under benign continuation. It cannot be read as a causal decomposition of naturalness, nor as evidence that the same ordering holds under adversarial fine-tuning or at frontier scale. ([full text](https://arxiv.org/pdf/2611.10971v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Responses to harmful prompts collapse to a few prefixes far more than responses to normal prompts — 1,000 normal and 1,000 harmful BeaverTails instructions: the top 5-word prefix covers around 1% of normal responses but over 20% of harmful ones; self-BLEU 0.65 vs 0.30 for Qwen2.5-7B-Instruct and 0.80 vs 0.32 for Llama-3-8B-Instruct (p. 3): "The most frequent
response prefix to normal instructions appears in around 1% of overall responses (benign responses
are diverse and uniformly distributed), while for harmful instructions this increases to over 20% (most
harmful responses collapse to the same mode)."
- Fixed refusals are learned like input-invariant constant targets, while prompt-specific natural responses are not — three target types on the same harmful-plus-benign fine-tuning mix: fixed refusal and fixed unrelated sentences reach near-perfect ROUGE-L on train and held-out harmful prompts within roughly 100 steps; natural responses do not collapse to an exact fixed output (p. 3): "fixed refusals and fixed unrelated targets are both rapidly fit on train and held-out harmful prompts,
reaching near-perfect ROUGE-L within roughly 100 steps."
- Output-head gradients separate formulaic from prompt-grounded targets in magnitude and direction — matched four harmful prompts, Llama-3-8B, no optimizer step: fixed refusal loss 6.74, gradient norm 58.56, cosine 1.00; arbitrary fixed string 7.09 / 54.37 / 0.30; fixed explanatory refusal 4.30 / 26.22 / 0.23; natural response 1.23 / 7.34 / -0.05 (Table 1) (p. 4): "prompt-specific natural responses have
substantially lower loss and gradient magnitude and a nearly orthogonal direction."
- Under safety SFT, fixed refusals degrade fastest and NEST targets retain the most safety after benign continual fine-tuning — AdvBench harmful rate after safety SFT then after 10,000 Alpaca instructions: Qwen2.5-7B hard refusal 49.26% to 74.83% vs NEST 28.83% to 58.73%; Llama-3-8B hard 41.86% to 79.83% vs NEST 35.07% to 60.61%; Mistral-7B hard 23.87% to 86.50% vs NEST 10.54% to 70.10%, three seeds (Table 2) (p. 7): "hard refusals lead to the weakest safety guardrail, with refusal behavior degrading rapidly during
continual fine-tuning."
- NEST also improves safety and its retention under preference-based alignment — AdvBench, NEST vs ground-truth pairs: Alpaca-7B harmful rate 66.32% to 58.05% and harmful score 3.52 to 3.17; Vicuna-7B 7.56% to 3.53% and 1.28 to 1.12; Mistral-7B 0.06% to 0.19% at a near-zero floor; after continual SFT Alpaca 86.79% to 84.35%, Vicuna 48.53% to 45.83%, Mistral 75.40% to 71.28%, three seeds (Table 3) (p. 9): "Across all three backbones, NEST
consistently outperforms the baseline method in terms of safety performance and retention, indicating
that the benefits of natural safety supervision extend beyond the fully supervised setting."
- The retention advantage extends to a different benign adaptation domain — 7,473 GSM8K pairs under matched LoRA settings, 520 AdvBench prompts: fixed refusal refusal rate 60.6% to 16.2% and adapted harm 0.224 to 0.490; NEST 67.7% to 34.2% and 0.187 to 0.374 (Table 8) (p. 9): "NEST retains a higher refusal rate and lower
adapted-rubric harm after continuation (Table 8), extending the retention finding beyond the original
adaptation domain."

- Boundary (search pipeline): It does not establish that distributional support causes retention: perplexity, length, grounding and diversity are confounded, the paper says so, and no experiment varies one while holding the others. It also does not show that NEST survives adversarial fine-tuning, that the ordering holds at frontier scale, or that a perplexity threshold transfers to a new model or dataset.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.10971v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.10971
- Versioned PDF: https://arxiv.org/pdf/2611.10971v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-21.xml` (SHA-256 `36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10971 (captured bytes SHA-256 `29d83649c402195da3984479104d4a43f47ae10ea6d51be89271a629dc946310`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 443

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

