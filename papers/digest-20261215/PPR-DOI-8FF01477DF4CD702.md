---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8FF01477DF4CD702
title: "Does PROF Fix What It Claims? A Diagnostic Evaluation of Process Consistency Filtering in RLVR"
authors: ["Mehreen Hossain Chowdhury", "Sumaiya Ahmed Rani", "Jannatul Fardus Rakhi", "Syed Rifat Raiyan"]
year: 2026
doi: "10.48550/arxiv.2612.22800"
doi_type: arxiv-repository-doi
arxiv: "2612.22800v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22800"
latest_url: "https://arxiv.org/abs/2612.22800"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-15
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804"
datacite_json_sha256: "14c8f1259c5c815fb4af7a9050462a7b6a56422e12d5a52f952b5e24fcb81027"
arxiv_abs_html_sha256: "52d1f2eb3ac29a79fde3caf770f353991a86c6fbf701bd75e5a70d19daced0c7"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Does PROF Fix What It Claims? A Diagnostic Evaluation of Process Consistency Filtering in RLVR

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

- `Digest: December 15`; ledger line 186; section: Post-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Does PROF Fix What It Claims? A Diagnostic Evaluation of Process Consistency Filtering in RLVR** · P2
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): In a single-seed LoRA reimplementation on Qwen2.5-Math-1.5B trained on 5,000 NuminaMath-CoT prompts and evaluated on MATH-500 (n=16), the authors report that PROF-GRPO beats baseline GRPO by +2.9pp at pass@1 (46.8% vs. 43.9%, p<0.001) and stays within 0.4pp of the base model at k>=4, but baseline GRPO fails to exceed the base checkpoint (44.0% at k=1, 83.0% vs. 80.4% at k=16; paired bootstrap +0.0pp, 95% CI [-1.38, +1.20], p=0.88). A 50-step bfloat16 A100 pilot shows zero-variance rollout groups climbing from 0.50 to 0.70 (grad_norm=0.0 at step 50) as the small-batch bottleneck, while two out-of-family RAC judges on correct outputs are nearly uncorrelated (r=0.12, n=814) and disagree in sign (Llama +0.006 vs. Gemma -0.035, with Gemma 0-scored PROF chains 44% longer). ([full text](https://arxiv.org/pdf/2612.22800v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Highlights a critical evaluation trap for RLVR post-training and LLM-as-judge faithfulness benchmarks: reporting average@1 without a base-model pass@k anchor, paired significance tests, or multi-judge calibration can mistake a flat baseline and judge length bias for diversity preservation or reasoning gains. Sharp scope boundary: all results come from a single-seed 1.5B LoRA run on MATH-500 at an effective batch of 8 prompts / 64 rollouts using kept-group-mean emulation rather than true sample removal, so neither whether PROF prevents genuine entropy collapse nor whether these diagnostics hold at full batch scale is tested. ([full text](https://arxiv.org/pdf/2612.22800v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Baseline GRPO does not improve pass@1 over the base model on MATH-500, whereas PROF-GRPO outperforms baseline GRPO by +2.9pp. — BASE->GRPO +0.0pp (95% CI [-1.38, +1.20], p=0.88); GRPO->PROF +2.9pp (95% CI [+1.62, +4.16], p<0.001) (p. 3): "BASE→GRPO is a tight null: the 95% CI excludes
changes larger than about 1.4pp in either direction,
so our baseline does not measurably improve on
the base model. GRPO→PROF is reliable (+2.9pp,
p<0.001)."
- PROF-GRPO tracks the base model pass@k curve at k>=4 rather than mitigating a base-vs-RLVR crossover. — Base/GRPO/PROF pass@k: 44.0/43.9/46.8% (k=1), 70.6/69.4/70.8% (k=4), 77.9/76.2/77.6% (k=8), 83.0/80.4/82.6% (k=16) (p. 3): "PROF-GRPO stays within 0.4pp of the base
curve at every k≥4 and is 1.4pp above baseline
GRPO at k=4."
- Cross-family RAC judges disagree on the sign of the PROF-GRPO faithfulness gap, are nearly uncorrelated, and Gemma exhibits strong length bias. — r=0.12 (n=814); Gemma Delta=-0.035 (0.831 vs 0.866, r=-0.34 with length, 0-scored responses 44% longer); Llama Delta=+0.006 (0.993 vs 0.987) (p. 4): "Gemma
is stricter and has a pronounced length bias:
within PROF, responses it scores 0 are on average
44% longer than those it scores 1, and its score
correlates with length at r= − 0.34 (p≈10−40 )."
- In the 50-step bfloat16 small-batch pilot, zero-variance rollout groups rise to 70% and yield an exact zero global gradient norm by step 50. — frac_reward_zero_std climbs 0.50 -> 0.70; grad_norm=0.0 at step 50; OLS reward slope -4.4e-3/step (p=0.16) (p. 4): "Consistent with this, grad_norm is
exactly 0.0 at step 50: a full optimizer step with no
gradient at all."

- Boundary (search pipeline): Because baseline GRPO never outperforms the base model at any tested k, the experiment cannot test whether PROF mitigates entropy collapse; additionally, the 50-step A100 pilot runs for one-tenth the steps on different hardware without Unsloth, providing mechanistic evidence of small-batch zero-variance stagnation rather than a direct replication of the L4 run, and k>1 pass@k differences were not significance-tested.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.22800v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.22800
- Versioned PDF: https://arxiv.org/pdf/2612.22800v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-07.xml` (SHA-256 `5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.22800 (captured bytes SHA-256 `14c8f1259c5c815fb4af7a9050462a7b6a56422e12d5a52f952b5e24fcb81027`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.22800.html` (SHA-256 `52d1f2eb3ac29a79fde3caf770f353991a86c6fbf701bd75e5a70d19daced0c7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 186

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
