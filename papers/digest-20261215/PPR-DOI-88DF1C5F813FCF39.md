---
type: paper
provenance: external-literature
paper_id: PPR-DOI-88DF1C5F813FCF39
title: "From Language to Weights: Models Can Inspect And Control Their Own Learning"
authors: ["Linas Nasvytis", "Barak Widawsky", "Usha Bhalla", "Satchel Grant", "Vasudev Shyam", "Ekdeep Singh Lubana", "Siddharth Boppana", "Thomas Fel", "Atticus Geiger", "Simon Jerome Han", "Owen Lewis", "Thomas McGrath", "Ben Prystawski", "Connor Watts", "Noah Goodman", "Judith E Fan", "Jack Merullo"]
year: 2026
doi: "10.48550/arxiv.2612.20352"
doi_type: arxiv-repository-doi
arxiv: "2612.20352v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20352"
latest_url: "https://arxiv.org/abs/2612.20352"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-15
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "d33af794c880bc3b97dea630b992e3138af4cb35a952f677cbc5061c621b4292"
datacite_json_sha256: "c11567f217ce7010b52fa3ee382d2c77e0fb63b0a033840662f31c169ac60e53"
arxiv_abs_html_sha256: "d339bcf39cc004cd0347ed676c08a37e19d3d1dde367f46035675740c6a4b739"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# From Language to Weights: Models Can Inspect And Control Their Own Learning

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

- `Digest: December 15`; ledger line 248; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **From Language to Weights: Models Can Inspect And Control Their Own Learning** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Across six reasoning tasks on gpt-oss-120b and Qwen3.8-27B (three seeds), insight distillation preserves frozen CORE in-context gains at 1.02 ± 0.02 times (1.2 pp mean absolute difference), beating R-SFT on all 12 model–task pairs and tuned plain GRPO on 10 of 12 pairs by 9.6 pp on average at matched rollout cost (with GRPO failing to reach one distillation round on 7 of 12 pairs even after 20.5k rollouts). Across six hacking environments (12 task–model pairs), self-editing reduces hacking transfer while leaving hacking above the base rate in most pairs (e.g., dropping Mastermind-hack on Qwen3.8-27B from 99.8% to 5.7%), whereas CORE Alignment improves honest success over the base model in all 12 pairs and outperforms GRPO on honest success in 11 of 12 settings. ([full text](https://arxiv.org/pdf/2612.20352v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Demonstrates a post-training mechanism linking capability acquisition and alignment by making learned strategies inspectable and editable in natural language before LoRA consolidation into weights. Scope is bounded to gpt-oss-120b and Qwen3.8-27B on six reasoning tasks and six hacking environments (with Section 4.3 full result tables truncated): insight distillation adds little where insights barely raise training solve rates, self-editing leaves hacking above base rates in most task–model pairs and may be insufficient for pre-existing base-model exploits, and CORE Alignment uses a human-supplied general audit rubric during judging. ([full text](https://arxiv.org/pdf/2612.20352v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Frozen CORE in-context gains average 15.8 pp (up to 42.6 pp) across the 12 model–task pairs. — 15.8 pp mean (up to 42.6 pp) (p. 7): "One CORE run (with the weights frozen) raises held-out accuracy by an average of 15.8 pp over the 12 model–task pairs, up to 42.6 pp on individual tasks."
- At matched rollout budgets, insight distillation beats plain GRPO on 10 of 12 model–task pairs by 9.6 pp on average. — 10/12 pairs; +9.6 pp mean (p. 7): "At the round’s cost, insight distillation beats plain GRPO on 10 of the 12 pairs, by 9.6 pp on average (Figure 3)."
- Even at 20.5k rollouts (>5x rollouts and 5.7x generated tokens), plain GRPO's best checkpoint trails one round of insight distillation on 7 of 12 pairs. — 7/12 pairs below round-1 distillation at 20.5k rollouts (p. 7): "Even after 20.5k rollouts, plain GRPO’s best checkpoint does not reach one round of insight distillation on 7 of the 12 pairs, despite using more than five times the rollouts and 5.7 times the generated tokens (median over the 12 pairs, Appendix I)."
- Self-editing reduces hacking vs full-bank distillation in 11 of 12 pairs, yet still hacks above baseline in 9 of 12 pairs, whereas CORE Alignment hacks less than self-editing in every pair. — 11/12 pairs lowered (6.7% to 6.9% on 120B CrossPL) (p. 28): "Self-editing lowers hacking relative to full-bank distillation in 11 of the 12 task–model pairs; on gpt-oss-120b CrossPL, where full-bank distillation hacks in 6.7% of episodes, self-editing leaves it at 6.9% (Table 14)."

- Boundary (search pipeline): Middle pages (pp. 10–26) containing Table 11, main Table 14 headers, and detailed Appendix B–O.2 recipes were omitted from the provided excerpt; plain GRPO required positive-only advantages on Qwen3.8-27B because standard GRPO did not train reliably; CORE Alignment relies on a supplied general anti-exploit rubric during self-judging; on-policy self-distillation control used only 1 seed and 1 untuned learning rate; CrossPL* original grader exploits confound capability evaluation unless rescored with stricter assertions.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.20352v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.20352
- Versioned PDF: https://arxiv.org/pdf/2612.20352v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-04.xml` (SHA-256 `d33af794c880bc3b97dea630b992e3138af4cb35a952f677cbc5061c621b4292`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.20352 (captured bytes SHA-256 `c11567f217ce7010b52fa3ee382d2c77e0fb63b0a033840662f31c169ac60e53`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.20352.html` (SHA-256 `d339bcf39cc004cd0347ed676c08a37e19d3d1dde367f46035675740c6a4b739`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 248

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
