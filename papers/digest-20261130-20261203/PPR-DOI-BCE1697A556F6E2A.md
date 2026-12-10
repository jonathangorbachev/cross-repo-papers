---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BCE1697A556F6E2A
title: "What Survives the Reset: Induction Circuits in Natural-Language Pre-Pretraining"
authors: ["Elisabeth Fittschen", "Craig Messner", "Leshem Choshen", "Tom Lippincott"]
year: 2026
doi: "10.48550/arxiv.2611.35333"
doi_type: arxiv-repository-doi
arxiv: "2611.35333v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.35333"
latest_url: "https://arxiv.org/abs/2611.35333"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e"
datacite_json_sha256: "056c3cd2e4a9ecddf19aff9160fae4894f7af0fa1db1bfa5c7d8e66dbf142827"
arxiv_abs_html_sha256: "01868af9dafbb6da88b4bb353329fc0e40ce5886cc1ce01a2904ed5dd61fc14f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# What Survives the Reset: Induction Circuits in Natural-Language Pre-Pretraining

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

- `Digest: November 30–December 3`; ledger line 305; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **What Survives the Reset: Induction Circuits in Natural-Language Pre-Pretraining** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): In 127M-parameter Llama models across 3 seeds with embeddings, LM head, and 16k BPE tokenizers reset between stages, the authors find that the best English, German, Turkish, and POS stage-A donors (1M–100M words) cut stage-B FineWeb dev perplexity after 10M words by 45%, 35%, 37%, and 20% versus 11% for Shuffle-Dyck, but this lead decays so that by 300M stage-B words the 100M-word Shuffle-Dyck donor outperforms the 100M-word English donor (32.2 vs. 32.9 perplexity, p = 0.01 paired over seeds; baseline 33.2). Causal interventions at 30M stage-B words show this early English gain is carried by a transferred induction circuit: grafting layer 0 plus 2 previous-token and 4 induction heads recovers 79% of the gain (vs. 37% for layer 0 plus 6 random heads), re-drawing them leaves 6%, and a hand-built synthetic circuit recovers 102% (70.5 vs. 70.9 donor and 88.4 baseline median perplexity). ([full text](https://arxiv.org/pdf/2611.35333v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Proves causally via grafting, knockout, and synthetic circuit installation that early pre-pretraining gains can arise from a transient, vocabulary-free induction circuit rather than linguistic knowledge, showing why single-horizon benchmarks misrank stage-A priors. Scope is bounded to 127M-parameter RoPE Llama models on English FineWeb evaluated solely by dev perplexity across 3 seeds, with stage-B learning rates tuned for the random baseline, causal interventions tested only at 30M stage-B words (grafting all of layer 0, about 9.7M parameters), and 300M-word runs limited to English and Shuffle-Dyck donors. ([full text](https://arxiv.org/pdf/2611.35333v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Natural-language and POS donors yield large perplexity reductions early in stage B compared to Shuffle-Dyck — 45%, 35%, 37%, 20% vs. 11% perplexity reduction at 10M stage-B words (p. 4): "After 10M words of stage B, the best English, German and Turkish donors lower perplexity by 45%, 35% and 37%, against 20% for POS and 11% for Shuffle-Dyck."
- Grafting and re-drawing layer 0 plus the 2 previous-token and 4 induction heads establish causal sufficiency and necessity of the induction circuit at 30M stage-B words — 79% recovered by graft; 6% remaining after re-draw (p. 6): "Grafting layer 0 with the two previous-token and four induction heads recovers 79% of the gain. Re-drawing the same components in the donor leaves 6%, so the rest of the body carries almost none of the head start on its own."
- A hand-built synthetic induction circuit using no donor weights matches the full English donor at 30M stage-B words — 70.5 vs. 70.9 donor and 88.4 baseline (102% of gain) (p. 7): "After 30M words of stage B, the synthetic model reaches a dev perplexity of 70.5, against 70.9 for the full donor and 88.4 without a donor (medians over three seeds): 102% of the donor’s gain, with every seed within the donor’s seed spread."
- At 300M stage-B words, the 100M-word Shuffle-Dyck donor outperforms the 100M-word English donor and maintains a 3% margin over the baseline — 32.2 vs. 32.9 (p = 0.01), baseline 33.2 (p. 10): "At 300M words of Stage B data the 100M-word Shuffle Dyck donor reaches a lower perplexity than the 100M-word English donor (32.2 vs 32.9, better in every seed, p = 0.01, paired over seeds)"

- Boundary (search pipeline): Stage-A compute is added on top of stage-B rather than compared on an equal total-token or FLOPs budget against spending stage-A compute directly on stage-B English data (e.g., 100M stage-A + 30M stage-B vs. 130M stage-B). Under-trained 1M-word natural-language donors actually degrade stage-B perplexity by 24% to 51% at 10M–30M words and 6% to 13% at 100M words for reasons left unexplained, and the 300M-word horizon reversal is shown with only 3 seeds and without isolating what Shuffle-Dyck transfers.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.35333v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.35333
- Versioned PDF: https://arxiv.org/pdf/2611.35333v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-07.xml` (SHA-256 `ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.35333 (captured bytes SHA-256 `056c3cd2e4a9ecddf19aff9160fae4894f7af0fa1db1bfa5c7d8e66dbf142827`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.35333.html` (SHA-256 `01868af9dafbb6da88b4bb353329fc0e40ce5886cc1ce01a2904ed5dd61fc14f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 305

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
