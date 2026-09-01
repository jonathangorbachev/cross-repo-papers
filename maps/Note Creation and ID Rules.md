---
type: operating-procedure
tags: [procedure, ids, curation, provenance]
---

# Note Creation and ID Rules

## Decision

Allocate identity before creating a note. A filename and its frontmatter ID must match exactly, and every new note must be linked from its collection README plus the relevant map or synthesis.

## 1. Check for an existing identity

Before creating anything:

1. Search `generated/paper-candidates.jsonl`, `papers/`, `claims/`, `experiments/`, and `syntheses/` for the DOI, arXiv ID, proposed ID, title, and known aliases.
2. Verify DOI/arXiv metadata against the original paper; an identifier mention alone is not a paper identity.
3. Merge DOI and arXiv aliases only after title, authors, year, and study identity agree.
4. If two records collide or disagree, do not allocate a second canonical note. Record the conflict and leave identity unresolved.

## 2. ID and filename grammar

Use ASCII identifiers matching `[A-Z0-9][A-Z0-9._-]*`. The Markdown filename is `<ID>.md`.

### External papers

- Verified arXiv-only paper: `PPR-ARXIV-<normalized-id>`, for example `PPR-ARXIV-2401.12345`.
- Verified DOI paper: `PPR-DOI-<first-16-hex-of-SHA256(normalized-doi)>`.
- Normalize a DOI by lowercasing and removing only a leading `https://doi.org/` or `doi:` wrapper plus surrounding whitespace/punctuation.
- When both identities resolve to one paper, prefer the DOI-based ID and retain the arXiv ID in frontmatter.

Compute a DOI ID locally:

```bash
python3 -c 'import hashlib; d="10.xxxx/example".strip().lower(); print("PPR-DOI-"+hashlib.sha256(d.encode()).hexdigest()[:16].upper())'
```

### Claims

- External claim: `CLM-<paper-id-without-PPR-prefix>-<short-proposition-slug>`.
- First-party claim: `CLM-<program>-<short-proposition-slug>`.
- One note contains one proposition under one condition set. Split claims when intervention, comparator, metric, population, or direction differs.

### Experiments

- `EXP-<program>-<experiment-family-or-frozen-run-slug>`.
- Do not allocate separate experiment IDs to byte-identical copied receipts. Use aliases and lineage fields.

### Syntheses

- `SYN-<target-proposition-slug>-<YYYYMMDD>`.
- A changed target proposition or eligibility rule requires a new synthesis ID or an explicit supersession record.

## 3. Choose the correct template

- External paper: [[templates/Paper Template|Paper Template]]
- External paper claim: [[templates/External Claim Template|External Claim Template]]
- First-party experiment/audit claim: [[templates/First-Party Claim Template|First-Party Claim Template]]
- First-party experiment: [[templates/Experiment Template|Experiment Template]]
- Query-scoped synthesis: [[templates/Synthesis Template|Synthesis Template]]

Never start a first-party claim from the external-literature template.

## 4. Bind evidence

Before a claim becomes usable, record:

- exact source path;
- newline-inclusive source-file SHA-256;
- heading, line range, JSON pointer, table, or figure;
- quotation when citing prose;
- protocol/result/audit distinction;
- intervention, comparator, model/population, task, metric, effect, uncertainty, and limitations;
- duplicate, research-group, dataset, model, and experiment lineage;
- whether the evidence is eligible for the specific synthesis.

A `RESULT.json` that embeds contract hashes is an `embedded_contract_container`, not an independently bound protocol file.

## 5. Bind the corpus snapshot

Set `created_from_corpus` to the exact `corpus_snapshot_id` in [[Corpus Snapshot Receipt]]. Do not use a timestamp, branch name, or the word `latest`.

## 6. Save and index

1. Save the note in its canonical collection folder.
2. Add it to that collection's `README.md`.
3. Link it from the relevant program, literature, theory, evidence, or synthesis map.
4. Run:

```bash
python3 scripts/verify_vault.py --vault .
obsidian vault=cross-repo-papers unresolved total
```

5. Before a load-bearing synthesis, rerun corpus verification and record all retrieval queries and exclusions.

## Collision rule

If the proposed filename already exists, stop. Compare identities and content; never append an arbitrary counter merely to bypass the collision. Either update the same canonical entity, create an explicitly different atomic claim, or record the unresolved collision.
