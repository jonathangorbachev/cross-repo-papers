---
type: paper
provenance: external-literature
paper_id: PPR-DOI-49A9E26A6CA4F0B6
title: "Not All Teachers Are Reachable: A Statistical Manifold View of On-Policy Distillation"
authors: ["Mohan Jing", "Yue Yang", "Kaili Zhang", "Bo Tang", "Tao Liu", "Weiqing Li"]
year: 2026
doi: "10.48550/arxiv.2612.11322"
doi_type: arxiv-repository-doi
arxiv: "2612.11322v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11322"
latest_url: "https://arxiv.org/abs/2612.11322"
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
digest_date: 2026-12-08
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446"
datacite_json_sha256: "dafa47c248bedec8a09824babc7519e6d62953a27f533e4afe8a610535ede84f"
arxiv_abs_html_sha256: "46299b7c504efb7f8d541c74d36dcc36f38c772e88d73984b251e24a400b2b56"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Not All Teachers Are Reachable: A Statistical Manifold View of On-Policy Distillation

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

- `Digest: December 8`; ledger line 224; section: Post-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Not All Teachers Are Reachable: A Statistical Manifold View of On-Policy Distillation** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Distilling pre-RL Qwen3-1.7B on DAPO-Math-17k via sampled-token OPD, the paper reports that the same-pipeline Qwen3-1.7B-RL teacher achieves a final top-16 overlap ratio of 0.9816, KL of 0.0016, and 29.81% average math accuracy (versus 29.96% teacher), whereas larger Qwen3-4B-RL and Qwen3-8B-RL teachers plateau near 0.75 overlap with final KL of 0.2907 and 0.1665 and yield only 30.41% and 33.47% student accuracy despite teacher scores of 49.71% and 57.17%. Normalized geometric mixtures of pre-RL and RL distributions across weights 0.8 to 1.2 fit Qwen3-1.7B, 4B, and 8B students with final overlap ratios of 0.9612–0.9829 and KL of 0.0013–0.0034 (improving lambda = 1.2 average math accuracy by 1.2–2.0% over lambda = 1 students and 1.4–1.9% over RL teachers), while on Qwen3-4B domain-routed MOPD reaches closer to each RL teacher across math and code (0.9759 overlap, 0.0036 KL; 0.9584 and 0.0053 for ExOPD) than unrouted GeoMix (0.9173, 0.0346) or ProbMix (0.8910, 0.0686). ([full text](https://arxiv.org/pdf/2612.11322v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Explains a core post-training phenomenon for on-policy distillation: teacher benchmark accuracy alone does not predict OPD transfer when capacity mismatch places the teacher off the student's statistical manifold, motivating domain routing and pre-RL/RL log-space mixtures. Scope is tightly bounded to 1.7B–8B Qwen3 models trained for 1 epoch on a single seed (42) in non-thinking mode, leaving cross-family generalization, larger scales, and multi-seed variance untested. ([full text](https://arxiv.org/pdf/2612.11322v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Qwen3-1.7B fits its same-pipeline RL teacher closely but plateaus at lower overlap and higher KL with larger 4B and 8B RL teachers — 0.9816 overlap / 0.0016 KL (1.7B-RL) vs. ~0.75 overlap / 0.2907 (4B-RL) and 0.1665 KL (8B-RL) (p. 1): "Distilled from its own RL model, Qwen3-1.7B reaches a final top-16 overlap ratio of 0.9816 and a KL divergence of 0.0016. With Qwen3-4B-RL and Qwen3-8B-RL as teachers, its overlap ratio plateaus near 0.75, with final KL of 0.2907 and 0.1665, respectively."
- Larger same-family RL teachers achieve substantially higher math accuracy that transfers only weakly to the 1.7B OPD student — 30.41% vs. 49.71% (4B-RL); 33.47% vs. 57.17% (8B-RL) (p. 5): "As teacher size increases to 4B and 8B, average teacher accuracy rises to 49.71% and 57.17%, respectively. The corresponding 1.7B students reach only 30.41% and 33.47%."
- Qwen3-1.7B, 4B, and 8B students closely match normalized geometric mixtures of pre-RL and RL distributions across weights 0.8 to 1.2 — 0.9612–0.9829 overlap ratio; 0.0013–0.0034 KL (p. 2): "Across three Qwen3 model sizes and five mixture weights, the distilled students closely fit their respective geometric mixture teachers, with final overlap ratio of 0.9612–0.9829 and KL of 0.0013–0.0034."
- Domain-routed MOPD fits each domain's RL teacher closer than unrouted geometric or arithmetic teacher mixtures across math and code — 0.9759 overlap / 0.0036 KL (MOPD) vs. 0.9173 / 0.0346 (GeoMix) and 0.8910 / 0.0686 (ProbMix) (p. 8): "Across math and code, the average final overlap ratio and KL are 0.9759 and 0.0036 for MOPD, 0.9173 and 0.0346 for GeoMix, and 0.8910 and 0.0686 for ProbMix."

- Boundary (search pipeline): All experiments run for 1 epoch with a single training/data-shuffling seed (42) and no multi-seed variance estimates; models operate in non-thinking mode only; distributional probes use top-k=20 sampling whereas task evals use top-p=0.95 without top-k cutoff; geometric-mixture, ExOPD, and GeoMix training omit the log-normalizer log Z_lambda; Proposition 1 assumes regular patches and bounded projection curvature without empirically bounding B or p_min; and cross-family teachers are untested.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11322v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11322
- Versioned PDF: https://arxiv.org/pdf/2612.11322v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-09.xml` (SHA-256 `d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11322 (captured bytes SHA-256 `dafa47c248bedec8a09824babc7519e6d62953a27f533e4afe8a610535ede84f`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.11322.html` (SHA-256 `46299b7c504efb7f8d541c74d36dcc36f38c772e88d73984b251e24a400b2b56`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 224

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
