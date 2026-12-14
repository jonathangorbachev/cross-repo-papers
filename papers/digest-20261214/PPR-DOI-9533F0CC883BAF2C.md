---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9533F0CC883BAF2C
title: "Subliminal Learning Through Mechanism Reuse: How Models Can Transmit Hidden Traits In Unrelated Data"
authors: ["Todd Nief", "Harvey Yiyun Fu", "Mark Muchane", "Michael Zhang", "Ari Holtzman"]
year: 2026
doi: "10.48550/arxiv.2606.00831"
doi_type: arxiv-repository-doi
arxiv: "2606.00831v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2606.00831"
latest_url: "https://arxiv.org/abs/2606.00831"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-14
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c"
datacite_json_sha256: "74af6b72ce2015da783a2559ae8b60682ec7a78e62f8d68d8f302f5b20ee736e"
arxiv_abs_html_sha256: "1dee935bcf51f061bb5f8757583689ad4e9f5079771697be312111f76943ab21"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Subliminal Learning Through Mechanism Reuse: How Models Can Transmit Hidden Traits In Unrelated Data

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

- `Digest: December 14`; ledger line 147; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Subliminal Learning Through Mechanism Reuse: How Models Can Transmit Hidden Traits In Unrelated Data** · P1
- `Digest: December 14` status/evidence cell (verbatim): Revision; v3; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): In Qwen2.5-7B-Instruct, patching SwiGLU gates reproduces 59% of teacher-specific argmax digits (reverted 80% by neutral gates) and the top 128 attention-write SVD dimensions recover 85% of digit KL divergence, while in the student, switching from the matched Qwen system prompt to an empty one drops 'wolf' transfer from 79.3±2.1 to 5.9±10.2 and restricting attention writes to the teacher digit subspace (at rank 256) recovers 77% of 'cat' log-odds preference. In a one-layer toy transformer with disjoint task tokens (aside from BOS) and no capacity limits or data correlations, subliminal logit transfer emerges (+1.55 ± 2.57 for CAT, +7.63 ± 4.32 for DOG, +10.57 ± 3.29 for BIRD) via a shared attention-write subspace (1.7×–8.3× enrichment over random), and disappears after varied-arithmetic invariance pretraining of the base model (whereas an invariance-trained student paired with an entangled teacher retains strong transfer). ([full text](https://arxiv.org/pdf/2606.00831v3))
- `Digest: December 14` relevance and boundary cell (verbatim): This matters for AI safety and mechanistic interpretability because it isolates a concrete pathway—shared prompt-token gating via early FFNs into a reused attention-write subspace and SwiGLU gates—by which training on filtered, seemingly innocuous digits shifts model traits without explicit data correlations, capacity bottlenecks, or regularization. Sharp boundaries remain: subliminal transfer is brittle across architectures (strong in Qwen2.5-7B-Instruct and Gemma 3-4B-it, nearly absent in Llama-3.1-8B-Instruct), the authors explicitly establish mechanism reuse as sufficient rather than necessary and do not test cross-model transfer or non-digit domains, and Table 1 hyperparameter sweeps select rank and learning rate on one training seed before reporting three training seeds (six generation seeds elsewhere). ([full text](https://arxiv.org/pdf/2606.00831v3))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Top 128 SVD dimensions of per-layer attention-write differences recover most of the teacher's digit distribution shift — 85% KL divergence, 67% altered argmax predictions (p. 4): "We find that the top 128 dimensions recover 85% of the KL divergence over digits and 67% of the altered argmax predictions"
- Restricting the student's attention-write difference to the teacher-derived digit subspace recovers most of the subliminal preference — 77% of intact student log-odds preference for cat (p. 7): "restricting the student’s attention-write difference to the teacher-derived digit subspace recovers 77% of the intact student’s log odds preference for cat."
- Removing the arithmetic-subspace projection of prompt-induced attention writes in the toy model restores the neutral digit distribution, while patching semantic attention writes reproduces the numerical shift — 99.2%, 97.6%, and 95.8% recovery across seeds; 100% reproduction from attention write (p. 36): "This intervention recovers 99.2%, 97.6%, and 95.8% of the neutral digit distribution across seeds. Conversely, patching the semantic-prompt attention write into a neutral run reproduces 100% of the numerical effect."
- Toy transformer exhibits subliminal target logit transfer on NEUTRAL probes when trained on digits from semantically prompted teachers — +1.55 ± 2.57 (CAT), +7.63 ± 4.32 (DOG), +10.57 ± 3.29 (BIRD) (p. 36): "The changes in the target answer logit are +1.55 ± 2.57 for CAT, +7.63 ± 4.32 for DOG, and +10.57 ± 3.29 for BIRD; thus, transfer is reliable for some, but not all, entity tokens."

- Boundary (search pipeline): Middle sections and several appendices (e.g., §A, §B.1–B.16) are omitted in the provided text excerpt; Table 1 selects rank and learning rate on a single training seed before reporting 3 training seeds; and subliminal transfer fails on Llama-3.1-8B-Instruct and varies substantially across entity tokens even in the toy model.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2606.00831v3` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2606.00831
- Versioned PDF: https://arxiv.org/pdf/2606.00831v3
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-00.xml` (SHA-256 `4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.00831 (captured bytes SHA-256 `74af6b72ce2015da783a2559ae8b60682ec7a78e62f8d68d8f302f5b20ee736e`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2606.00831.html` (SHA-256 `1dee935bcf51f061bb5f8757583689ad4e9f5079771697be312111f76943ab21`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 147

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
