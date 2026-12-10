---
type: paper
provenance: external-literature
paper_id: PPR-DOI-562B12F6CC4E7F55
title: "VISTA: Efficient Multi-Teacher On-Policy Distillation for Large Language Models via Routing-Preserving Importance Sampling"
authors: ["Lingyuan Liu", "Mengxiang Zhang"]
year: 2026
doi: "10.48550/arxiv.2612.07534"
doi_type: arxiv-repository-doi
arxiv: "2612.07534v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07534"
latest_url: "https://arxiv.org/abs/2612.07534"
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
digest_date: 2026-12-07
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59"
datacite_json_sha256: "51a14ae377db7125651fd46d3c595309c81f3b5bb1b7e2705a810440251770bc"
arxiv_abs_html_sha256: "e7de2fba7eca5e56e7f9b899235401be99afb2566922d75cf0e745e9df5e2d7c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# VISTA: Efficient Multi-Teacher On-Policy Distillation for Large Language Models via Routing-Preserving Importance Sampling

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

- `Digest: December 7`; ledger line 194; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **VISTA: Efficient Multi-Teacher On-Policy Distillation for Large Language Models via Routing-Preserving Importance Sampling** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): Across 3-seed LoRA multi-teacher on-policy distillation on a 60k-prompt IF/Math/Code mixture, the paper reports that VISTA (always querying the routed specialist as a control variate plus one variance-adaptive auxiliary teacher with probability p=0.50 for ρ=0.20 counterfactual pool mass) improves normalized average and worst-domain recovery (Ravg, Rworst) over Hard MOPD on Qwen2.5 7B→1.5B (0.445, 0.303 vs. 0.336, 0.214), Qwen2 7B→1.5B (0.390, 0.192 vs. 0.320, 0.139), and Gemma 2 9B→2B (0.519, 0.476 vs. 0.379, 0.314), while outperforming single-teacher OPD, TA-OPD, and ExOPD. On Qwen2.5, VISTA retains 97.3% of Exact-Pool Ravg (0.4454 vs. 0.4576) with 49.9% fewer teacher evaluations (1.5021 vs. 3) and 21.3% lower wall-clock time (~6.3 h vs. ~8.0 h), cuts gradient RelMSE to 0.0132 (vs. 0.0308 for uniform VISTA-U and 0.3760 for Plain IS), prevents worst-domain collapse under 8:1:1/1:8:1/1:1:8 domain skews (Rworst 0.223, 0.236, 0.246 vs. 0.033, 0.021, 0.128 for Hard MOPD), and holds on full-parameter 7B→1.5B (Ravg 0.4894 vs. 0.3431) and 14B→7B (0.7541 vs. 0.6784) runs. ([full text](https://arxiv.org/pdf/2612.07534v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Highly relevant to post-training multi-teacher distillation pipelines: it shows that discarding non-routed teachers creates severe worst-domain collapse under mixture skew and that using the always-evaluated routed teacher as a control variate with residual-adaptive importance sampling recovers nearly full-pool performance at 1+p teacher queries. Sharp boundaries apply: experiments only test K=3 same-family specialists with compatible tokenizers, domain-label routing, fixed ρ=0.20, and co-resident teachers on A100 GPUs; IF relies on gpt-3.5-turbo judging; p=0.10 degrades below hard routing due to 1/p variance; and full-parameter/14B→7B results lack multi-seed variance. ([full text](https://arxiv.org/pdf/2612.07534v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- VISTA improves both average and worst-domain recovery over Hard MOPD across all three model families — +0.109/+0.070/+0.140 Ravg and +0.089/+0.053/+0.162 Rworst over Hard MOPD (p. 8): "Relative to Hard MOPD, VISTA improves Ravg by 0.109 on Qwen2.5, 0.070 on Qwen2, and 0.140 on Gemma 2, and improves Rworst by 0.089, 0.053, and 0.162, respectively."
- Variance-adaptive auxiliary allocation halves gradient MSE and improves cosine similarity over uniform sampling at matched query cost — RelMSE 0.0132 vs. 0.0308; Cosine 0.9967 vs. 0.9887 (p. 9): "At the same auxiliary-query probability, VISTA lowers RelMSE from 0.0308 (VISTA-U) to 0.0132 and raises cosine from 0.9887 to 0.9967, showing that residual-adaptive allocation preferentially queries the teachers that dominate the counterfactual correction."
- VISTA retains nearly all Exact-Pool average recovery while halving realized teacher queries and cutting training time on Qwen2.5 — 97.3% Exact-Pool Ravg (0.4454 vs. 0.4576), 49.9% fewer queries, 21.3% faster (p. 25): "VISTA thus reduces realized teacher queries by 49.9% and elapsed training time by 21.3% (1.27× speedup) relative to Exact Pool while retaining 97.3% of its average recovery (0.4454 versus 0.4576)"
- Counterfactual supervision prevents severe worst-domain degradation caused by imbalanced domain mixtures under hard routing — Hard MOPD Rworst drops to 0.033/0.021/0.128 vs. VISTA 0.223/0.236/0.246 (p. 9): "Hard MOPD deteriorates sharply in the domains starved by the skew: its Rworst falls from 0.2144 under the balanced mixture to 0.033, 0.021, and 0.128 under the IF-, Math-, and Code-dominant mixtures"

- Boundary (search pipeline): Counterfactual pool mass ρ=0.20 is fixed throughout without sensitivity ablations; all K=3 frozen teachers remain co-resident in GPU memory (~25 GiB peak) so scaling memory/latency with teacher offloading at larger K is unmeasured; full-parameter (7B→1.5B) and 14B→7B results in Table 9 lack multi-seed standard deviations; p=0.10 degrades below Hard MOPD (0.2376 vs. 0.3358 Ravg) due to 1/p variance amplification; and middle pages (11–24) are omitted.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.07534v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.07534
- Versioned PDF: https://arxiv.org/pdf/2612.07534v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-03.xml` (SHA-256 `8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.07534 (captured bytes SHA-256 `51a14ae377db7125651fd46d3c595309c81f3b5bb1b7e2705a810440251770bc`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.07534.html` (SHA-256 `e7de2fba7eca5e56e7f9b899235401be99afb2566922d75cf0e745e9df5e2d7c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 194

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
