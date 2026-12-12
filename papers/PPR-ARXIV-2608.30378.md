---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2608.30378
title: "PAVE: Predictive Alignment and Value-Guided Evolution for World-Action Policies"
authors: ["Botong Zhao", "Fang Yu", "Tim Yu", "Senhua Zhu", "Xinyuan Chen", "Yue Lu"]
year: 2026
doi: null
arxiv: "2608.30378v3"
url: "https://arxiv.org/abs/2608.30378v3"
latest_url: "https://arxiv.org/abs/2608.30378"
prior_arxiv_versions: ["2608.30378v1", "2608.30378v2"]
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2608.30378", "https://arxiv.org/abs/2608.30378v1", "https://arxiv.org/abs/2608.30378v2"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: promote
digest_lane: "world-action / datapoint value"
digest_replacement: true
additional_digest_statuses: ["replacement-carry-forward", "promote-hard"]
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901]]"
additional_digest_sources: ["[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903]]", "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"]
tags: [paper, external-literature, arxiv-digest]
---

# PAVE: Predictive Alignment and Value-Guided Evolution for World-Action Policies

> **Verification boundary:** arXiv identity, version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Direct vision-language-action policies generate continuous robot actions efficiently, but standard behavior cloning leaves two complementary gaps: their representations are not explicitly required to describe how the scene evolves over multiple time scales, and deployment trajectories of unequal quality are often reused without separating useful dynamics from undesirable behavior. We introduce \method, a direct world-action policy that combines outcome-agnostic predictive learning with outcome-aware policy improvement. \method first retains a local fixed-offset JEPA objective and adds trajectory-relative multi-horizon transition alignment at 25%, 50%, 75%, and 100% of the remaining episode. These training-only targets require the current policy representation to preserve both local physical changes and longer-range task progress, without supplying explicit future tokens to the action head. \method then trains an independent distributional value critic on cumulative deployment trajectories, computes action-chunk-aligned $N$-step advantages, and converts them into positive, negative, or null text conditions for a flow-matching actor. Thus, every valid trajectory can teach what physically happened, while the actor is deployed only under the condition associated with relatively better actions. The multi-horizon predictor and critic are removed from online execution, preserving direct action generation from the current observation, language instruction, and proprioception. \redclaim{Across the three simulation benchmarks, \method achieves the strongest overall performance while preserving the direct actor's online execution path.}

## Digest classification

- Digest role: **promote**
- Lane: **world-action / datapoint value**
- Local identifier ledger: **absent** at `corpus-7ca780b83ff718e813410163`
- Sep 21 digest role: **promote hard** — world-action policy evolution / value-guided reuse

## Digest-provided relevance

The following interpretation came from the user-supplied Sep 1 digest; it is not a verified quotation or full-text finding.

**Why it matters:** Clearest Sep 1 bridge between world-action/JEPA representation learning and signed trajectory reuse: valid trajectories teach dynamics while the actor is conditioned toward relatively better actions.

**9D read:** Use as a design comparator for separating physical-evolution learning from utility sign; undesirable trajectories should not write the same action condition as useful ones.

**Caveat:** Digest assessment is abstract-level; simulation benchmark numbers were not supplied.

## System and setting

Not independently extracted beyond the arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Any numerical or causal statement in the digest remains ineligible for synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Digest assessment is abstract-level; simulation benchmark numbers were not supplied.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, or independence.

## Exact source locations

- Current versioned abstract: https://arxiv.org/abs/2608.30378v3
- Current PDF: https://arxiv.org/pdf/2608.30378v3
- Prior version used by the Sep 1 digest: https://arxiv.org/abs/2608.30378v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2608.30378
- Published: `2026-08-31T07:36:11Z`; updated: `2026-09-18T06:17:57Z`

## Version history

- Sep 1 curation used `2608.30378v1`.
- Sep 3 replacement check resolved `2608.30378v2`; the abstract text is unchanged, while the official author metadata expands `Tim` to `Tim Yu`.
- Sep 21 digest listing re-verified the live record as `2608.30378v3` (Fri, 18 Sep 2026 06:17:57 UTC); abstract text and author list unchanged.

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260901|All-Topics arXiv Digest for 9D Lanes, 2026-09-01]]
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903|All-Topics arXiv Digest for 9D Lanes, 2026-09-03]]
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921|All-Topics arXiv Digest for 9D Lanes, 2026-09-21]]

## Extraction audit

- [x] Metadata verified against the arXiv source
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
