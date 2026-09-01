---
type: procedure
aliases: [Cross Reference Workflow]
tags: [procedure, literature, evidence]
---

# Cross-Reference Workflow

## 1. Freeze the target proposition

Extract from the experiment or theory document:

- system, model, or population;
- task and data regime;
- intervention;
- comparator;
- outcome and metric definition;
- effect and uncertainty;
- sample, seed, or episode count;
- controls and exclusions.

If these are missing, state that the comparison is under-specified rather than silently supplying them.

## 2. Retrieve candidates

Search exact model, benchmark, intervention, comparator, and metric names first. Then expand to explicit aliases and mechanism terms.

```bash
python3 scripts/corpus.py search '"exact benchmark" AND replay' --limit 30 --format json
```

Retrieve claims or bounded source sections, not arbitrary prose similarity. Search rank is never evidence weight.

## 3. Reopen originals

Read each original file at the returned absolute path. Verify quotations, numeric values, table/figure context, conditions, and whether the text describes a proposal, execution, or interpretation.

## 4. Classify comparability

Assign exactly one class from [[Corpus Semantics#Comparability]]. Record why apparently similar results are not directly comparable.

## 5. Establish eligibility and independence

Group copied files, shared datasets, model lineages, research groups, and repeated reports of one experiment. Exclude first-party theory and unexecuted protocols from evidence counts.

## 6. Report two separate products

### Retrieved evidence pattern

Report coverage, eligible direct studies, support, contradiction, null/ambiguous evidence, and indirect mechanism evidence.

### Paper-specific evidence

For every finding include paper/artifact ID, atomic proposition, conditions, metric/effect, exact source location, quotation when used, comparability class, and limitation.

## 7. State the boundary

Absence of a retrieved contradiction is not consensus. A local first-party result is not independent replication. A methodologically related paper is not a matched test. Unsupported synthesis must be labeled inference.
