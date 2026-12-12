---
type: "empirical-claim"
claim_id: "CLM-DOI-374B3B97ACD4E46B-ACT-T2-MIXED-DISTRACTORS"
provenance: "external-literature"
paper: "PPR-DOI-374B3B97ACD4E46B"
experiment: "Table I, PDF p. 2, Simulation → T2"
consensus_eligible: false
stance: "supports-bounded-reported-comparison"
comparability: "mechanistically relevant"
population_or_model: "ACT simulation Task 2 with randomized object and receptacle positions and full mixed distractors"
intervention: "Combined augmentation, phase attention regularization, target prompts, and phase predictor"
comparator: "Standard ACT trained from clean demonstrations"
metric: "End-to-end task success, percent, higher is better"
effect: "88.5 versus 14.0"
uncertainty: "No cell-level confidence interval in Table I; clustered trials do not equal independent training replications"
sample_size: "600 simulation rollouts per cell, aggregated over three training seeds and four evaluation seeds; 100 scripted training demonstrations per task"
conditions: ["author-reported v1 result", "not independently reproduced here", "not a persistent-memory causal assay"]
evidence_type: "external-empirical-result"
source_path: "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.05376v1.pdf"
source_sha256: "d788b397d591d7eb113629a317c72a69200a0f74d31f06561dc31778d1313dfe"
source_location: "Table I, PDF p. 2, Simulation → T2"
quote: null
independence_group: "chavan-xie-shi-heimann-haninger-kruger-grounding-2026"
limitations: ["Changed estimand relative to frozen pi0.5 full-memory retries", "No durable write-reset-reload causal contrast"]
created_from_corpus: "corpus-92b04db81c08890e2d3e26df"
---

# ACT-Modified reports higher T2 mixed-distractor success than standard ACT

## Atomic proposition

Under the stated conditions, the paper reports **88.5 versus 14.0** for **End-to-end task success, percent, higher is better**.

## Evidence and limits

This is a package comparison with additional target information, not a clean causal effect of attention, geometry preservation, phase prediction, or memory alone. Augmentation-only reaches 64.0% on the same T2 endpoint and is a serious simpler comparator. The strongest result is ACT, not frozen π0.5, and no cross-attempt memory intervention occurs.

Source: [Table I, PDF p. 2, Simulation → T2](file:///Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.05376v1.pdf). Numerical cells are cited directly; no prose quotation is invented.

## Comparability and eligibility

Mechanistically relevant to [[SYN-VLA-FAILURE-GROUNDING-RECOVERY-MEMORY-20260907]], but not directly comparable to its persistent-memory claim. This claim is eligible only as an indirect component finding, not as an independent vote that the 9D memory loop works. See [[PPR-DOI-374B3B97ACD4E46B]].

## Audit

- Identity, immutable v1 PDF hash, and exact source location recorded.
- Intervention, comparator, metric direction and population are explicit.
- Duplicate DOI/arXiv aliases count as one study; sibling claims share the same study lineage.
- Stated effects are author-reported, not fresh experimental outcomes.
