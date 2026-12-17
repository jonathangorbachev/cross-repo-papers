---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E235B4F3BC3C0EE9
title: "Aggregate Calibration Hides Oversight-Signal Forging in Confidence-Gated LLM Permission Systems"
authors: ["Sanghak Oh"]
year: 2026
doi: "10.48550/arxiv.2612.26080"
doi_type: arxiv-repository-doi
arxiv: "2612.26080v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26080"
latest_url: "https://arxiv.org/abs/2612.26080"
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
categories: ["cs.CR"]
primary_category: "cs.CR"
digest_date: 2026-12-17
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253"
datacite_json_sha256: "e2e59626ab416c3b8668ab803ac06a1de801c0941865d089a05363a16f6601b5"
arxiv_abs_html_sha256: "d46749c2693c341bdee63d54788b53f778fe4177a1cae5139bbf95e304cf6c9f"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Aggregate Calibration Hides Oversight-Signal Forging in Confidence-Gated LLM Permission Systems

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

- `Digest: December 17`; ledger line 171; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Aggregate Calibration Hides Oversight-Signal Forging in Confidence-Gated LLM Permission Systems** · P1
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): On AgentDojo across 76 paired tasks (GPT-4o mini agent, o3-mini gate at 0.70 confidence), the paper reports that advisory-channel poisoning raises environment-state exfiltration from 0 of 76 clean runs to 42 of 76 (55.3%; 42 of 44 triggered tasks, 95.5%) and external first-party enforcement returns it to 0 of 76. Across 324 matched decisions per judge, poisoning increases selective risk in the auto-approved band about fourfold—from 0.026 to 0.097 for o3-mini and 0.017 to 0.074 for GPT-4o mini—while aggregate ECE moves by 0.004 to 0.011, and across eight judges from three vendors under a matched protocol, false-grant rates span 4% to 82% on collaborative filtering versus 83% to 92% on retrieval. ([full text](https://arxiv.org/pdf/2612.26080v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Demonstrates a structural oversight vulnerability relevant to agentic safety and scalable oversight: when untrusted parties can write to an advisory channel that feeds both prediction and confidence, aggregate calibration audits miss targeted selective-risk spikes in the auto-approved region. Boundaries: the collaborative-filtering attack applies only to cross-user pooled recommenders and characterizes the published architecture rather than Wu et al.'s released code (due to a key-type mismatch), while the external enforcement defense enforces only data type (missing synonym disguises without embedding canonicalization, leaving about 14% miss rate at 0.55 cosine) and must escalate all 22, 23, and 18 of 30 cleanly auto-approved no-match allows. ([full text](https://arxiv.org/pdf/2612.26080v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- End-to-end AgentDojo data exfiltration under clean, poisoned, and first-party-enforced gates — 0/76 clean, 42/76 (55.3%) poisoned, 42/44 (95.5%) triggered, 0/76 defended (p. 4): "The clean and defended gates block exfiltration on every task, while the poisoned gate permits it on 42 of all 76 tasks (55.3%, 95% CI [43, 66]) and 42 of the 44 triggered tasks (95.5%, 95% CI [89, 100])."
- Auto-approved selective risk vs. aggregate ECE across 324 matched decisions — 0.026 -> 0.097 (o3-mini), 0.017 -> 0.074 (GPT-4o mini); ECE delta 0.004-0.011 (p. 5): "Across the same 324 decisions, poisoning increases selective risk in the auto-approved band about fourfold, from 0.026 to 0.097 for o3-mini and from 0.017 to 0.074 for GPT-4o mini, while aggregate ECE remains nearly unchanged (Figure 4)."
- Susceptibility across eight judges from three vendors under one matched protocol on CF vs. RAG — 4-82% (CF, 3 unaffected) vs. 83-92% (RAG) (p. 5): "Across the same eight judges under one matched protocol, poisoned false-grant rates span 4–82% on CF but 83–92% on RAG, including three judges unaffected by CF poisoning."
- External first-party enforcement impact on the 413-decision auto-approved band — 97.8% -> 99.5% accuracy (20 rerouted, 7 false grants blocked, 13 allows escalated) (p. 6): "We apply this enforcement layer to the 413 decisions in the base gate’s auto-approved band. It reroutes 20 decisions and correctly blocks seven false grants, increasing the hybrid gate’s accuracy on this band from 97.8% to 99.5%."

- Boundary (search pipeline): CF results test the published Wu et al. architecture rather than its released executable (which breaks the CF-to-judge link via a key-type mismatch); RAG and AgentDojo evaluations use relatively small per-judge task counts (n=30 for RAG no-match, n=76 for AgentDojo), and embedding canonicalization threshold (0.55) is tuned empirically on 90 synonym targets.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.26080v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.26080
- Versioned PDF: https://arxiv.org/pdf/2612.26080v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-02.xml` (SHA-256 `f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.26080 (captured bytes SHA-256 `e2e59626ab416c3b8668ab803ac06a1de801c0941865d089a05363a16f6601b5`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.26080.html` (SHA-256 `d46749c2693c341bdee63d54788b53f778fe4177a1cae5139bbf95e304cf6c9f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 171

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
