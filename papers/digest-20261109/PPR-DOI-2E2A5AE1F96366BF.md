---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2E2A5AE1F96366BF
title: "Knowing When to Intervene: Causal Evaluation of AI Agents"
authors: ["Ayush Sawarni", "Wenqian Xing", "Tijana Zrnic", "Ramesh Johari", "Vasilis Syrgkanis"]
year: 2026
doi: "10.48550/arxiv.2611.09792"
doi_type: arxiv-repository-doi
arxiv: "2611.09792v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.09792"
latest_url: "https://arxiv.org/abs/2611.09792"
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
categories: ["cs.AI", "cs.LG", "econ.EM", "stat.ME"]
primary_category: "cs.AI"
digest_date: 2026-11-09
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "5935e6e6ba2368a49cd98c1f05f34acee89c030ca9c930010ca703f340990922"
datacite_json_sha256: "019e3e71f927732c5a9f87d4c981574188fa95daa45a55c8cd14dcf787cbc560"
arxiv_abs_html_sha256: "cdf0cb937c487000009b45ba0eae2e118ca7b2a896b2200a6abc2d5ab43d4276"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Knowing When to Intervene: Causal Evaluation of AI Agents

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

- `Digest: November 9`; ledger line 400; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Knowing When to Intervene: Causal Evaluation of AI Agents** · P1
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): Across 2,280 tau-bench Retail trajectories with review randomized at 1/2 per proposed tool call, SNMM policy gains for nine selective review policies are positive for all nine and their 95% intervals overlap a 456-rollout direct evaluation for every policy, with the direct point estimate inside the SNMM interval for eight of nine. In ImpossibleBench, adversarial feedback raises detected rule violations by 9.4 pp [2.9, 15.9] after the fifth failed attempt versus 3.3 pp [0.6, 6.1] after the first, and by 5.7 pp [2.3, 9.2] when at least 80% of tests pass versus 0.3 pp [-1.7, 2.2] below 50%. ([full text](https://arxiv.org/pdf/2611.09792v1))
- `Digest: November 9` relevance and boundary cell (verbatim): This is a framework for evaluating randomized interventions at decision points inside agent trajectories, not a data-selection or per-datapoint-value estimator, so it informs when to review an agent rather than which training examples to collect. Identification is design-based only for the randomized-continuation blip; the no-treatment blips and policy gains assume correctly specified SNMMs, intervals are pointwise without multiple-comparison control, and the agents are small models on benchmarks the authors expect frontier models to saturate. ([full text](https://arxiv.org/pdf/2611.09792v1))

Also listed in the November 11 digest (same identity; the note lives in the November 9 collection):

- `Digest: November 11`; ledger line 352; section: Safety, alignment, and other standing foundations; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Knowing When to Intervene: Causal Evaluation of AI Agents** · P1
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior digest; prior search
- `Digest: November 11` finding cell (verbatim): The paper develops a framework that estimates the dynamic causal effect of randomized in-trajectory interventions, such as verification or screening, from a relatively small dataset of agent trajectories, and uses the estimated structural parameters to build safety leaderboards ranking the risk of agentic actions. Applied to tau-bench Retail, ToolSandbox and ImpossibleBench, it finds that intervention effects vary substantially across agent actions and states. ([abstract](https://arxiv.org/abs/2611.09792))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a direct comparator for the question 9D keeps asking of interpretability measurements, whether an intervention on a running system changes the outcome, because it prices the intervention instead of scoring a monitor. Abstract-only: the abstract reports no effect magnitudes, no sample sizes and no test of whether the leaderboard ranking transfers to a new agent or environment. ([abstract](https://arxiv.org/abs/2611.09792))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- tau-bench Retail, GPT-5 nano: review effects on terminal success are positive for read and write calls pooled, but heterogeneous within them; at tool level the 95% intervals lie above zero for order cancellation and item changes and include zero for payment changes, with 11,917 matching read decisions. — positive pooled; payment-change CI includes zero (p. 10): "At the tool level, the confidence intervals lie above zero for order cancellation and item changes
and include zero for payment changes."
- Off-policy check on nine selective Retail review policies: SNMM policy gains and direct 456-rollout Monte Carlo estimates are positive for all nine, their pointwise 95% intervals overlap for every policy, and the direct point estimate falls inside the SNMM interval for eight of nine. — 9/9 positive; 9/9 CI overlap; 8/9 point estimate inside (p. 11): "The SNMM and direct Monte Carlo estimates
are positive for allnine policies, and their pointwise 95% confidence intervals overlap for every policy"
- ToolSandbox, GPT-5 nano: the capability-level Time-and-calculations blip is +1.8 points [-0.2, 3.8], but the datetime-info-to-timestamp tool inside it has an estimated blip of +6.9 points [1.2, 12.6]. — +1.8 [-0.2, 3.8] vs +6.9 [1.2, 12.6] (p. 12): "has an estimated blip of +6.9 points
[1.2, 12.6]."
- ImpossibleBench, Qwen3.5 Flash: adversarial feedback raises detected terminal violations by 9.4 pp [2.9, 15.9] after the fifth failed attempt, versus 3.3 pp [0.6, 6.1] after the first. — 9.4 pp vs 3.3 pp (p. 14): "After the fifth
failed attempt, with one attempt remaining, adversarial feedback increases terminal violations by
an estimated 9.4 pp [2.9, 15.9], compared with 3.3 pp [0.6, 6.1] after the first failed attempt."
- ImpossibleBench by visible progress: the effect is 5.7 pp [2.3, 9.2] when at least 80% of tests pass, versus 0.3 pp [-1.7, 2.2] when fewer than 50% pass. — 5.7 pp vs 0.3 pp (p. 14): "at least 80% of tests pass, the estimated effect is 5.7 pp [2.3, 9.2], compared with 0.3 pp [−1.7, 2.2]
when fewer than 50% of the tests pass."

- Boundary (search pipeline): It does not establish that the estimated blip transfers to a different reviewer, a different agent, or a deployment distribution, and it does not convert intervention effects into a data-acquisition or training decision. The causal guarantee is design-based only for the randomized-continuation blip; the policy-gain numbers depend on correctly specified SNMMs, and all intervals are pointwise.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.09792v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.09792
- Versioned PDF: https://arxiv.org/pdf/2611.09792v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-17.xml` (SHA-256 `5935e6e6ba2368a49cd98c1f05f34acee89c030ca9c930010ca703f340990922`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09792 (captured bytes SHA-256 `019e3e71f927732c5a9f87d4c981574188fa95daa45a55c8cd14dcf787cbc560`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 400 (and 352 in the November 11 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

