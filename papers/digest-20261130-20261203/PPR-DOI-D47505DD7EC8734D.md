---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D47505DD7EC8734D
title: "Is Evolution Worth Its Tokens? A Token-Fair Study of LLM Program Search"
authors: ["Wujiang Xu", "Jiaojiao Han", "Minghao Guo", "Haolong Jia", "Zhuoran Yin", "Mingyu Jin", "Julian McAuley", "Dimitris N. Metaxas"]
year: 2026
doi: "10.48550/arxiv.2611.40326"
doi_type: arxiv-repository-doi
arxiv: "2611.40326v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.40326"
latest_url: "https://arxiv.org/abs/2611.40326"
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
digest_date: 2026-12-03
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "de93e5c8823518e8a6a0592a2f880574f4617481ad6d6a425821c9872b8e3ccb"
datacite_json_sha256: "c721350d37a7c75bf1a8eeb2868aad3a638803eaa5b2d4e82d963bf8a8a7a187"
arxiv_abs_html_sha256: "c75e411d93ee625bb596c1034301ad74aea55f779f2d55d8937b952f73ca9a39"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Is Evolution Worth Its Tokens? A Token-Fair Study of LLM Program Search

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

- `Digest: November 30–December 3`; ledger line 553; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Is Evolution Worth Its Tokens? A Token-Fair Study of LLM Program Search** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): In a pre-registered batch on 40 ALE-Bench problems with Claude Sonnet 4.6 at 600k tokens per problem (3 runs per search) using the official five public cases and scoring rules, FlashEvolve (1542 ±88) and independent refinement (1560 ±22) score 140 and 158 points above the ShinkaEvolve 0.0.7 port (1402 ±72) and 116 and 133 points above best-of-N (1426 ±13), while at 50 public cases under the authors' judge both score 194 and 207 points above the OpenEvolve 0.4.1 port (1411 ±36). Pooled over CO-Bench (36 problems), 10 post-cutoff contests, and 50-case ALE-Bench (84 problems), FlashEvolve leads the ShinkaEvolve port by 0.75 within-problem SDs [0.57, 0.98] and best-of-N by 0.65 [0.31, 0.95], whereas FlashEvolve's added rules (reusing the best program, patience stopping, restarts, notes) show no separated gain over plain independent refinement (-18 points at 5 cases, p = 0.70) and the ShinkaEvolve port still trails FlashEvolve's 600k score by 108 points even at 1.2M tokens. ([full text](https://arxiv.org/pdf/2611.40326v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Establishes for inference-time search and evolutionary coding agents that accounting for every prompt, reasoning, and auxiliary token raises archive-based evolution's token price per tested program (26–27 vs. 41–54 tested programs at 600k tokens in the 50-case ALE-Bench fourth and fifth batches), making plain independent multi-turn refinement the primary driver of performance. Sharp boundaries: FlashEvolve's individual-benchmark lead over best-of-N is separated only on ALE-Bench and rests heavily on 10 development problems under 5-case official rules (though pooled leads are separated), archive comparisons rely on the authors' ports (with ShinkaEvolve tested at defaults in batches four and five and with meta-recommendation and novelty calls in earlier batches), and 3 runs per search resolve about 61 ALE-Bench points. ([full text](https://arxiv.org/pdf/2611.40326v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- In the pre-registered fourth batch with 5 public cases and official ALE-Bench rules at 600k tokens, FlashEvolve and independent refinement significantly outperform both the ShinkaEvolve default port and best-of-N. — +140 and +158 vs. ShinkaEvolve port; +116 and +133 vs. best-of-N (p. 6): "With the official five public cases and official rules, FlashEvolve leads our port in ShinkaEvolve’s default configuration by 140 points and best-of-N by 116, the two co-primaries of the batch (Figure 4). Independent refinement leads them by 158 and 133 points."
- At 50 public cases under the authors' judge, the OpenEvolve port tests 26 programs per problem and scores significantly below both independent refinement and FlashEvolve. — -207 vs. independent refinement; -194 vs. FlashEvolve (26 programs tested) (p. 6): "The OpenEvolve port tests 26 programs per problem and scores 207 points below independent refinement and 194 below FlashEvolve under our judge, on 36 and 35 of the 40 problems."
- In the pre-registered pooled analysis across 84 problems (CO-Bench, 10 post-cutoff contests, and 50-case ALE-Bench), FlashEvolve outperforms the ShinkaEvolve port and best-of-N in within-problem standard deviations while remaining unseparated from independent refinement. — +0.75 SD [0.57, 0.98] vs. port; +0.65 SD [0.31, 0.95] vs. best-of-N (p. 6): "There FlashEvolve leads the port by 0.75 within-problem standard deviations [0.57, 0.98] and best-of-N by 0.65 [0.31, 0.95], each benchmark on its own is positive, and FlashEvolve is not separated from independent refinement."
- Giving the ShinkaEvolve default port twice the token budget (1.2M tokens, testing 47 programs) still leaves it significantly behind FlashEvolve at 600k tokens (39 programs) under the authors' judge. — -108 points at 1.2M tokens vs. FlashEvolve at 600k tokens (p. 8): "With 1.2M tokens it tests 47 programs, more than the 39 of FlashEvolve at 600k, and still scores 108 points lower under our judge, separated in a pre-registered test (Figure 3b)."

- Boundary (search pipeline): Middle appendix pages (pp. 10–15) containing full prompts, per-variant ablations, and port details are omitted in the provided excerpt; additionally, the archive-based ports run at documented defaults rather than token-tuned prompt/archive sizes, and neither OpenEvolve nor ShinkaEvolve was evaluated across all benchmarks/models (e.g., ShinkaEvolve port was not run on GPT-5.2 or Gemini 3 Flash).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.40326v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.40326
- Versioned PDF: https://arxiv.org/pdf/2611.40326v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-14.xml` (SHA-256 `de93e5c8823518e8a6a0592a2f880574f4617481ad6d6a425821c9872b8e3ccb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.40326 (captured bytes SHA-256 `c721350d37a7c75bf1a8eeb2868aad3a638803eaa5b2d4e82d963bf8a8a7a187`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.40326.html` (SHA-256 `c75e411d93ee625bb596c1034301ad74aea55f779f2d55d8937b952f73ca9a39`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 553

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
