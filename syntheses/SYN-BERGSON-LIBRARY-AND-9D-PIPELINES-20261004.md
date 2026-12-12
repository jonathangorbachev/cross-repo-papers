---
type: synthesis
status: retrieved-evidence-pattern
question: "What does the Bergson library (arXiv 2606.11660, repo commit 5f0a408, docs) add to the 9D LLM gradient-selection lane and the GR00T/OpenVLA robot-curation lane, and what in it is already used, planned, inapplicable, or untried?"
created_from_corpus: corpus-92b04db81c08890e2d3e26df
experiment_sources:
  - /Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/pdf_triad/next_20261003/P7_bergson_attribution.md
  - /Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/pdf_triad/next_20261003/p7_bergson/NOTES.md
  - /Users/jonathangorbachev/dev/9d-learnability-research/workspaces/gradient-selection/pdf_triad/next_20261003/p0_deft_setup/REPORT_cont.md
  - /Users/jonathangorbachev/dev/9d-learnability-robotwin/tools/host_ports/groot_sg_modal.py
  - /Users/jonathangorbachev/dev/9d-learnability-robotwin/tools/host_ports/e4_gradients_modal.py
  - /Users/jonathangorbachev/dev/9d-learnability-robotwin/tools/host_ports/groot_modal.py
  - /Users/jonathangorbachev/.hermes/evidence/host-ports-20261003/g2_sg_stability/REPORT.md
eligibility_rule: "A source is direct only if it measures the same estimand (fixed-budget selection gain or held-out-demo gradient score on the same model family). Bergson's reported numbers are an LM attribution-accuracy benchmark and are at most mechanistically relevant."
direct_studies: []
indirect_studies: ["[[PPR-DOI-456155BAA051BD30]]", "[[CLM-DOI-456155BAA051BD30-GPT2-WIKITEXT-LDS-ORDER]]"]
excluded_studies: ["[[PPR-DOI-039CB18BAFC29D89]] (same author group; counted with Bergson, not as an independent vote)"]
---

# Bergson and the 9D LLM and robot pipelines

## Decision

The LLM lane is already covered. Bergson commit `5f0a408` is vendored, byte-identical, at `workspaces/gradient-selection/bergson_ref`. The active P7 lane is written to use all of it: 61 capability rows, plus a MAGIC-versus-BIF head-to-head. Repeating that work would add nothing.

On the robot lane, Bergson cannot run on GR00T or OpenVLA-OFT without a port. Three ideas from it do transfer. The cheapest, an Adam-normalized re-score of the existing GR00T demo gradients, has never been tried.

## Target proposition

Scope:
- **Library:** Bergson v2.2.1, commit `5f0a408fefc0066df0becd47fb95b8e08ea11bb5`, paper v4.
- **LLM pipeline:** Qwen2.5-0.5B LoRA herding and LESS, GSM8K and MBPP.
- **Robot pipeline:** GR00T N1.7 on RoboTwin. Selection is by a slot-10 action-decoder gradient (held-out demonstrations or a success-grounded target) or by VL leverage.

Outcomes of interest:
- which Bergson capabilities are already used or planned;
- which cannot apply, and why;
- which are untried and cheap.

## Retrieval coverage

- Corpus snapshot `corpus-92b04db81c08890e2d3e26df`. Source FTS gave `"bergson"` 0 hits, `"TrackStar"` 3, `"MAGIC"` 23, `"metasmoothness"` 0 and `"2606.11660"` 0. The TrackStar and MAGIC hits are literature lists and plans: `9d-reasoning/data-lit.md`, `9d-learnability*/foundations/lit.md`, `9d-learnability-integration/BENCH-search.md`, and others.
- I grepped the live trees, which are newer than the snapshot. `9d-learnability-robotwin/tools/host_ports` and `~/.hermes/evidence/host-ports-20261003` contain 0 Bergson mentions. Outside `bergson_ref`, the LLM workspace's Bergson material is the P7 spec, the P7/P8 interface and the `p7_bergson/` lane.
- I read the `learn-claude` pane read-only (capture `~/.hermes/evidence/crossref-learn-vla-20261003/panes-20261004/learn-claude-bergson-1619.txt`, sha256 `5311601c…085d`). It shows Bergson being cloned for P7 and the user's MAGIC-versus-BIF directive.
- Curated layer: [[PPR-DOI-039CB18BAFC29D89]] used Bergson. [[PPR-ARXIV-2405.12186]] (SOURCE) and [[PPR-ARXIV-2509.26544]] (BIF) exist as metadata-only notes. [[EXP-LRN-BIF-QUERY-WIDE]] is a first-party, executed, bounded-negative BIF result on π0.5.

## What Bergson reports (external, author-run)

See [[PPR-DOI-456155BAA051BD30]] and [[CLM-DOI-456155BAA051BD30-GPT2-WIKITEXT-LDS-ORDER]].

LDS measures how well a method's scores predict query loss after random leave-out retraining. These numbers do not measure selection gains. Two cuts exist and must not be pooled:
- **Paper Table 1** (GPT-2/WikiText): MAGIC 0.983, SOURCE 0.387, EK-FAC 0.257, TrackStar 0.184.
- **Repository leaderboard** (`docs_leaderboard.rst`, a different recipe):
  - MAGIC 0.931;
  - MAGIC cross-seed 0.829;
  - EK-FAC+ASTRA 0.643;
  - EK-FAC 0.454;
  - TrackStar (projection 64) 0.270;
  - gradient cosine 0.156;
  - gradient dot product 0.156.

## Where it touches 9D, item by item

Labels: FACT (read from source), INFERRED (my reasoning), PROPOSED (not run).

1. **Our selectors sit in Bergson's weakest scoring family. That does not make them weak selectors.** (INFERRED)
   - Herding and LESS score by gradient similarity: LESS-style Adam-normalized cosine, and CountSketch features for herding.
   - On Bergson's leaderboard, raw gradient cosine and dot product reach LDS 0.156 against MAGIC's 0.931.
   - Our GSM8K gains came from that family all the same. Two-round herding scored 43.10% and two-round LESS 44.30%, against random at 40.03% (FACT, `P7_bergson_attribution.md:79-82`, sha256 `1a4eb82b…9985`).
   - LDS grades how well summed scores predict random subsets. Herding grades how well a set's mean matches a target. A better LDS method is therefore not guaranteed to make a better selector. P7's S2 (LDS on the 32 existing random adapters, `HANDOFF_BRIEF_TARGETS.md:97`, sha256 `2c5619fb…def8`) and S5 (Bergson-driven selection) test exactly this gap. Their pre-registered verdicts settle it, not this note.
2. **MAGIC's validity conditions are at risk under P7's recipe.**
   - Bergson's docs: MAGIC "may significantly degrade when used to attribute BF16 training runs, or training runs with low batch sizes", and its accuracy follows "metasmoothness" (FACT, `docs_leaderboard.rst:137`; `README.md:52`).
   - P7's shared runs use batch 16 (FACT, `P7_P8_INTERFACE.md`, recipe block), and P7 asserts "every base parameter is bf16" (FACT, `P7_bergson_attribution.md:216`). The leaderboard's MAGIC row used batch 256 (FACT, `examples/compare_wikitext/README.md:1`).
   - P7 already measures metasmoothness (coverage row 33, core). It also lists a Bergson-trainer leave-k-out bank that separates "MAGIC is wrong" from "trainer mismatch", but only as extended (row 37). PROPOSED: make P7's S3 and S3B conclusions conditional on the metasmoothness reading, and promote row 37 if the reading is low.
3. **Numerical non-identity is a known, documented failure mode.** (FACT + INFERRED)
   - Bergson ships a diagnostic for per-example gradients that change with batch composition and padding. It names SDPA attention backends as the cause (`docs/numerical-stability.rst:4`).
   - P0's unmet selection-identity gate was diagnosed as a forward-pass difference: "transformers version / attention implementation / bf16 matmuls" (FACT, `p0_deft_setup/REPORT_cont.md:176-183`, sha256 `f68ec9e6…90fa`). P0 already forces `attn_implementation="eager"` (`p0_deft_setup/code/p0_model.py:118-121`), so the SDPA cause does not apply there; bf16 is the remaining axis.
   - P5's G7 recorded the same class of failure: "exact-equality gates on recomputed bf16 gradients fail across GPU hosts" (FACT, `P7_bergson_attribution.md:31`).
   - Bergson's `test_model_configuration` is P7 row 47, as a warn-only S0 check. It quantifies but does not remove this noise.
4. **Bergson's GRPO attribution and our success-grounded robot target are the same estimator family.** (FACT + INFERRED)
   - Bergson computes advantages as reward minus the mean reward of the rollout's prompt group (`bergson/utils/worker_utils.py:267-276`, sha256 `724d18b4…bf9b50f`) and multiplies each rollout's loss by them (`collector.py:906-913`).
   - The GR00T success-grounded target is Σ(r − r̄)·g over a task's rollouts, divided by n (FACT, `groot_sg_modal.py:216-221`, sha256 `a4679438…d951ab`). The rollouts are grouped by task, not by prompt.
   - That target was TARGET_LIMITED even at K = 64 draws (FACT, `g2_sg_stability/REPORT.md:74`, sha256 `7d01c0d3…efea`). Bergson's emergent-misalignment use reports a filtering gain, but the supporting experiment is in Jaburi et al. 2025, not in the Bergson paper.
   - Bergson offers no evidence that advantage-weighted attribution is stable at small rollout counts. G2's instability stands as our own finding.
5. **Bergson cannot attach to GR00T or OpenVLA-OFT as shipped.**
   - FACT:
     - Its gradient hooks cover `nn.Linear`, HF `Conv1D`, `nn.Conv1d/2d/3d` and `ExpertLinear` (`bergson/gradients.py:342-349`).
     - Collectors take `PreTrainedModel | PeftModel` (`collector.py:700`).
     - The MAGIC data stream feeds `input_ids`/`labels` (`magic/data_stream.py:150-157`).
     - Losses are `ce`, `kl` or `log_odds` (`config/config.py:662`).
   - GR00T is trained through lerobot with a flow-matching action loss, bf16 (`groot_modal.py:330`) and global batch 32. Our robot score uses the embodiment-slot slice of a category-indexed action decoder: "W[cat_ids] indexing leaves every other slot's grad at 0" (`e4_gradients_modal.py:101`, sha256 `a7f0becd…d3b6`).
   - INFERRED: a port needs a flow-matching loss adapter and slot-aware hooks. MAGIC would also need a twice-differentiable replay of 5,000 lerobot steps under bf16 and small batches, the regime Bergson's docs warn about.
6. **Three Bergson ideas transfer without the library.** (PROPOSED; each needs the recall gate before spend)
   - **(a) Optimizer normalization.**
     - TrackStar and LESS divide gradients by Adam's √v. Every robot score so far uses raw slot-10 gradients.
     - The GR00T checkpoints keep `training_state/optimizer_state.safetensors`. I confirmed this for full_300 seed 9137 step 5000 with `modal volume ls` on 2026-10-04.
     - E4's per-demo slot-10 gradients are saved on the volume. An Adam-normalized re-score of E4, with a re-check of F1/G2-style draw stability, is therefore CPU-only and needs no training.
     - The incremental unknown: does normalization change the ranking or its stability?
   - **(b) Multi-run averaging.**
     - Bergson cites averaging over training runs (Mlodozeniec et al., [[PPR-ARXIV-2506.12965]]). MAGIC's own LDS drops from 0.931 to 0.829 across seeds.
     - The robot lane now has three seeds per arm from F2. Averaging per-demo scores across seeds is the attribution analogue of the cross-seed SAVE disagreement running in `rotation-early-20261004` (Part 2).
   - **(c) The filter-versus-random test.**
     - Bergson's `validate --method filter` removes the top fraction and compares the change against random removals of the same size.
     - The robot lane already ran this design: `sg_filter_249` scored 9/80, `rand_filter_249` 7/80 and `full_300` 15/80 (FACT, `~/.hermes/evidence/host-ports-20261003/groot_filter/REPORT.md:7-9`, sha256 `7d950734…a06e`). LDS cannot be computed on the robot side, because there is one random subset per seed, not a bank of 100.

## Boundary conditions

- Every Bergson number is from causal language models and the authors' own benchmark. No study in this vault replicates it independently.
- Bergson's leaderboard and paper disagree on absolute LDS values; they use different recipes.
- P7 is active (`p7_bergson/NOTES.md:3`: app `learn-p7-bergson-20261004`, sha256 `3d536cf6…e700`). Its results will supersede the inferences in items 1-3.
- BIF is not in Bergson (`examples/compare_wikitext/lds_tables.py:33,62`). The one first-party robot BIF record, [[EXP-LRN-BIF-QUERY-WIDE]], is an executed bounded negative on π0.5 RoboMIND. P7's S3B is on an LLM, so it does not test robots.

## Verdict

This is a retrieved evidence pattern, not consensus. Bergson is a strong LM-only toolkit. The LLM lane's plan to exhaust it is already written and running. For robots, its value is three transferable ideas, of which only (a) is new and costs no GPU. It does not offer a drop-in method.

## Vault gaps found

The methods Bergson implements have no canonical notes here: MAGIC `2504.16430`, TrackStar `2410.17413`, EK-FAC `2308.03296`, TRAK `2303.14186`, LESS `2402.04333` and ASTRA `2507.14740`. Each exists only as an identifier candidate. This matches the TRAK and LESS gaps listed in `crossref-missing-20261004/SYNTHESIS.md`.

## Audit trail

- **Corpus snapshot:** `corpus-92b04db81c08890e2d3e26df`.
- **Search queries:** FTS `"bergson"`, `"TrackStar"`, `"MAGIC"`, `"metasmoothness"`, `"2606.11660"`; content grep for `bergson|TrackStar|EK-FAC|ekfac` across `~/dev`; host_ports and evidence grep for `bergson`.
- **Original paths reopened:**
  - every path above, at the stated lines;
  - the Bergson PDF v4, via a layout extraction plus a reading-order extraction;
  - the repo docs and the code at `5f0a408`.
- **Equivalence check:** `diff -rq` of upstream `5f0a408` against `bergson_ref` showed no differences.
- **Quotations verified:** every quotation in [[PPR-DOI-456155BAA051BD30]] was checked against the reading-order extraction. "open-source" is hyphenated across a line break in the PDF.
- **Independence:** Bergson and [[PPR-DOI-039CB18BAFC29D89]] share five authors, so they count as one group.
