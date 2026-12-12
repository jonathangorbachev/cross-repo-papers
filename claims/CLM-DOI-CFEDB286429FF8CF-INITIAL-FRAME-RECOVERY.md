---
type: "empirical-claim"
claim_id: "CLM-DOI-CFEDB286429FF8CF-INITIAL-FRAME-RECOVERY"
provenance: "external-literature"
paper: "PPR-DOI-CFEDB286429FF8CF"
experiment: "Table 3 and Key Finding 7, PDF p. 10"
consensus_eligible: false
stance: "supports-bounded-reported-comparison"
comparability: "mechanistically relevant"
population_or_model: "OpenVLA-OFT on the four suite columns of the LIBERO-Recover temporal comparison"
intervention: "Provide the task initial frame as temporal context"
comparator: "Listed OpenVLA-OFT baseline without that temporal context"
metric: "Reported average recovery success rate, percent, higher is better"
effect: "26.8 versus 20.8"
uncertainty: "No confidence interval or fully pinned checkpoint/prompt-training parity in the cited table; author-reported aggregate"
sample_size: "Scenario/trial denominator for this table is not completely reconstructable from the inspected release; paper/figure scenario totals conflict"
conditions: ["author-reported v1 result", "not independently reproduced here", "not a persistent-memory causal assay"]
evidence_type: "external-empirical-result"
source_path: "/Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.05178v1.pdf"
source_sha256: "5aa17752c2f5ea62fb3c6596d73c6ec0f7f17d80379d3e2ec78709750feed61d"
source_location: "Table 3 and Key Finding 7, PDF p. 10"
quote: null
independence_group: "liu-bao-zhang-song-yang-tao-liu-lu-libero-recover-2026"
limitations: ["Changed estimand relative to frozen pi0.5 full-memory retries", "No durable write-reset-reload causal contrast"]
created_from_corpus: "corpus-92b04db81c08890e2d3e26df"
---

# Initial-frame temporal context improves OpenVLA-OFT reported average LIBERO-Recover performance

## Atomic proposition

Under the stated conditions, the paper reports **26.8 versus 20.8** for **Reported average recovery success rate, percent, higher is better**.

## Evidence and limits

The table supports the usefulness of a task reference frame in this benchmark comparison. It does not test newly written consequence memory, a writer process boundary, accumulation across attempts, or correct-versus-wrong persisted history. Treat it as a serious short-history alternative explanation, not a direct validation of 9D long-term memory.

Source: [Table 3 and Key Finding 7, PDF p. 10](file:///Users/jonathangorbachev/dev/cross-repo-papers/attachments/papers/2609.05178v1.pdf). Numerical cells are cited directly; no prose quotation is invented.

## Comparability and eligibility

Mechanistically relevant to [[SYN-VLA-FAILURE-GROUNDING-RECOVERY-MEMORY-20260907]], but not directly comparable to its persistent-memory claim. This claim is eligible only as an indirect component finding, not as an independent vote that the 9D memory loop works. See [[PPR-DOI-CFEDB286429FF8CF]].

## Audit

- Identity, immutable v1 PDF hash, and exact source location recorded.
- Intervention, comparator, metric direction and population are explicit.
- Duplicate DOI/arXiv aliases count as one study; sibling claims share the same study lineage.
- Stated effects are author-reported, not fresh experimental outcomes.
