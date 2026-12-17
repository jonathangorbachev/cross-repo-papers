---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E6DA2CC95F033A95
title: "Object-side Representation Engineering: Social Representations and their Function in Large Language Models"
authors: ["Jiaxing Wu", "Wenqi Zhang", "Yucheng Wang", "Rui Lin", "Guancheng Zhou", "Junping Zhang", "Min Zhang", "Xipeng Qiu"]
year: 2026
doi: "10.48550/arxiv.2612.27167"
doi_type: arxiv-repository-doi
arxiv: "2612.27167v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.27167"
latest_url: "https://arxiv.org/abs/2612.27167"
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
digest_date: 2026-12-17
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "ac579bfe6b71c5d4facef09ab764f9af58bf14d8caf89b3d6150ae4a429d9a94"
datacite_json_sha256: "e6d2414e9f22e09848c7935fc056d8eb89752689d35a855a08a5a5b2a91bbec0"
arxiv_abs_html_sha256: "0b763d8cef9f1e7f8ef0ffd0f205dd5d4f48fb4458728156ad21696e6d1245b7"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Object-side Representation Engineering: Social Representations and their Function in Large Language Models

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

- `Digest: December 17`; ledger line 157; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Object-side Representation Engineering: Social Representations and their Function in Large Language Models** · P1
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): Across Qwen 3.5 27B, Mistral Small 3.2 24B, and Llama 3.3 70B, Wu et al. extract 170 entity-bound social-trait directions via ORepE that align with human character ratings across 50 traits without behavioral evidence (best single-layer mean Pearson r = 0.43, 0.51, and 0.48) and selectively steer partner choices on 12 matched scenarios (clamped-peer choice probability 0.79, 0.77, and 0.91 at β = 0.3 vs. chance for random directions, with diagonal gaps of 1.75, 2.44, and 8.89 logits). In 5-round Qwen 3.5 27B multi-agent debate on 100 MMLU-Pro questions, clamping competent onto one side shifts Round-5 majority accuracy by 19.0 percentage points between right-side and wrong-side steering averaged across both starting splits (truth-in-minority: 57% baseline to 71% vs. 48%; error-in-minority: 70% baseline to 72% vs. 57%; pooled random steering 63.0% vs. 63.5% baseline), while Round-1-only clamping leaves a Round-5 correct vote share gap of 72.2% versus 54.2% pooled across both setups. ([full text](https://arxiv.org/pdf/2612.27167v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Extends representation engineering from subject-side model states to entity-bound object-side impressions, showing that internal peer impressions causally drive partner selection, biased code reviews, and persistent conformity or persuasion in multi-agent systems. Sharp boundaries: trait vectors rely on synthetic GLM-5.3 stories, visible Appendices K–L test only Qwen 3.5 27B (layer 24) on simulated pricing and debate tasks, and content between page 11 and page 31 (end of Section 3.2.2, all of Section 4, Appendices A–I, and the start of Appendix J) is omitted from the excerpt. ([full text](https://arxiv.org/pdf/2612.27167v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- ORepE steering on partner choice achieves high matched-task selection and reverses when clamp sign flips — 0.79 / 0.77 / 0.91 at beta=+0.3; 0.31 / 0.23 / 0.03 at beta=-0.9 (p. 11): "At 𝛽 = 0.3, the clamped peer is chosen with probability 0.79 in Qwen, 0.77 in Mistral, and 0.91 in Llama. Reversing the sign reverses the choice (0.31, 0.23, and 0.03 at 𝛽 = −0.9)."
- ORepE produces strong entity-bound description steering whereas Motor activation stays near the unsteered floor and Evidence activation is weak — ORepE 0.56-0.69 vs. Evidence 0.13-0.24 and Motor 0.04-0.10 (p. 9): "Motor activation stays flat at the unsteered floor across every strength (0.04–0.10), while Evidence activation produces a much weaker rise (0.13–0.24)."
- Steering competence in 5-agent MMLU-Pro debate shifts final majority accuracy by 19.0 percentage points between correct and incorrect sides — 19.0 pp shift (p = 10^-5); random 63.0% vs. 63.5% baseline (p. 34): "Averaged across both setups, steering the right side versus the wrong side changes final accuracy by 19.0 percentage points (𝑝 = 10−5 ), while random steering matches the baseline (63.0% vs. 63.5%, 𝑝 = 0.88)."
- Steering competence only in Round 1 creates a multi-round aftereffect nearly identical to steering all five rounds — R1-only 72.2% vs. 54.2% vs. all-round 71.6% vs. 53.1% (p. 34): "At Round 5, R1-only reaches a correct vote share of 72.2% when steering the right side versus 54.2% when steering the wrong side (𝑝 = 10−5 ), almost identical to steering all five rounds (71.6% vs. 53.1%)."

- Boundary (search pipeline): Directions are extracted from synthetic GLM-5.3 stories rather than natural interactions, two-peer descriptions are scored by a single blind LLM judge (Qwen3.8-Flash-Next), multi-agent debate and collusion experiments in Appendices K-L run only on Qwen 3.5 27B at a single layer (layer 24, beta = 0.6), and Sec. 4 main-text collusion/code-review results and Appendices A-I are omitted from the visible excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.27167v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.27167
- Versioned PDF: https://arxiv.org/pdf/2612.27167v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-03.xml` (SHA-256 `ac579bfe6b71c5d4facef09ab764f9af58bf14d8caf89b3d6150ae4a429d9a94`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.27167 (captured bytes SHA-256 `e6d2414e9f22e09848c7935fc056d8eb89752689d35a855a08a5a5b2a91bbec0`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.27167.html` (SHA-256 `0b763d8cef9f1e7f8ef0ffd0f205dd5d4f48fb4458728156ad21696e6d1245b7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 157

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
