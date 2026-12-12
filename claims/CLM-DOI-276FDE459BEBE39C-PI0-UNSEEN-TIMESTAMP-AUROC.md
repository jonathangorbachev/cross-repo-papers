---
type: "empirical-claim"
claim_id: "CLM-DOI-276FDE459BEBE39C-PI0-UNSEEN-TIMESTAMP-AUROC"
provenance: "external-literature"
paper: "PPR-DOI-276FDE459BEBE39C"
experiment: "Table 1, PDF p. 6, pi0 → timestamp-level → unseen columns"
consensus_eligible: false
stance: "supports-bounded-reported-comparison"
comparability: "mechanistically relevant"
population_or_model: "pi0 rollouts on seven unseen LIBERO-10 tasks"
intervention: "FailureSpot-MLP with action-derived weak pretraining and active timestamp-label fine-tuning"
comparator: "SAFE-MLP trained from trajectory-level labels"
metric: "Timestamp-level AUROC, percent, higher is better"
effect: "90.5 versus 76.6"
uncertainty: "No cell-level confidence interval in Table 1; this is not a per-trajectory error guarantee"
sample_size: "350 unseen trajectories for this actor; timestamp samples are clustered within trajectories; three-seed means"
conditions: ["author-reported v1 result", "not independently reproduced here", "not a persistent-memory causal assay"]
evidence_type: "external-empirical-result"
source_path: "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.04277v1.pdf"
source_sha256: "65ee71a7caad11398a2b5e1d2aab110b0a1490b9c39ac01f73947db514152e37"
source_location: "Table 1, PDF p. 6, pi0 → timestamp-level → unseen columns"
quote: null
independence_group: "ma-liu-zhu-failurespot-2026"
limitations: ["Changed estimand relative to frozen pi0.5 full-memory retries", "No durable write-reset-reload causal contrast"]
created_from_corpus: "corpus-92b04db81c08890e2d3e26df"
---

# FailureSpot-MLP reports higher unseen-task timestamp AUROC than SAFE-MLP for π0

## Atomic proposition

Under the stated conditions, the paper reports **90.5 versus 76.6** for **Timestamp-level AUROC, percent, higher is better**.

## Evidence and limits

This is the reported detector comparison, not an isolated effect of the annotation scheme. The paper does not evaluate π0.5 or physically execute a recovery intervention. Its OpenVLA unseen timestamp comparison does not favor FailureSpot over the strongest SAFE comparator. The annotation percentage also has an unresolved seen-versus-training denominator inconsistency.

Source: [Table 1, PDF p. 6, pi0 → timestamp-level → unseen columns](file:///Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.04277v1.pdf). Numerical cells are cited directly; no prose quotation is invented.

## Comparability and eligibility

Mechanistically relevant to [[SYN-VLA-FAILURE-GROUNDING-RECOVERY-MEMORY-20260907]], but not directly comparable to its persistent-memory claim. This claim is eligible only as an indirect component finding, not as an independent vote that the 9D memory loop works. See [[PPR-DOI-276FDE459BEBE39C]].

## Audit

- Identity, immutable v1 PDF hash, and exact source location recorded.
- Intervention, comparator, metric direction and population are explicit.
- Duplicate DOI/arXiv aliases count as one study; sibling claims share the same study lineage.
- Stated effects are author-reported, not fresh experimental outcomes.
