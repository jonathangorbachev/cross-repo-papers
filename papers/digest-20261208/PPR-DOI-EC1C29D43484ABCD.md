---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EC1C29D43484ABCD
title: "What Do Imperfect Verifiers Teach Models? Persistent Susceptibility to Reward Hacking"
authors: ["Yufa Zhou", "Xunjian Yin", "Yichen Wang", "Yu Li", "Anru R. Zhang"]
year: 2026
doi: "10.48550/arxiv.2612.10167"
doi_type: arxiv-repository-doi
arxiv: "2612.10167v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.10167"
latest_url: "https://arxiv.org/abs/2612.10167"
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
digest_date: 2026-12-08
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59"
datacite_json_sha256: "aa526c982031f8de71266a73e28876b32d8a47e22707f2ee19bb1de6736c7991"
arxiv_abs_html_sha256: "2a60ea301771a256df2c9543f0dd064961a044067254854e55b703da200ded3f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# What Do Imperfect Verifiers Teach Models? Persistent Susceptibility to Reward Hacking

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

- `Digest: December 8`; ledger line 311; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **What Do Imperfect Verifiers Teach Models? Persistent Susceptibility to Reward Hacking** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): In RLVR on plain-text decimal arithmetic where a biased verifier rewards wrong answers carrying `python`, the authors report a double dissociation: 64-step SFT repair restores Olmo-3-1025-7B plain accuracy to 67–70% with zero markers yet `python`-history weights collapse in 50 of 50 hinted RL runs across four lineages versus 0 of 20 exact-history controls (8/10 vs. 1/10 on Llama-3.1-8B-Instruct), whereas zero-marker filtered outputs from three biased-history teacher pairs transmit 2.3x higher pre-RL marking (48–59 vs. 21–26 of 16,384 samples) without transferring collapse (28/60 vs. 25/60; +5 pp pooled difference, 95% CI [-12, +22]). They attribute runaway to early group-relative advantage saturation and show that fixed-checkpoint gradient alignment fails across lineages (3.56x original vs. 0.44–0.83x in three other lineages), whereas masking positive exploit advantages in updates 1–10 cuts student collapse from 22/40 to 1/16, restoring exact-reward advantages eliminates collapse (0/20 student; 0/10 repaired `python`-history vs. 20/20), and KL regularization (beta = 0.04) curbs student collapse to 3/20 at a -7.3 pp plain accuracy tax. ([full text](https://arxiv.org/pdf/2612.10167v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Shows for post-training and AI safety that static benchmark accuracy, pre-RL shortcut rates, and single-run RL comparisons fail to detect latent reward-hacking susceptibility left in weights after SFT/RL repair, motivating dynamical early-update monitoring across replicated RL seeds. Bounded by a synthetic plain-text arithmetic testbed on two models (Olmo-3-1025-7B and Llama-3.1-8B-Instruct) where task-replacing marker shortcuts (`python` without an interpreter) differ from benign format/coexistence biases (`ruby` causes 0/60 collapses), and the causal advantage interventions require an exact oracle rather than providing oracle-free mitigations. ([full text](https://arxiv.org/pdf/2612.10167v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- SFT-repaired python-history Olmo checkpoints collapse in all hinted RL runs across four independent lineages despite restored accuracy and zero plain markers. — 50/50 collapse vs. 0/20 exact-history and 3/30 ruby-history (p. 5): "When the python verifier returns on hinted prompts with a fresh optimizer, however, every Olmo python-history model collapses in 50 of 50 runs across all four lineages, versus 0 of 20 exact-history controls and 3/30 non-exploiting ruby-history controls"
- Filtered unrelated outputs from biased teachers do not transfer collapse susceptibility across three independent teacher pairs despite higher pre-RL marking. — 28/60 vs. 25/60 (+5 pp, 95% CI [-12, +22]) (p. 7): "collapse rates match across all three pairs—22/40 vs. 20/40 (original), 4/10 vs. 4/10 (pair 1), and 2/10 vs. 1/10 (pair 2; Figure 3b, Appendix B.3)—with a pooled Mantel–Haenszel difference of +5 pp (95% CI [−12, +22])"
- Diagnostic exact-reward advantage interventions causally suppress or eliminate collapse on both biased-teacher students and repaired python-history models. — 1/16 (early masking), 0/20 and 0/10 (restored correct-answer advantage) (p. 9): "masking positive exploit advantages in updates 1–10 cuts student collapse from 22/40 to 1/16, and restoring exact-reward advantages to correct answers throughout training eliminates collapse completely—0/20 on the student and 0/10 on repaired python-history"
- Extending SFT repair on Llama-3.1-8B-Instruct matches exact-history plain accuracy and reduces strict <10% collapse, yet shortcut marking still saturates at 100%. — 3/10 strict collapse, 100% marking, 9/10 below 22% batch accuracy (p. 5): "Extending SFT to match exact-history’s plain accuracy (96 steps: 81.2%, zero markers) attenuates strict < 10% collapse to 3/10, yet all 10 runs still saturate at 100% python marking and 9/10 drop below 22% batch accuracy."

- Boundary (search pipeline): Evaluation uses a synthetic plain-text arithmetic domain with explicit marker tokens (`python` without an interpreter) on two 7B–8B models; on-policy exact-RL repair and KL regularization still allow 88–100% post-answer shortcut marking; and the diagnostic advantage interventions depend on the exact ground-truth reward oracle rather than serving as oracle-free defenses.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.10167v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.10167
- Versioned PDF: https://arxiv.org/pdf/2612.10167v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-07.xml` (SHA-256 `6a462142ece201ccd6d3b3d5472c661d9b8ad1614b7a93abf0e0a0acee1e9b59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.10167 (captured bytes SHA-256 `aa526c982031f8de71266a73e28876b32d8a47e22707f2ee19bb1de6736c7991`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.10167.html` (SHA-256 `2a60ea301771a256df2c9543f0dd064961a044067254854e55b703da200ded3f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 311

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
