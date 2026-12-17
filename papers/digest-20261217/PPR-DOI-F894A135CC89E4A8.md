---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F894A135CC89E4A8
title: "Entity J-Space Is an Output Interface, Not the Consumer-Independent Code at the Memory Position"
authors: ["James O'Neill", "Fergal Reid"]
year: 2026
doi: "10.48550/arxiv.2612.25419"
doi_type: arxiv-repository-doi
arxiv: "2612.25419v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25419"
latest_url: "https://arxiv.org/abs/2612.25419"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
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
arxiv_api_bytes_sha256: "c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9"
datacite_json_sha256: "be726ee719670d15ea0d6093321b39fc1b2310c185c1ab6c8825176aa13e57dd"
arxiv_abs_html_sha256: "e63bf4bde387f13b8ec40ef5d9e7d1b4153ca7c24fc7a71e4686dbd0d25a2812"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Entity J-Space Is an Output Interface, Not the Consumer-Independent Code at the Memory Position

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

- `Digest: December 17`; ledger line 152; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Entity J-Space Is an Output Interface, Not the Consumer-Independent Code at the Memory Position** · P1
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): In jointly trained Qwen3-4B-Instruct-2507 LateBind models (4/8 passing seeds) using an attention-masked memory bottleneck, patching entity-J at causal layers 20–23 redirects 0/1,024 counterfactual actions while the non-J complement matches the full-state patch (446/512 early cue, 437/512 late cue), surviving a 1,276–4,910-fold entity-J energy reduction where non-J transfers 640/640 actions versus 0/640 for entity-J. Across 26/32 OLMo-3-7B and 27/32 OLMo-3.1-32B preregistered checkpoints, entity-J matches an equal-rank random subspace within ±0.004 (against a ±0.05 margin), while across twelve checkpoints from three families a task basis redirects 679/768 reports and 650/768 actions cross-consumer (vs. at most 1/768 random), and in frozen Qwen2.5-72B prose J transfers 0/256 at the memory token (layer 16) before reaching 256/256 at readout layer 76. ([full text](https://arxiv.org/pdf/2612.25419v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Establishes a causal identification test for mechanistic interpretability: showing J-space readability at the storage token and near-output sufficiency (256/256 at layer 76 in Qwen2.5-72B) does not mean an output-derived subspace is the consumer-independent shared code at upstream memory sites (0/256 at layer 16). Claims are bounded to single-step retrievals on 8–32-entity LateBind and ordinary prose tasks, because only one of eight models passed the four-step rewrite gate, CLUTRR adapters failed full-state patching, and the cross-consumer task basis is a concept-set-specific categorical contrast code (6/256 transfer in Qwen and 0/256 in OLMo on disjoint concepts). ([full text](https://arxiv.org/pdf/2612.25419v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Entity-J transfers zero counterfactual actions at causal layers 20–23 in jointly trained LateBind models while its non-J complement matches full-state transfer — 0/1,024 entity-J vs. 446/512 early and 437/512 late non-J complement (p. 7): "Under that intervention, the entity-J component redirects 0/1,024 actions, while patching everything except J exactly matches full-state transfer in both cue conditions (Table 2)."
- Across 53 preregistered OLMo-3-7B and OLMo-3.1-32B checkpoints, entity-J is statistically equivalent to an equal-rank random subspace while the non-J complement preserves full-state transfer — ±0.004 within ±0.05 margin; ≥0.975 non-J lower bound (p. 8): "The entity-J component is equivalent to an equal-rank random subspace (90% interval of the normalised difference within ±0.004 in every cell, against a margin of ±0.05). The non-J complement reproduces the full-state effect (95% lower bound at least 0.975)."
- A rank-8 task basis fitted on natural donor-source differences transfers across consumers in both directions without output gradients — 679/768 reports and 650/768 actions vs. ≤1/768 random (p. 9): "Fitted only on action episodes and reused without refitting, it redirects 679/768 held-out verbal reports. Fitted only on report episodes, it redirects 650/768 independent actions. Equal-rank random bases redirect at most 1/768 (Figure 6, Table 17)"
- Direct penalization suppresses entity-J energy 1,276–4,910-fold below random-penalty controls without degrading action transfer through full or non-J patches — 1,276–4,910-fold energy drop; 640/640 non-J vs. 0/640 entity-J (p. 38): "Their held-out entity-J energy at layer 20 is 1,276–4,910-fold lower than in the paired random controls. Yet full and non-J cumulative patches through layers 20–23 each transfer 640/640 pooled actions, while entity-J patches transfer 0/640."

- Boundary (search pipeline): Main mediation relies on rank-16 LoRA adapters rather than full-parameter pretraining of the action head, only 4/8 initial Qwen3-4B seeds learned both consumers, and the concept-specific task basis leaves open how open-vocabulary or continuous compositional concepts are stored upstream of readout.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.25419v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.25419
- Versioned PDF: https://arxiv.org/pdf/2612.25419v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-01.xml` (SHA-256 `c0c6a8fe5789857ee6ab7554a423c38d096eba271f518aa0b6568ed5796debd9`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.25419 (captured bytes SHA-256 `be726ee719670d15ea0d6093321b39fc1b2310c185c1ab6c8825176aa13e57dd`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.25419.html` (SHA-256 `e63bf4bde387f13b8ec40ef5d9e7d1b4153ca7c24fc7a71e4686dbd0d25a2812`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 152

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
