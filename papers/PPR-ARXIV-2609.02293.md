---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2609.02293
title: "SEAL: Reinforcing Global Safety in Mixture-of-Experts through Shared Expert ALignment"
authors: ["Qingyu Meng", "Yiwei Zha", "Jiahuan Pei", "Koen Hindriks", "Herbert Bos", "Min Chen"]
year: 2026
doi: null
arxiv: "2609.02293v1"
url: "https://arxiv.org/abs/2609.02293v1"
latest_url: "https://arxiv.org/abs/2609.02293"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.AI", "cs.CR"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.02293", "https://arxiv.org/abs/2609.02293v1"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
digest_status: watch
digest_lane: "MoE safety / routing representations"
digest_replacement: false
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903]]"
tags: [paper, external-literature, arxiv-digest]
---

# SEAL: Reinforcing Global Safety in Mixture-of-Experts through Shared Expert ALignment

> **Verification boundary:** arXiv identity, current version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted.

## Contribution

### Author-reported abstract

> Mixture-of-Experts (MoE) is a scaling architecture for large language models that activates only a small subset of expert modules per token, enabling massive parameter growth with nearly constant computation. Recent Hybrid MoE architecture adds \textit{shared experts} to capture consistently useful representations, further improving stability and generalization. MoE now powers many flagship open-source and commercial models, yet remains vulnerable to adversarial attacks. Specifically, sparse routing introduces a structural vulnerability: MoE safety hinges on which experts are activated, and adversaries can subvert this selection through jailbreak prompts, malicious fine-tuning, and weight-level pruning of safety-critical neurons. Existing defenses primarily focus on hardening the router, but an adversary may still manipulate or bypass the routing trajectory due to the routing process's nondeterministic nature, thereby collapsing the defense. To cope with this problem, we first identify theoretically and empirically that shared expert, an always-activated component containing a small proportion of safety-critical neurons, can overcome the uncertainty of sparsely activated routing path and serve as a router-independent anchor to enhance global safety alignment. Based on this insight, we propose SEAL, a training-time parameter-efficient defense that produces a plug-and-play adapter attached to shared expert, and SEAL++, a variant that adds an orthogonal constraint preserving pre-existing safety subspaces during training. We evaluate SEAL and SEAL++ across six attack scenarios that combine three adversarial inputs (harmful prompting, jailbreak, malicious fine-tuning) with and without neuron pruning. SEAL reduces attack success rate (ASR) by up to 60\%, at a capability cost of at most 1.4\% on a five-benchmark average. Additionally, SEAL can seamlessly integrate with router-level ......

## Digest classification

- Digest role: **watch**
- Lane: **MoE safety / routing representations**
- Digest-reported replacement: **no**
- Local identifier ledger at `corpus-7ca780b83ff718e813410163`: **absent**

## Digest-provided relevance

The interpretation below comes from the user-supplied Sep 3 digest or, for title-only replacement rows, its replacement caveat. It is not a verified quotation or full-text finding.

**Why it matters:** Studies safety alignment through shared experts and routing structure in mixture-of-experts models.

**9D read:** Adds a representation-routing conditioning axis.

**Caveat:** Not robotics or datamodels.

## System and setting

Not independently extracted beyond the official arXiv abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative statements from the digest remain ineligible for load-bearing synthesis until checked against the immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

Not robotics or datamodels.

## Limitations

This record verifies identity and preserves a triage interpretation; it does not verify empirical effect sizes, comparator fidelity, uncertainty, scientific independence, or relevance outside the stated lane.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2609.02293v1
- PDF: https://arxiv.org/pdf/2609.02293v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2609.02293
- Published: `2026-09-02T08:40:19Z`; updated: `2026-09-02T08:40:19Z`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260903|All-Topics arXiv Digest for 9D Lanes, 2026-09-03]]

## Extraction audit

- [x] Metadata verified against the official arXiv API
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [x] Digest role and caveat preserved
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
