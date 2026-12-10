---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0A61B99E79E3CDA6
title: "Do Mixture-of-Experts Transformers Repair Routing Errors?"
authors: ["Ahmed Haj Ahmed", "Lucas Bandarkar"]
year: 2026
doi: "10.48550/arxiv.2612.12529"
doi_type: arxiv-repository-doi
arxiv: "2612.12529v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.12529"
latest_url: "https://arxiv.org/abs/2612.12529"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-09
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc"
datacite_json_sha256: "246ce6a6df149f4ba4c11a45b02f8147740473098bedbe7b4258a564166e15cf"
arxiv_abs_html_sha256: "e1659b6765aa1dea5d41ec4860e2489ed1f4e2cf02fd81ab38b8d172d9429177"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Do Mixture-of-Experts Transformers Repair Routing Errors?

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

- `Digest: December 9`; ledger line 191; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Do Mixture-of-Experts Transformers Repair Routing Errors?** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Across over 1M interventions on three MoE families (OLMoE-1B-7B, Qwen1.5-MoE-A2.7B, DeepSeek-V2-Lite) and two dense models (OLMo-1B, Qwen1.5-1.8B) on WikiText-2, the authors find no routing-specific self-repair: swapping top-two gate weights leaves +0.0014 to +0.0026 more final-layer relative deviation than a per-instance size-matched random null (and +0.0031 to +0.0095 for top-expert replacement across depth bands), while dense models shrink matched random noise more. Causal freezing shows downstream routers add 31–44% of early-layer misroute lens KL while RMSNorm rescaling (whose freezing raises OLMoE residual deviation 1.3–3.1× and lens KL 2.6–12×) and shared experts (cutting lens KL by 26–61% across bands) reduce output damage, and the no-repair and router-freeze results hold under INT8 router quantization (quantitative all-router INT8 results are truncated from the visible text). ([full text](https://arxiv.org/pdf/2612.12529v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Shows for MoE compression, serving, and mechanistic interpretability that apparent recovery from routing errors is generic depth-wise attenuation plus norm rescaling and shared-expert output damage reduction rather than active self-repair, explaining why late-layer errors persist and why raw router-flip rates (47–97% under matched random noise) mostly track perturbation size. Restricted in the visible text to single-pass WikiText-2 residual-stream, logit-lens KL, top-prediction, and routing metrics on OLMoE-1B-7B, Qwen1.5-MoE-A2.7B, and DeepSeek-V2-Lite without downstream task accuracy evaluation, multi-token/optimized misroutes in causal ablations, or isolating dense-vs-MoE confounds such as parameter count and perturbation type (Section 6 and appendices truncated). ([full text](https://arxiv.org/pdf/2612.12529v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Weight swap (a) leaves slightly more final-layer relative deviation than its per-instance size-matched random null (c) across all three MoE models, showing no routing-specific repair. — +0.0014 to +0.0026 mean delta rel. dev. (51–54% pairs > null) (p. 5): "The weight swap (a) leaves more damage than its matched null (c) on all three models, with intervals excluding zero (Table 2, left), and lens KL agrees on Qwen and DeepSeek (OLMoE’s interval spans zero)."
- When a misroute triggers downstream router flips, freezing downstream routers removes 31–44% of early-layer lens KL damage, indicating routing cascades amplify rather than repair early errors. — 31–44% early, 17–27% mid, 5–9% late lens KL removed (p. 6): "Among misroutes that triggered a cascade, freezing downstream routers at their clean choices removes 31–44% of the damage from early misroutes and under a tenth from late ones (Table 3), and reduces damage in 66–85% of instances."
- Fixing shared-expert outputs to clean values worsens early-layer damage on all metrics, showing shared experts absorb early functional damage (45–61% of lens KL). — 45% (Qwen1.5-MoE) to 61% (DeepSeek-V2-Lite) early lens KL absorbed (p. 7): "In early layers, fixing the shared experts’ output to its clean value makes damage worse in both lens KL and deviation, for both models and in most instances (Table 11, Appendix G): the live shared experts were absorbing it, 45–61% of early-layer lens KL (Table 3)."
- Under full-depth INT8 router quantization on OLMoE, final-layer lens KL is indistinguishable from a trajectory-clamped random null within 6.2% of total damage. — −0.0000 [−0.0003, +0.0003] vs. 0.0057 total KL (p. 31): "The INT8 difference in final-layer lens KL is −0.0000 with CI [−0.0003, +0.0003], against a total damage level of 0.0057. That bounds the difference within 6.2% of the total damage (Table 18)."

- Boundary (search pipeline): In the provided excerpt, pages 9–29 and part of page 30 (Sections 5.2–6 and Appendices A–I tables) are omitted, limiting visibility into per-table breakdown details for dense comparisons, full INT8/INT4 cross-model tables, and destination-expert pilots; cross-model comparisons (e.g., shared-expert vs. non-shared-expert router-cascade share and MoE vs. dense norm dependence) remain confounded by depth, width, expert count, parameter count, and perturbation type.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.12529v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.12529
- Versioned PDF: https://arxiv.org/pdf/2612.12529v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-02.xml` (SHA-256 `d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.12529 (captured bytes SHA-256 `246ce6a6df149f4ba4c11a45b02f8147740473098bedbe7b4258a564166e15cf`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.12529.html` (SHA-256 `e1659b6765aa1dea5d41ec4860e2489ed1f4e2cf02fd81ab38b8d172d9429177`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 191

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
