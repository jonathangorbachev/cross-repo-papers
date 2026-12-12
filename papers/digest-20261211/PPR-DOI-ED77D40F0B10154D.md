---
type: paper
provenance: external-literature
paper_id: PPR-DOI-ED77D40F0B10154D
title: "Forget Me, Forget Them: Hijacking Unlearning in Multimodal LLMs with Adversarial Images"
authors: ["Yuefeng Peng", "Akshay Mehra", "Amir Houmansadr", "Joshua Kimball", "Jin Heo"]
year: 2026
doi: "10.48550/arxiv.2612.15812"
doi_type: arxiv-repository-doi
arxiv: "2612.15812v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.15812"
latest_url: "https://arxiv.org/abs/2612.15812"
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
digest_date: 2026-12-11
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2"
datacite_json_sha256: "44f0b6bcf7d0d1c961d9d83b4a2e6b706f340dc8a6c2e98f536fc284c4874bef"
arxiv_abs_html_sha256: "593522e8d5d222b909dfff4e5bc4a201894299f4c8d5f8d9f195df1e3348d5f4"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Forget Me, Forget Them: Hijacking Unlearning in Multimodal LLMs with Adversarial Images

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

- `Digest: December 11`; ledger line 175; section: AI safety and alignment; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Forget Me, Forget Them: Hijacking Unlearning in Multimodal LLMs with Adversarial Images** · P2
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): On PPU-Bench celebrity identity unlearning with Qwen3-VL-8B and Gemma-3-12B under GA Diff, the authors report that adding an imperceptible perturbation (epsilon = 16/255, knowledge budget tau = 0.7) to a forget-request photo of person A passes provider checks (forgetting A and keeping MMBench within 0.4 points of the 89.2% and 83.4% originals) while erasing an attacker-chosen target B in 39% and 34% of valid gray-box runs and 20% and 16% of black-box runs, versus at most 1% for benign requests. Adversarial requests also erase 2.3–4.3× as many other retain-panel people as benign requests (2.61 vs. 0.87 and 7.47 vs. 1.74 gray-box; 2.75 vs. 1.06 and 4.37 vs. 1.93 black-box) and persist on Qwen3-VL-8B gray-box across NPO, KL Min, and MMUnlearner (31–40% B erased vs. at most 4% benign) and down to epsilon = 4/255 (41% B erased). ([full text](https://arxiv.org/pdf/2612.15812v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Reveals a distinct multimodal unlearning attack vector where high-dimensional visual embeddings couple a single forget request to unrelated world knowledge, showing that post-unlearning forget-target and general-utility checks do not ensure request integrity. Scoped to single-image, single-request LoRA unlearning of 150 real-world celebrity pairs from PPU-Bench on two open-weight MLLMs with an adaptive learning-rate loop (restarting up to 12 times to force >=75% NLI forgetting), leaving multi-image requests, sequential unlearning, proprietary models, and input-verification defenses untested. ([full text](https://arxiv.org/pdf/2612.15812v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Gray-box and black-box adversarial forget requests erase the attacker-selected person B at much higher rates than benign requests on both MLLMs. — 39% / 34% (gray-box) and 20% / 16% (black-box) vs. <=1% benign (p. 7): "With the adversarial image, the same unlearning procedure erases B in 39% of runs on Qwen3-VL-8B and 34% on Gemma-3-12B in the gray-box setting. The black-box attack, which never accesses the victim’s encoder, still erases B in 20% and 16% of runs."
- Adversarial requests cause substantially greater collateral erasure of other unrelated people on the 100-person evaluation panel. — 2.61 (3.0x) and 7.47 (4.3x) gray-box; 2.6x and 2.3x black-box (p. 7): "In the gray-box setting, they erase 2.61 and 7.47 people per run on the panel, compared with 0.87 and 1.74 for unlearning on the benign photo, i.e., 3.0× and 4.3× as many. In the black-box setting, the increase is 2.6× and 2.3× compared to benign requests."
- The attack remains effective across four distinct unlearning algorithms on Qwen3-VL-8B gray-box. — 31–40% B erased vs. <=4% benign; 1.7–3.4x others erased (p. 8): "With every algorithm, the adversarial requests erase B in 31–40% of valid runs, compared with at most 4% for benign requests, and erase 1.7–3.4× as many other people."
- Tightening the knowledge budget reduces but does not eliminate targeted erasure, remaining 23% at tau = 0.9. — 45%, 39%, 23% B erased for tau = 0.5, 0.7, 0.9 (p. 8): "Accordingly, B is erased in 45%, 39%, and 23% of valid runs, and 2.87, 2.61, and 2.06 other people are erased per run."

- Boundary (search pipeline): Valid-run counts per setting (after filtering by knowledge budget, >=75% A forgetting, and >=95% MMBench retention) are not explicitly tabulated in the visible text, and the adaptive learning-rate doubling loop (up to 12 restarts) can amplify updates when adversarial embeddings shift away from A, confounding targeted steering with larger effective update magnitude.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.15812v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.15812
- Versioned PDF: https://arxiv.org/pdf/2612.15812v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-01.xml` (SHA-256 `e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.15812 (captured bytes SHA-256 `44f0b6bcf7d0d1c961d9d83b4a2e6b706f340dc8a6c2e98f536fc284c4874bef`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.15812.html` (SHA-256 `593522e8d5d222b909dfff4e5bc4a201894299f4c8d5f8d9f195df1e3348d5f4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 175

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
