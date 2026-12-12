# Cross-reference brief: small scale → large-scale LM phenomena (frozen 2026-10-15)

Vault: `/Users/jonathangorbachev/dev/cross-repo-papers`. It is **READ-ONLY** for this task: write nothing inside it, no
curation, no snapshot runs. Source repositories are read-only too. Write outputs only to
`/private/tmp/claude-501/-Users-jonathangorbachev-dev-9d-learnability-research/431e203e-81d7-409a-8a6a-96ed5e9a84d2/scratchpad/crossref/`.
Use `/opt/homebrew/bin/python3` for scripts (numpy/scipy only; never import torch).

Skill being applied: `~/.hermes/skills/research/research-crossref/SKILL.md`. Its rules:
- Retrieval proposes; the original note or source establishes.
- FTS rank is not evidence strength.
- arXiv/DOI candidates in `.cache/paper-candidates.jsonl` are unverified identities.
- First-party (9D) material is never counted as literature.

## Frozen proposition

A **small-scale setting** reproduces, explains or quantitatively **predicts** a phenomenon, behaviour or outcome of
**large-scale language models**, and the paper tests or claims that transfer.

A small-scale setting is any of:
- a smaller model or model ladder;
- a toy or synthetic model;
- a synthetic task or environment;
- a short or proxy training run;
- a cheap proxy computation.

### Categories (tag each relevant paper with one or more)

- **C1 scaling extrapolation:** loss or downstream performance of large runs predicted from small runs. Examples: scaling
  laws, model ladders, observational scaling, loss-to-loss prediction, task scaling laws.
- **C2 data decisions transfer:** data selection, filtering, mixture or curriculum choices made with small proxy models
  or small runs that transfer to larger models. Examples: DataDecide, RegMix, DoReMi, data mixing laws, perplexity
  pruning with small reference models, LESS/TRAK-style proxies, influence from small models.
- **C3 hyperparameter and stability transfer:** muP/µTransfer, small-scale proxies for training instabilities, LR and
  batch transfer.
- **C4 toy models and synthetic environments reproducing LM phenomena:** superposition, induction heads, grokking,
  in-context learning in small transformers, "Physics of LMs", TinyStories, synthetic-language studies, mechanistic
  findings in small models later shown in large ones.
- **C5 emergence prediction and measurement:** whether emergent abilities can be predicted from smaller scales.
  Examples: the mirage critique, infinite-resolution evaluation, metric choice.
- **C6 weak-to-strong and small-model supervision:** a small model supervising, steering or forecasting a larger one.
- **C7 training-dynamics and interpretability transfer across scale:** a phenomenon measured across a model suite (for
  example Pythia) showing what transfers and what breaks with size.
- **C8 negative or limiting results:** small-scale findings that FAIL to transfer, or a scale-dependent reversal. These
  are as important as positives.

### Exclusions

- A paper that only studies large models, with no small-to-large link.
- A paper that only uses a small model for cost, with no claim that the result transfers.
- A generic efficiency method with no prediction component.

### Dispositions (exactly one per screened item)

- `direct`: it tests or demonstrates small → large prediction or reproduction.
- `method`: it proposes a proxy or extrapolation method, with transfer evaluation weak or absent.
- `indirect`: related (it uses scale suites, or discusses transfer), but transfer is not the claim.
- `not-relevant`.

## Output schema (JSON)

```json
{"agent": "...", "scope": "...", "n_screened": 0, "coverage": {"<note path or id>": "<disposition>"},
 "relevant": [{"path": "...", "sha256": "...", "title": "...", "arxiv": "...", "doi": "...", "year": 0,
               "categories": ["C2"], "disposition": "direct|method|indirect",
               "small_setting": "...", "large_target": "...", "transfer_result": "holds|fails|mixed|not-tested",
               "evidence_quote": "<= 40 words copied from the note", "quote_lines": "L12-L14",
               "relevance_to_9d": "one line: how it bears on predicting fine-tuning outcomes from small models/setups"}]}
```

Coverage must list EVERY item in your scope. The host validates coverage counts, sha256 values and quote line ranges.

**9D context** (for the `relevance_to_9d` line only): the program selects SFT data by gradient herding on Qwen2.5-0.5B. It
asks whether small-model or setup-level signals predict which data or setups help larger models. Current runs: a
Qwen2.5 0.5B → 1.5B → 3B size ladder, and a 15-setup sweep in which no pre-training signal predicted the gain.
