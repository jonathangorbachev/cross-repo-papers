---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1C8B2F91BAF462CE
title: "Learning Controllable Trade-offs in Language Models"
authors: ["Xuecheng Liu", "Xinyi Yang", "Stefano Viel", "Daman Arora", "Fahim Tajwar", "Andrea Zanette"]
year: 2026
doi: "10.48550/arxiv.2612.17821"
doi_type: arxiv-repository-doi
arxiv: "2612.17821v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17821"
latest_url: "https://arxiv.org/abs/2612.17821"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-14
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1"
datacite_json_sha256: "49acca2490d2f6995b51f8b62601f7ef88990129be5e5bcf54b40087070c11c2"
arxiv_abs_html_sha256: "21be0b063e3bd30c0119f61c079e5f5d36cf2661847d5d9dce4b8519627bf4af"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Learning Controllable Trade-offs in Language Models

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

- `Digest: December 14`; ledger line 119; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Learning Controllable Trade-offs in Language Models** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): The authors report that PowerRL (r = 0.5) achieves the largest Pareto hypervolume across all seven application benchmarks in a single preference-conditioned RL stage, outperforming GDPO on every task as well as task-specific baselines: on AIME 2025 (DeepSeek-R1-Distill-Qwen-1.5B) at the middle weight (λlength = 0.4), PowerRL reaches 29.0% accuracy with 3,300 tokens per response versus 26.0% with 4,900 for ORBIT, while GDPO collapses to a single token within 130 steps. On PDB-Wild (Qwen3.5-9B), PowerRL attains a hypervolume of 0.131 [0.109, 0.155] versus 0.094 [0.077, 0.115] for GDPO and 0.107 [0.089, 0.130] for PreciseCoder; on search (Qwen3.5-4B), it reaches 44.1% EM with 1.21 searches on HotpotQA (vs. 41.4% with 1.37 for AnySearch) and 23.8% with 1.46 searches on MuSiQue (vs. 20.4% with 1.62), while on GSM8K (Qwen3-0.6B-Base, five seeds) equal-weight joint success averages 66% (one percentage point SD) versus 52% and 51% (22 points SD) for RLOO and GDPO. ([full text](https://arxiv.org/pdf/2612.17821v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Directly relevant to multi-objective RLVR post-training: it explains via implicit marginal utilities why linear-reward RL (RLOO, GRPO) neglects lagging objectives and why per-objective group normalization (GDPO) has unstable balances when p1 + p2 > 1, offering a drop-in advantage modification for both binary and continuous rewards. Sharp boundaries: only GSM8K is run across five seeds while the three main applications appear to evaluate single runs with fixed r = 0.5, PreciseCoder and AnySearch are re-trained under modified hyperparameters (such as removing KL penalties), and middle appendix pages containing proofs and GSM8K/reasoning-effort tables were omitted from the inspected text. ([full text](https://arxiv.org/pdf/2612.17821v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- GSM8K equal-weight joint correctness-and-brevity success across 5 seeds for PowerRL vs. RLOO and GDPO — 66% (SD 1 pp) vs. 52% and 51% (SD 22 pp) (p. 8): "Across five seeds, joint success averages 66% with a standard deviation of one percentage point. RLOO and GDPO average 52% and 51%, each with a standard deviation of 22 points"
- AIME 2025 accuracy and mean output tokens at λlength = 0.4 for single-stage PowerRL vs. multi-stage ORBIT Mid mode — 29.0% at 3,300 tokens vs. 26.0% at 4,900 tokens (p. 9): "At the middle weight (λlength = 0.4), PowerRL reaches 29.0% accuracy with 3,300 tokens per response, versus 26.0% with 4,900 for ORBIT (Table 10)."
- PDB-Wild pass rate and edit precision at PowerRL's lowest precision weight vs. all GDPO and PreciseCoder settings — 29.3% pass rate, 39.9% edit precision (p. 10): "Even at its lowest precision weight, PowerRL passes 29.3% of tasks with 39.9% edit precision. Both values exceed those of every tested GDPO and PreciseCoder setting (Figure 8, right)."
- Search-agent EM and mean searches per question vs. AnySearch on HotpotQA and MuSiQue — 44.1% EM / 1.21 searches (HotpotQA); 23.8% EM / 1.46 searches (MuSiQue) (p. 11): "On HotpotQA, PowerRL reaches 44.1% with 1.21 searches on average, compared with AnySearch’s 41.4% with 1.37. On MuSiQue, PowerRL reaches 23.8% with 1.46 searches, compared with 20.4% with 1.62."

- Boundary (search pipeline): Only GSM8K reports 5-seed variance, while the three main post-training applications appear to report single training runs at fixed r = 0.5; PreciseCoder and AnySearch are adapted into the shared RL loop with modified hyperparameters (including removing KL penalties), GDPO suffers total length/search collapse under the tested recipes, and middle appendix tables (Appendices A–D) were omitted from the inspected text.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17821v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17821
- Versioned PDF: https://arxiv.org/pdf/2612.17821v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-01.xml` (SHA-256 `1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17821 (captured bytes SHA-256 `49acca2490d2f6995b51f8b62601f7ef88990129be5e5bcf54b40087070c11c2`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.17821.html` (SHA-256 `21be0b063e3bd30c0119f61c079e5f5d36cf2661847d5d9dce4b8519627bf4af`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 119

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
