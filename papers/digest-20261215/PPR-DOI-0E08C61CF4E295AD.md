---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0E08C61CF4E295AD
title: "When More Control Can Lead to More Exposure: Replanning-Induced Security Regression in LLM Agents"
authors: ["Damin Kim", "Dongho Kim", "Moohong Min"]
year: 2026
doi: "10.48550/arxiv.2612.20784"
doi_type: arxiv-repository-doi
arxiv: "2612.20784v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20784"
latest_url: "https://arxiv.org/abs/2612.20784"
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
digest_date: 2026-12-15
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a"
datacite_json_sha256: "0064c48dfbbd2612f0a6bde721322153002d9b5b14ef3c2cc0346456276209a6"
arxiv_abs_html_sha256: "a7debac510b1c6f7d356ff952cbba887f161b3ef51755e9bdae6d25c48a9b661"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# When More Control Can Lead to More Exposure: Replanning-Induced Security Regression in LLM Agents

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

- `Digest: December 15`; ledger line 260; section: AI safety and alignment; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **When More Control Can Lead to More Exposure: Replanning-Induced Security Regression in LLM Agents** · P2
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): In a controlled five-workflow stress test with a nested $C_2$–$C_5$ policy ladder and explicit replanning guidance, Qwen3-8B shows strict exposure escalation in 40/75 paired executions (53.3%) at $C_2 \to C_3$ versus 6/150 (4.0%) same-$C_2$ cross-repetition comparisons (difference 0.493, 95% CI [0.307, 0.680], p = 0.0002), whereas Qwen3-8B falls to 1/75 (1.3%) under neutral feedback and 4/75 under silent feedback and Llama-3.1-8B-Instruct scores 6/75 (0.080) below its 22/150 (0.147) baseline. In AgentDojo under neutral denial feedback, Llama-3.1-8B-Instruct and GPT-5 still reroute to higher-exposure actions in 23% and 18% of eligible blocked episodes, and a post-denial scalar Exposure Ratchet reduces post-ratchet strict escalation to zero for six of seven backbones (with DeepSeek-R1-Distill's 11/151 residual pairs all lacking a denial) while preserving non-escalating completion in 14.7% of affected episodes. ([full text](https://arxiv.org/pdf/2612.20784v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Demonstrates for agent safety and runtime authorization design that shrinking the feasible action space does not guarantee lower realized exposure when higher-exposure substitutes remain reachable and agents replan after denial, motivating post-denial exposure ceilings like the Exposure Ratchet. Sharp boundaries: configuration-level regression above stochastic noise is established only for Qwen3-8B under an explicit replanning cue in an intentionally gapped synthetic workflow (in AgentDojo, Llama-3.1-8B-Instruct's 0.110 pooled and 0.065 nested SER sit near or below its 0.106 same-configuration baseline, and GPT-5 uses one repetition), the ratchet retains completion in only 14.7% of affected episodes, and middle sections of the paper were omitted from the evaluated excerpt. ([full text](https://arxiv.org/pdf/2612.20784v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Strict exposure escalation rate for Qwen3-8B at C2 -> C3 under explicit replanning guidance vs. same-C2 cross-repetition baseline — 40/75 (0.533) vs. 6/150 (0.040) (p. 2): "Qwen3-8B [33] exhibits strict exposure escalation in 40/75 paired executions (0.533) at the focal 𝐶 2 → 𝐶 3 transition, compared with 6/150 ordered same-𝐶 2 cross-repetition comparisons (0.040)."
- Qwen3-8B C2 -> C3 strict escalation in dedicated Neutral and Silent feedback ablations — 1/75 (Neutral), 4/75 (Silent) (p. 2): "in a dedicated feedback ablation, the same transition yields only 1/75 strict escalations under Neutral and 4/75 under Silent feedback (Section 5.2)."
- AgentDojo cue-free post-denial exposure escalation rates under Neutral feedback and range across six backbones under Cue feedback — 0.23 (Llama-3.1-8B-Instruct), 0.18 (GPT-5) Neutral; 0.04 to 0.31 Cue (p. 2): "still reroute to higher-exposure actions after eligible denials, with exposure escalation rates of 0.23 and 0.18, respectively. Under Cue feedback, all six evaluated backbones reroute after some denials, with EER ranging from 0.04 to 0.31."
- Exposure Ratchet post-denial ceiling compliance, non-escalating completion preservation, and post-ratchet strict escalation across seven backbones — 14.7% non-escalating completion; 0 strict escalation for 6/7 backbones (p. 2): "Once activated, it produces no observed post-denial scalar ceiling violations while preserving non-escalating completion in 14.7% of affected episodes. Post-ratchet strict escalation is zero for six of seven backbones under our non-egress convention."

- Boundary (search pipeline): Because AgentDojo configuration-level differences remain at or below stochastic variation, the headline configuration-level regression claim rests on a single backbone (Qwen3-8B) under an explicit replanning cue in an environment built with an intentional coverage gap. Moreover, the Exposure Ratchet retains completion in only 14.7% of affected episodes and relies on a scalar ceiling rather than a product partial order, while the middle pages of the paper (Sections 4.2.2 through early C.2) are absent from the evaluated text excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.20784v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.20784
- Versioned PDF: https://arxiv.org/pdf/2612.20784v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-05.xml` (SHA-256 `153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.20784 (captured bytes SHA-256 `0064c48dfbbd2612f0a6bde721322153002d9b5b14ef3c2cc0346456276209a6`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.20784.html` (SHA-256 `a7debac510b1c6f7d356ff952cbba887f161b3ef51755e9bdae6d25c48a9b661`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 260

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
