---
type: map
aliases: [Corpus Rules, Evidence Semantics]
tags: [map, provenance, evidence]
---

# Corpus Semantics

## Decision

The vault is an auditable notebook, not an automatic truth machine. Retrieval proposes source candidates; source inspection establishes what each artifact actually says; scientific synthesis decides whether findings are comparable.

## Provenance classes

| Class | Meaning | Can support external consensus? |
|---|---|---|
| External literature | A paper or external study | Only after eligibility and independence checks |
| First-party theory | Our definitions, derivations, predictions, or interpretation | No; it defines hypotheses and comparisons |
| Protocol or plan | Intended experiment or frozen contract | No; not execution |
| Implementation | Code, configuration, or local tests | No; shows capability, not an empirical result |
| Executed artifact | Result file, trace, report, receipt, or measured output | No for external consensus; may support a bounded first-party claim after provenance checks |
| Audited evidence | Executed artifact whose source, controls, and interpretation were independently checked | No for external consensus; yes only for a bounded audited first-party claim |

## Evidence lifecycle

`proposed → implemented → executed → audited → claim-eligible`

A later state requires evidence for every prior transition. Blocked, failed, null, superseded, and non-comparable are first-class terminal states rather than missing data.

## Claim status

- `hypothesis`: prediction or mechanism not empirically established.
- `descriptive`: observed locally without causal control.
- `controlled-local`: matched local comparison with stated limits.
- `replicated-local`: repeated locally across preregistered seeds/tasks, not an independent group.
- `externally-supported`: directly comparable external evidence exists.
- `mixed`: eligible evidence supports incompatible directions or important nulls.
- `unresolved`: evidence or coverage is insufficient.
- `refuted-under-tested-conditions`: a frozen prediction failed its declared test.

## Comparability

Every cross-reference must classify each finding as:

1. Directly comparable: intervention, comparator, system, task, metric, and regime align.
2. Partially comparable: one or more dimensions differ but the finding constrains the proposition.
3. Mechanistically relevant: speaks to a proposed mechanism without testing the same outcome.
4. Superficially related: shares vocabulary only.
5. Contradictory under matched conditions: opposite result under a defensibly matched design.

## Consensus

Do not majority-vote files or claims. Group evidence by intervention/comparator, system, task regime, metric definition, causal strength, research group, dataset reuse, and model lineage.

Use one of:

- `convergent` — eligible independent evidence supports a shared bounded proposition;
- `mixed` — support, nulls, or contradictions vary across eligible conditions;
- `unresolved` — too little eligible or independent evidence;
- `apparently conflicting` — apparently matched evidence points in opposite directions and the conflict is not yet explained.

If retrieval coverage has not been audited, label the result `retrieved evidence pattern`, not `consensus`.

## Snapshot binding

Every measured corpus count or synthesis must name the exact `corpus_snapshot_id` from [[Corpus Snapshot Receipt]]. A timestamp, branch name, or `latest` is not a reproducible evidence cut. Curated-note hashes are recorded separately in [[Curated Snapshot Receipt]]; until that receipt is Git-bound, describe the curated layer as content-addressed but uncommitted.

## Deduplication

Byte-identical documents across repositories receive one retrieval representative and retain every alias path. A duplicate file is not another study, replication, experiment, or vote. Near-duplicates and superseded versions require human adjudication; hashes alone cannot choose scientific authority.

## Required citation fields

Every load-bearing finding should retain:

- stable paper or artifact identifier;
- exact absolute source path;
- heading/table/figure/JSON field or line range;
- verbatim quotation when prose is cited;
- population/model and task;
- intervention and comparator;
- metric, effect, uncertainty, and sample/seed count;
- conditions and exclusions;
- evidence type and claim status;
- limitations and supersession relationships.
