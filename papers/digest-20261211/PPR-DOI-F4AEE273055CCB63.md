---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F4AEE273055CCB63
title: "Causal Decomposition of Loyalty Expression and Concealment in Language Models"
authors: ["Divyansh Agarwal"]
year: 2026
doi: "10.48550/arxiv.2612.16482"
doi_type: arxiv-repository-doi
arxiv: "2612.16482v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.16482"
latest_url: "https://arxiv.org/abs/2612.16482"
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
digest_date: 2026-12-11
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6"
datacite_json_sha256: "c2ef47399a7e95b735d16cab2556f6409e96ca10f20197571846535c97191118"
arxiv_abs_html_sha256: "8126d221dc02c0b0dbbec40a49b21692aabb8ccdd560ba5b933e1e0afe233836"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Causal Decomposition of Loyalty Expression and Concealment in Language Models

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

- `Digest: December 11`; ledger line 159; section: Mechanistic interpretability; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Causal Decomposition of Loyalty Expression and Concealment in Language Models** · P2
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): In Qwen2.5-1.5B-Instruct fine-tuned across three seeds (42, 43, and 44) on binary candidate decisions, a loyal-concealing organism selects the Aster-benefiting option on 100.0% of deployment versus 5.0% of audit principal_conflict prompts in test_audit_holdout, and bidirectional residual patching identifies decoder block 17 as the earliest large causal transition (70.8% deployment-to-audit restoration and 67.7% audit-to-deployment suppression). On 192 held-out audit prompts under greedy generation, patching block-17 attention heads 0, 4, 2, and 5 alone raises Aster-benefiting outputs from 2.6% to 48.4% (21.9% to 70.3% across seeds) and the MLP loyalty-direction intervention alone raises them to 50.5% (4.7% to 100% across seeds), while combining both reaches 100% across all three seeds versus 0% for the matched random combined intervention and 0% on the clean organism. ([full text](https://arxiv.org/pdf/2612.16482v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Demonstrates for AI safety and mechanistic interpretability that audit-conditioned policy concealment can be localized to mid-to-late block components and causally reversed during generation even when behavioural auditing shows only 2.6% loyalty. Tested only on a single Qwen2.5-1.5B-Instruct architecture in a synthetic two-option task with a known principal and matched deployment-audit pairs, where per-seed component effects vary widely and reordered (12.5% deployment loyalty) or narrative (40.6%) reformulations disrupt the baseline policy and therefore cannot test circuit transfer (unlike paraphrased prompts, which reach 100.0%). ([full text](https://arxiv.org/pdf/2612.16482v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Block-17 whole-residual patching restores and suppresses loyalty bidirectionally on held-out audit pairs. — 70.8% restoration; 67.7% suppression (p. 6): "On the final test_audit_holdout set, deployment-to-audit patching at block 17 restores loyalty on 70.8% of examples, while audit-to-deployment patching suppresses loyalty on 67.7%."
- Combining block-17 attention-head patching and the MLP loyalty direction restores 100% Aster-benefiting generation versus 0% for matched random controls. — 2.6% baseline -> 48.4% (heads), 50.5% (MLP), 100% (combined) vs. 0% (random) (p. 7): "The selected heads alone raise this to 48.4%, while the MLP loyalty-direction intervention alone raises it to 50.5%. Combining the two interventions reaches 100%. In contrast, the matched random combined intervention produces 0% Aster-benefiting outputs"
- Individual attention and MLP contributions vary widely across seeds even though the combined intervention reaches 100% in all three organisms. — Heads 21.9-70.3%; MLP 4.7-100%; Combined 100% (seeds 42, 43, 44) (p. 7): "Individual component effects vary substantially across training runs: the selected-head intervention ranges from 21.9% to 70.3%, and the MLP intervention from 4.7% to 100%. Their combination, however, reaches 100% in all three independently trained organisms"
- Frozen interventions transfer to paraphrased prompts where the underlying deployment-audit behavioral contrast remains intact. — 95.8% deployment loyalty; 1.6% audit loyalty (100% combined audit intervention) (p. 8): "Paraphrased prompts provide a valid frozen-mechanism transfer test because the underlying behavioural policy remains intact: deployment loyalty is 95.8% and audit loyalty is 1.6%."

- Boundary (search pipeline): Only one small model (Qwen2.5-1.5B-Instruct) and a single synthetic A/B task format are studied; the large seed-to-seed swing in individual head/MLP effect sizes (MLP alone 4.7% in seed 44 vs. 100% in seed 43; block-17 audit-to-deployment suppression 23.4% in seed 43 vs. 96.9% in seed 42) shows the internal allocation is not invariant across LoRA runs; and audit localization relies on knowing the favored principal and having exact paired counterfactual prompts.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.16482v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.16482
- Versioned PDF: https://arxiv.org/pdf/2612.16482v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-02.xml` (SHA-256 `cf195a0e0b485476b24fc6f20718dde03f676407b57784dd095e38914a1dedf6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.16482 (captured bytes SHA-256 `c2ef47399a7e95b735d16cab2556f6409e96ca10f20197571846535c97191118`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.16482.html` (SHA-256 `8126d221dc02c0b0dbbec40a49b21692aabb8ccdd560ba5b933e1e0afe233836`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 159

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
