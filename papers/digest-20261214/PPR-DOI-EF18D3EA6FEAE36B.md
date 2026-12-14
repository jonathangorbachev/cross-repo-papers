---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EF18D3EA6FEAE36B
title: "Back to Reverse-Time Dynamics: Quantifying Intrinsic Text-Conditioned Jailbreak Sensitivity in Text-to-Image Generative Models"
authors: ["Yuhan Lyu", "Lu Yu", "Shuofeng Liu", "Shijie Zhang", "Guangdong Bai"]
year: 2026
doi: "10.48550/arxiv.2612.18001"
doi_type: arxiv-repository-doi
arxiv: "2612.18001v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18001"
latest_url: "https://arxiv.org/abs/2612.18001"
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
digest_date: 2026-12-14
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1"
datacite_json_sha256: "d54c04698f8a25e841b72f768daeeb499d492248b9a4744e0b7bd6d30b9fd145"
arxiv_abs_html_sha256: "058b3793c6702171b6cfca502e2a4db472af232de9e2f464a3de52832059b723"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Back to Reverse-Time Dynamics: Quantifying Intrinsic Text-Conditioned Jailbreak Sensitivity in Text-to-Image Generative Models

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

- `Digest: December 14`; ledger line 159; section: AI safety and alignment; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Back to Reverse-Time Dynamics: Quantifying Intrinsic Text-Conditioned Jailbreak Sensitivity in Text-to-Image Generative Models** · P2
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): Formulating safeguarded T2I generation as a conditional reverse-time SDE (and flow-matching ODE in Appendix C), the authors define Local Jailbreak Sensitivity (LJS) of a differentiable surrogate risk functional and prove two-sided bounds governed by structural non-degeneracy below and safety-component Lipschitz constants plus a drift amplification factor above. On 120 violence and sexual prompt pairs (SneakyPrompt, SurrogatePrompt, ModX), they report strong positive correlations between average LJS and empirical ASR across guidance scales and safeguard thresholds on Stable Diffusion v1.4 (Pearson r = 0.905 to 0.930), Stable Diffusion v2.1 (r = 0.886 to 0.989), and FLUX.1-dev (r = 0.824 to 0.968), while directional generator responses correlate with LJS along adversarial directions on SD v1.4 (r = 0.767 for violence, r = 0.594 for sexual content). ([full text](https://arxiv.org/pdf/2612.18001v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Matters for diffusion and flow-matching safety theory by linking jailbreak sensitivity to intrinsic reverse-time drift amplification independently of specific attacks, motivating trajectory-regularity defenses rather than purely prompt-level filters. Key boundaries: empirical evidence is purely correlational on 120 violence and sexual prompt pairs with 10 trials per prompt, prompt-level LJS on SD v1.4 (CFG=7.5) fails to significantly predict violence ASR (r = -0.093 to 0.059) and only weakly correlates with sexual ASR (r = 0.230 to 0.325), theoretical bounds assume unverified Lipschitz regularity and differentiability, and pages 13–25 are omitted from the provided excerpt. ([full text](https://arxiv.org/pdf/2612.18001v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Primary empirical evaluation uses 120 violence and sexual prompt pairs from three jailbreak attack methods on Stable Diffusion v1.4. — 120 prompt pairs; 3 attacks on SD v1.4 (p. 3): "Our primary evaluation uses Stable Diffusion v1.4 [RBL+ 22] with 120 prompt pairs covering violence and sexual content, constructed using three representative jailbreak attacks: SneakyPrompt [YHY+ 24], SurrogatePrompt [BZL+ 24], and ModX [LMXB25]."
- Directional generator responses along adversarial perturbations correlate positively with LJS on Stable Diffusion v1.4 for both violence and sexual prompts. — r = 0.767 (violence), r = 0.594 (sexual) (p. 3): "Second, stronger directional generator responses are associated with higher LJS, particularly along adversarial perturbation directions, with Pearson correlations of 0.767 for violence and 0.594 for sexual content on Stable Diffusion v1.4."
- Average LJS correlates strongly with empirical attack success rates across guidance scales and safeguard thresholds on Stable Diffusion v1.4. — r = 0.905 to 0.930 (SD v1.4) (p. 3): "Third, average LJS exhibits strong positive correlations with empirical attack success rates (ASR) across guidance scales and safeguard thresholds with Pearson correlation coefficients ranging from 0.905 to 0.930."
- At the individual-prompt level on SD v1.4 (CFG=7.5), LJS shows no clear linear association with ASR for violence prompts and only a modest positive association for sexual prompts at higher thresholds. — Violence NS (r = -0.093 to 0.059); Sexual r = 0.304*-0.325* (p. 31): "Table 5 shows no clear prompt-level linear association between LJS and ASR for violence prompts, whereas sexual prompts exhibit a positive association, significant at τ = 0.8 and 0.9."

- Boundary (search pipeline): All empirical results are strictly correlational (no causal perturbation of Omega_Drift or safeguard regularity to reduce ASR); directional generator response vs LJS correlations weaken substantially on FLUX.1-dev (e.g., violence adversarial Spearman rho = 0.109 with CI crossing zero); theoretical bounds assume global/local Lipschitz regularity and differentiability of F, H, and R(c) that are not verified for discrete samplers or hard prompt filters; and pages 13–25 (containing main experimental setup details, surrogates F and H, and guidance grid) are omitted from the excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.18001v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.18001
- Versioned PDF: https://arxiv.org/pdf/2612.18001v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-01.xml` (SHA-256 `1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.18001 (captured bytes SHA-256 `d54c04698f8a25e841b72f768daeeb499d492248b9a4744e0b7bd6d30b9fd145`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.18001.html` (SHA-256 `058b3793c6702171b6cfca502e2a4db472af232de9e2f464a3de52832059b723`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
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
