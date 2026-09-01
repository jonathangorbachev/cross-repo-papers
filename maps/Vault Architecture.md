---
type: map
tags: [map, architecture, provenance]
---

# Vault Architecture

## Decision

Do not mirror 12.12 GiB of source trees into Obsidian. Keep originals authoritative, build a disposable local retrieval layer, and Git-version only the small curated semantic layer.

Evidence cut: [[Corpus Snapshot Receipt|`corpus-92724e5fff34f6f553b5fb31`]]. The curated layer is content-addressed by [[Curated Snapshot Receipt]]; consult that receipt for its current Git-binding state because content hashes alone are not repository history.

```text
READ-ONLY SOURCE TREES (11 roots)
  papers · TeX · Markdown · code · configs · results · receipts
                         │
                         │ deterministic scan
                         ▼
DERIVED LOCAL CACHE (.cache/, disposable)
  47,196-record manifest ── exact SHA-256 groups
  4,378-document SQLite FTS ── snippets + original paths
  1,984 DOI/arXiv candidates ── identity discovery only
                         │
                         │ reopen and verify original
                         ▼
CURATED VAULT (Markdown, Git-versioned)
  programs ── scientific roles and source lineages
  papers   ── one verified note per external paper
  claims   ── atomic conditions/effects/quotes/limits
  experiments ── protocol → execution → audit → allowed claim
  syntheses ── one frozen question and eligible evidence set
                         │
                         │ comparability + independence audit
                         ▼
OUTPUT
  retrieved evidence pattern
  or, only after coverage audit, query-scoped consensus
```

## Why this is efficient

- No source repository is copied or rewritten.
- Byte-identical branch/archive documents are indexed once.
- Exact identifiers, metrics, model names, and conditions remain lexically searchable.
- Large code/structured forests remain manifested without bloating model context.
- Agents receive snippets and paths first, then load only source passages that matter.
- Human notes remain ordinary Obsidian Markdown and survive replacement of the search backend.

## Source of truth by layer

| Question | Authority |
|---|---|
| What bytes exist? | Original source path plus manifest hash |
| What can be retrieved? | Disposable SQLite FTS |
| What is this repository/file's scientific role? | Program and source maps |
| What did a paper report? | Curated paper/claim note verified against original paper |
| What did our experiment execute? | Bound protocol/result/audit artifacts |
| What may we claim? | Claim note with explicit boundary |
| What is the literature pattern? | Query-scoped synthesis with eligibility and coverage |

## Non-goals

- The FTS rank is not evidence strength.
- The identifier ledger is not a bibliography.
- A source card is not an audit.
- A first-party report is not external consensus.
- Exact deduplication does not prove study independence.
