---
type: "paper"
provenance: "external-literature"
paper_id: "PPR-DOI-374B3B97ACD4E46B"
title: "What Matters, When? Diagnosing and Improving Conditional Visual Grounding in Visuomotor Imitation Policies"
aliases: ["What Matters, When? Diagnosing and Improving Conditional Visual Grounding in Visuomotor Imitation Policies", "2609.05376", "arXiv:2609.05376"]
authors: ["Vivek Chavan", "Pengtao Xie", "Yahuan Shi", "Oliver Heimann", "Kevin Haninger", "Jörg Krüger"]
year: 2026
doi: "10.48550/arxiv.2609.05376"
doi_kind: "arxiv-repository-doi-not-journal-publication"
arxiv: "2609.05376v1"
url: "https://arxiv.org/abs/2609.05376v1"
provided_pdf_url: "https://arxiv.org/pdf/2609.05376"
identity_status: "verified-arxiv-api-and-datacite"
publication_status: "Accepted as an extended abstract at the DexHAND Workshop, ECCV 2026. Non-archival, non-proceedings. 4 pages, 2 figures, 2 tables"
source_paths: ["https://arxiv.org/pdf/2609.05376v1", "https://api.datacite.org/dois/10.48550/arxiv.2609.05376", "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.05376v1.pdf"]
extraction_status: "full-text-audited-v1"
metadata_verified_on: "2026-09-07"
pdf_sha256: "d788b397d591d7eb113629a317c72a69200a0f74d31f06561dc31778d1313dfe"
extracted_text_sha256: "46282a88c5bed1877d28fea0e7d5f5e57cfb2538c48186172cbe45899a4e21b1"
created_from_corpus: "corpus-92b04db81c08890e2d3e26df"
independence_group: "chavan-xie-shi-heimann-haninger-kruger-grounding-2026"
datasets: ["custom ACT pick-and-place simulation", "UR3e pick-and-place", "instrument-handling case study"]
models: ["ACT", "ACT-Modified", "fine-tuned pi0.5"]
tasks: ["conditional visual grounding", "pick-and-place", "state-conditioned routing"]
tags: ["paper", "external-literature", "vla", "visual-grounding", "phase-conditioned", "pi05"]
---

# What Matters, When? Diagnosing and Improving Conditional Visual Grounding in Visuomotor Imitation Policies

## Verdict for the current experiment

The most immediately useful **diagnostic perspective** of these three papers for our placement problem: competent manipulation can be applied to the wrong object or destination. Memory must preserve the action-relevant object/receptacle relation and phase, not merely make actions different or representations invariant.

This does **not** show that our fixture failed because of visual grounding, and does not validate a memory-to-π0.5 prefix projection. It supplies a candidate explanation and bounded behavioral evidence, not a diagnosis of our code or a reason to replace the current experiment with ACT training.

## Publication and evidence boundary

The official arXiv metadata identifies this as an accepted DexHAND Workshop, ECCV 2026 **extended abstract, non-archival and non-proceedings**. The inspected v1 PDF has four pages. Its main controlled study is ACT; the π0.5 evidence is an explicitly preliminary fine-tuned case study.

The abstract also contains the literal drafting artifact “8 Page paper!” despite the four-page PDF and metadata. This is a version-quality caveat, not evidence that an eight-page study was inspected or is available.

## Contribution and setting

Conditional visual grounding means choosing the referent that matters **now**. The target object matters during acquisition/grasp; the receptacle matters during placement. In a state-conditioned routing task, the observed instrument state also determines the destination.

The ACT study uses 100 clean scripted demonstrations per task:

- T1: randomized object position, fixed receptacle.
- T2: randomized object and receptacle positions.
- Evaluation varies color-/shape-matched and other object/receptacle competitors.
- Simulation: 600 rollouts per cell, aggregated over three training seeds and four evaluation seeds.
- UR3e hardware: 20 trials per cell.

The authors measure `P(pick)`, `P(lift | pick)`, and `P(place | pick, lift)` separately. Under one T2 object-competitor condition, picking falls to 39.2% while downstream conditional lift/placement remain 93.8%/95.5%. Under a receptacle-competitor condition, picking remains 97.5% while conditional placement falls to 33.9%. These distinct conditions localize different bottlenecks; they are not one combined rollout cohort.

## Intervention and information budget

ACT-Modified combines copy-paste distractor augmentation, phase-dependent regularization of a decoder attention head, appearance-only object/receptacle crops, and a learned phase predictor that selects the prompt. The crops have no explicit full-frame coordinates, but they still supply **additional target identity information**.

Simulation masks/crops use privileged segmentation. Hardware prompts use an initial manual annotation followed by SAM 2. Augmentation-only is therefore a serious comparator, not an optional weak baseline. Attention and representation plots are diagnostic/correlational, not by themselves a causal explanation of the internal mechanism.

Section III(b) says augmentation-plus-attention is evaluated separately, but v1 supplies no standalone quantitative row for that variant. The reported comparisons therefore do not isolate the contributions of regularization, phase gating, and prompting.

## Main reported results

Full mixed-distractor end-to-end success, Table I (PDF p. 2):

| Method | Simulation T1 | Simulation T2 | UR3e T1 | UR3e T2 |
|---|---:|---:|---:|---:|
| Standard ACT | 39.5% | 14.0% | 0/20 | 0/20 |
| Augmentation only | 100.0% | 64.0% | not reported | not reported |
| ACT-Modified | 94.5% | 88.5% | 13/20 | 12/20 |

Modified ACT is not uniformly best: augmentation-only is higher on T1. The T2 package comparison is recorded in [[CLM-DOI-374B3B97ACD4E46B-ACT-T2-MIXED-DISTRACTORS]]. Clean hardware performance is similar rather than improved: T1 17/20 versus 17/20; T2 16/20 versus 15/20 for standard versus modified.

## The representation result most relevant to Φ

Table II (PDF p. 3) gives a useful counterexample to “more invariant means better”:

| T2 decoder diagnostic | Standard | Augmentation | Modified |
|---|---:|---:|---:|
| Place-phase clean-to-distractor cosine distance, lower is more invariant | 0.1993 | 0.0011 | 0.0125 |
| Container-position silhouette | 0.0095 | 0.0889 | 0.2037 |
| Conditional placement | 33.3% | 66.3% | 100.0% |

Augmentation is more invariant than Modified, but preserves weaker destination geometry and has lower conditional placement. The conditional endpoint is not Table I's end-to-end success rate. These representation associations do not prove geometry causally mediates the whole performance gain.

A separate prompt-swap probe changes distractor selection from 0–1% to 35–91% across reported settings. That supports input-prompt identity being behaviorally load-bearing; it does not prove an arbitrary latent memory projection carries useful semantics.

## What the π0.5 case actually establishes

The authors fine-tune π0.5 on 231 teleoperated episodes of a seven-step instrument procedure, then evaluate five subgoals with five trials per subgoal per condition. The paper's 75 evaluation trials are **subgoal trials across three conditions**, not 75 complete seven-step procedures.

- A **prompt-trained checkpoint** succeeds in 20/25 trials when its expected RGB cue is removed, and 25/25 when that cue is restored.
- The difference is concentrated in two ambiguous routing subgoals: 5/10 versus 10/10.
- A regularized clean-image checkpoint also reaches 25/25, but receives explicit left/right destination language whereas prompt variants receive a generic highlighted destination instruction.

This is not a fair ranking of prompt conditioning against regularization and is not an improvement to an untouched π0.5 checkpoint. Restoring a cue that the checkpoint was trained to expect must not be described as generic memory transfer. The task uses a visible contamination surrogate and fixed routing rule, not general contamination understanding. See [[CLM-DOI-374B3B97ACD4E46B-PI05-EXPECTED-CUE-RESTORATION]].

## Limits and current-system relevance

- The color/shape hierarchy is specific to the evaluated assets, not a universal visual rule.
- The strongest study changes training, architecture, and legal information relative to standard ACT. Our target actor is frozen and our intervention is persistent event memory.
- The VLA sample is small and guidance conditions are non-equivalent; no uncertainty analysis here establishes broad π0.5 generality.
- No failure → durable memory write → process reset/reload → improved retry comparison is reported.
- The architectural implication for 9D is **preserve task-relevant distinctions through Φ and into the actor-facing read**, not “add another model” or “more compression is better.” The actual current placement cause remains unresolved.

## Exact source locations and links

- Controlled tasks, intervention equation, privileged prompts, VLA design: §III, PDF p. 2.
- Stage-localized failures and Table I: §IV(a–b), PDF p. 2.
- Representation controls, Table II, prompt swap, and VLA results: §IV(c–d), PDF p. 3.
- Task geometry and limitations: Figure 2 and §V, PDF p. 4.

See [[SYN-VLA-FAILURE-GROUNDING-RECOVERY-MEMORY-20260907]], [[PPR-DOI-276FDE459BEBE39C|FailureSpot]], and [[PPR-DOI-CFEDB286429FF8CF|LIBERO-Recover]].

## Source custody and extraction audit

- [Versioned primary PDF](https://arxiv.org/pdf/2609.05376v1); [local offline PDF](file:///Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.05376v1.pdf).
- PDF SHA-256: `d788b397d591d7eb113629a317c72a69200a0f74d31f06561dc31778d1313dfe`.
- [Extracted complete text](file:///Users/jonathangorbachev/dev/cross-repo-papers/.cache/curation/vla-recovery-20260907/papers/2609.05376v1.txt); SHA-256 `46282a88c5bed1877d28fea0e7d5f5e57cfb2538c48186172cbe45899a4e21b1`.
- Official arXiv metadata and DataCite DOI metadata agree on title, author order, year and arXiv landing page. The DOI is a repository identifier, not evidence of peer-reviewed publication.
- DOI and arXiv are one study, not two literature votes.
- Full v1 text, decisive tables, conditions, comparator limits and claim boundaries inspected. Numerical results are author-reported, not independently reproduced by us.
