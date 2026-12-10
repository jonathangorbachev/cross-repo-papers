---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1CDC229C4B9BC841
title: "Imitation Imports a Teacher's Mistakes; Selection Entrenches the Student's Own"
authors: ["Liang Yue", "Lekai Chen", "Alvaro Velasquez", "Eric A. Vance", "Ashutosh Trivedi"]
year: 2026
doi: "10.48550/arxiv.2612.11691"
doi_type: arxiv-repository-doi
arxiv: "2612.11691v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11691"
latest_url: "https://arxiv.org/abs/2612.11691"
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
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446"
datacite_json_sha256: "8b3a79a8d647090aea595e064c9bd6067f364b900d22a4d13c3f24745ce3bdba"
arxiv_abs_html_sha256: "741861361868f6f6e5b4d8842269e8afb274a969e58bcb327aadcb3792e13881"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Imitation Imports a Teacher's Mistakes; Selection Entrenches the Student's Own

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

- `Digest: December 8`; ledger line 209; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Imitation Imports a Teacher's Mistakes; Selection Entrenches the Student's Own** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): In randomized twin experiments across GSM8K, MATH, and KodCode with LoRA-tuned students (Qwen2.5, Phi-4-mini), distillation imports alien mistakes absent in 16 untrained tries (+3.7, +4.0, and +3.7 points transfer to new problems), whereas selection transfers near zero until sampled (-0.5, +0.7, and +0.6 after one rejection-sampling round; +27.4 on sampled vs. -1.1 on unsampled alien code labels after 150 high-rate RL steps). Under selection on GSM8K, reachable mistakes transfer (+7.6 after one rejection-sampling round; +17.3 after 450 high-rate RL steps) because wrong labels block the -7.8 to -14.1 point repair from mostly correct files while test accuracy rises (+3.0 and +3.4 points over 900 RL steps), and auditing 10% of a file's problems starting with partial-agreement labels removes 79% of extra kept wrong labels (vs. 21% after one rejection-sampling round and 24% after 450 RL steps for disagreement-first) and cuts +5.0 points more transfer after 450 RL steps. ([full text](https://arxiv.org/pdf/2612.11691v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Provides a unifying gradient-weight framework and randomized tracer control showing why distillation propagates unseen reasoning errors while RLVR and rejection sampling silently entrench shared mistakes—reversing standard disagreement-first data auditing for selection pipelines. Sharp boundaries: most experiments use weak teachers with LoRA on procedural math and code tasks (closed-book facts cannot transfer to new questions), Proposition 1 assumes all-or-nothing rewards (partial credit breaks the zero-update guarantee at the test level), stronger-teacher distillation into weak models did not transfer alien mistakes to new GSM8K problems (-1.9 points on 212 items), and multi-seed replication is limited (two seeds shown for the 900-step GSM8K RL curve). ([full text](https://arxiv.org/pdf/2612.11691v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Rejection sampling transfers reachable mistakes to new GSM8K problems across all 8 student-teacher pairs while leaving alien mistakes near zero — +7.6 points (1 round); +11.2 points (3 rounds) (p. 4): "After one round of rejection sampling, a reachable mistake is +7.6 points more frequent on new problems when its label was in the file, and +11.2 points after three rounds; the effect is positive in every one of the 8 student–teacher pairs (Figure 1 and Table 1)."
- Distillation imports teacher alien mistakes to new problems at high rates — 3.8% untrained vs. 32.2% distilled (+3.7 points exposed minus unexposed) (p. 5): "The untrained student gives the teacher’s alien mistakes on 3.8% of new problems; after distillation it gives them on 32.2% where the file carried the wrong label."
- Auditing partial-agreement labels removes far more kept wrong labels under selection than disagreement-first auditing — 79% vs. 21% (RS 1) and 24% (RL 450) (p. 6): "On training problems, the reachable-first audit removes 79% of the extra wrong labels kept after one round of rejection sampling (against 21% for disagreement-first) and 79% after 450 RL steps (against 24%)"
- Logged RL code rollouts confirm the exact sampling gate on alien labels — +27.4 points (sampled) vs. -1.1 points (unsampled) (p. 6): "Over 150 RL steps, rollouts produced 8.8% of the alien labels. Those labels rise on their own problem and carry +27.4 points to new functions, while the alien labels that no rollout produced do not move on either (Figure 7b)."

- Boundary (search pipeline): Primary tracer setup uses weaker teachers than students to obtain dense mistake coverage across agreement levels, most training runs use LoRA rather than full fine-tuning, RL curves rely heavily on a high-learning-rate KL-free setting with limited multi-seed replication (two seeds on the 900-step GSM8K curve), and code sibling evaluation excludes items where the teacher ignored the code edit.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11691v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11691
- Versioned PDF: https://arxiv.org/pdf/2612.11691v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-09.xml` (SHA-256 `d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11691 (captured bytes SHA-256 `8b3a79a8d647090aea595e064c9bd6067f364b900d22a4d13c3f24745ce3bdba`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.11691.html` (SHA-256 `741861361868f6f6e5b4d8842269e8afb274a969e58bcb327aadcb3792e13881`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 209

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
