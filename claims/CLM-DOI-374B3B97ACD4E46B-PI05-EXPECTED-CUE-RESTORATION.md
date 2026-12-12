---
type: "empirical-claim"
claim_id: "CLM-DOI-374B3B97ACD4E46B-PI05-EXPECTED-CUE-RESTORATION"
provenance: "external-literature"
paper: "PPR-DOI-374B3B97ACD4E46B"
experiment: "Section IV(d), PDF p. 3; design and non-equivalent regularized condition in III(c), p. 2"
consensus_eligible: false
stance: "supports-bounded-reported-comparison"
comparability: "mechanistically relevant"
population_or_model: "Prompt-trained pi0.5 instrument-handling checkpoint fine-tuned on 231 teleoperated episodes"
intervention: "Restore the RGB cue the checkpoint was trained to receive"
comparator: "The same prompt-trained checkpoint evaluated without its expected cue"
metric: "Subgoal-trial success count, higher is better"
effect: "25/25 versus 20/25 across the five evaluated subgoals"
uncertainty: "Small preliminary case study; no broadly powered pi0.5 inference or task-independent effect estimate"
sample_size: "Five trials per subgoal per condition; five subgoals; 25 trials per condition"
conditions: ["author-reported v1 result", "not independently reproduced here", "not a persistent-memory causal assay"]
evidence_type: "external-empirical-result"
source_path: "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.05376v1.pdf"
source_sha256: "d788b397d591d7eb113629a317c72a69200a0f74d31f06561dc31778d1313dfe"
source_location: "Section IV(d), PDF p. 3; design and non-equivalent regularized condition in III(c), p. 2"
quote: null
independence_group: "chavan-xie-shi-heimann-haninger-kruger-grounding-2026"
limitations: ["Changed estimand relative to frozen pi0.5 full-memory retries", "No durable write-reset-reload causal contrast"]
created_from_corpus: "corpus-92b04db81c08890e2d3e26df"
---

# Restoring its expected RGB cue improves reported success of the prompt-trained π0.5 checkpoint

## Atomic proposition

Under the stated conditions, the paper reports **25/25 versus 20/25 across the five evaluated subgoals** for **Subgoal-trial success count, higher is better**.

## Evidence and limits

The effect is localized to the two ambiguous routing subgoals. The clean-input regularized checkpoint receives different, more explicit destination language, so its result is not a fair prompt-versus-regularization comparison. This restores trained-for information; it does not establish generic prompt transfer to an untouched π0.5, persistent memory learning, or general contamination understanding.

Source: [Section IV(d), PDF p. 3; design and non-equivalent regularized condition in III(c), p. 2](file:///Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.05376v1.pdf). Numerical cells are cited directly; no prose quotation is invented.

## Comparability and eligibility

Mechanistically relevant to [[SYN-VLA-FAILURE-GROUNDING-RECOVERY-MEMORY-20260907]], but not directly comparable to its persistent-memory claim. This claim is eligible only as an indirect component finding, not as an independent vote that the 9D memory loop works. See [[PPR-DOI-374B3B97ACD4E46B]].

## Audit

- Identity, immutable v1 PDF hash, and exact source location recorded.
- Intervention, comparator, metric direction and population are explicit.
- Duplicate DOI/arXiv aliases count as one study; sibling claims share the same study lineage.
- Stated effects are author-reported, not fresh experimental outcomes.
