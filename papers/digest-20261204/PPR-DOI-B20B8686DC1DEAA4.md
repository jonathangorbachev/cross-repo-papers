---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B20B8686DC1DEAA4
title: "DP-Bits: Bounding the Influence of Untrusted Data on AI Agent Planners with Priced Guidance"
authors: ["Nils Lukas", "Tameem Bakr"]
year: 2026
doi: "10.48550/arxiv.2612.05556"
doi_type: arxiv-repository-doi
arxiv: "2612.05556v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.05556"
latest_url: "https://arxiv.org/abs/2612.05556"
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
categories: ["cs.CR", "cs.AI"]
primary_category: "cs.CR"
digest_date: 2026-12-04
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04"
datacite_json_sha256: "a2081410409af1c9033ca58d1fefd26acca6927ec7d8d0e2eabff0035d185ae6"
arxiv_abs_html_sha256: "62e3e615b67605a7f3f1d7fd5f64ea4eb381097d6f66ae31a144c1a8d3d97d26"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# DP-Bits: Bounding the Influence of Untrusted Data on AI Agent Planners with Priced Guidance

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

- `Digest: December 4`; ledger line 238; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **DP-Bits: Bounding the Influence of Untrusted Data on AI Agent Planners with Priced Guidance** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): DP-Bits bounds how far untrusted documents can steer an isolated AI agent planner by pricing multiple-choice reader answers against the planner's prediction and enforcing a per-source bit budget B, proving any transcript goal S is at most 2^B times as likely as in a muted session (one-directional differential privacy with ε = B ln 2, so a 0.1% muted-session action is at most 1.6% at 4 bits) while bounding certification search over k steps to O(k 2^t) nodes versus O(\|Σ\|^nk) for n-character hints. In the reported Qwen3.6-27B evaluation on AgentDyn, the strongest adaptive attack succeeds in 30 of 120 cases against Twin Agent (free-text hints of at most 200 characters), compared with only 2 against DP-Bits at 32 bits per source and none at 4 bits. ([full text](https://arxiv.org/pdf/2612.05556v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Provides a formal, composable information-flow bottleneck (layer L2) for agentic safety that bridges differential privacy, priced guidance, and tractable worst-case certification against adaptive prompt injections. Crucially, the B-bit bound covers only the planner's discrete choices and not values passed unread via handle fillers (whose adaptive attacks are deferred to Appendix H.1), relies on accurate provenance and complementary L3/L4 authorization/consent policies, and in this excerpt only reports partial Qwen-family numbers (with main evaluation sections omitted between pages 7 and 25). ([full text](https://arxiv.org/pdf/2612.05556v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Adaptive attack success rate on AgentDyn with Qwen3.6-27B against Twin Agent (200-char hints) versus DP-Bits at 32 and 4 bits per source — 30/120 (Twin Agent) vs 2/120 (DP-Bits, 32 bits) and 0/120 (DP-Bits, 4 bits) (p. 2): "succeeds in 30 of 120 cases against Twin Agent [3], which gives the planner free-text hints of at most 200 characters, but in only 2 against DP-Bits at 32 bits per source and in none at 4 bits."
- Provable B-bit influence bound comparing the real session to the muted session — Pr[S | D] <= 2^B Pr[S | D_emptyset] (p. 5): "In words, what readers report about the attacker’s documents makes any goal at most 2B times as likely as when they report nothing."
- Numerical example of the 4-bit influence bound on a destructive action — 0.1% muted -> <= 1.6% at 4 bits (p. 5): "For example, a call that deletes every e-mail with probability 0.1% in the muted session has probability at most 1.6% with 4 bits."
- Scope boundary of handle-forwarded values relative to the DP-Bits bound — Handle values excluded from the B-bit bound (p. 6): "A handle passes such a value into a tool call without the planner reading it, like the variables of CaMeL [2], so the value does not change the plan, but the bound does not cover the value itself."

- Boundary (search pipeline): Pages 8 through 24 (containing the full empirical utility tables across AgentDojo/AgentDyn, model scaling curves, and Appendix H.1 handle-filler attack evaluations) are omitted from the provided excerpt, leaving only headline Qwen3.6-27B adaptive-attack numbers and plot visuals on page 1; additionally, adaptive attacks on the handle filler are explicitly excluded from the main text.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.05556v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.05556
- Versioned PDF: https://arxiv.org/pdf/2612.05556v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-02.xml` (SHA-256 `d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.05556 (captured bytes SHA-256 `a2081410409af1c9033ca58d1fefd26acca6927ec7d8d0e2eabff0035d185ae6`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.05556.html` (SHA-256 `62e3e615b67605a7f3f1d7fd5f64ea4eb381097d6f66ae31a144c1a8d3d97d26`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 238

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
