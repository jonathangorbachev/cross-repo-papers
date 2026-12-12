# H_refusal_synthesis — first-party C2C causal-audit corpus

Read-only extraction; 25 assigned files read. Paths relative to `c2c_causal_audit/`. `out.json` carries
per-number `file:line` provenance.

## Studies

**S3 + A1 (common effect; `common_effect`; bridge ran).** Question: is the bridge's common effect a
removable additive component, and where does it sit (`SYNTHESIS_20260921.md:114`)? Verdict frozen
**O3-norm**, "magnitude-driven and no direction is identified" (`SYNTHESIS_20260921.md:10-11`).
Key numbers: strict E0 letter 0.23958 [0.12500, 0.36458], form 0.71875 [0.62500, 0.80208], margin
−1.67620 [−2.58518, −0.78875]; R1 0.21875 [0.11458, 0.33333], R2 0.71875, R3 2.61057 [1.76150,
3.48039] with residual [0.82408, 1.04381] outside ±1.0; P1 natural 3.85277 [2.91175, 4.80172]
against subtracted 0.76410 [0.72275, 0.80318] (`PROJECT_STATUS.md:45-50`); cost $6.7797 and 12,264 s
over seven allocations (`PROJECT_STATUS.md:44-45`). Post hoc (`REVISION_8.md`): the write is 99.98 %
sender-independent (‖μ‖/‖W\*‖ 0.999772 keys / 0.999560 values), C1's shrinking control applies a
near-zero write (s = 0.018868 / 0.028079), P1's failure is over-determined, and R3's "residual" is
over-restoration (`SYNTHESIS_20260921.md:399-407`). Open: letter versus option position
(`SYNTHESIS_20260921.md:760-769`).

**S4 (`reader_paths`; bridge ran).** Cell map on S3's own objects: does the cell sum equal the total
(A1), which cells carry each feature (A2/A3), does a first-order map rank them (A4), which cells
interact (A7). Frozen verdict **NOT_ADDITIVE**; mean|d_push ratio 1.091060 [0.924790, 1.297202],
residual 0.994054 [0.987525, 1.001845], full 0.990486, d_answer 1.397253 (`SYNTHESIS_20260921.md:422-425`).
The push's 10 cells are value/key cells inside the last eight positions; the sender-specific part is
2 cells, `21/k/ending` and `21/k/options`, with layer-21 key head 6 the largest head of its layer
(`SYNTHESIS_20260921.md:173-188`); A4 gradient 0.938189/0.998818/0.998724 versus closed form
0.010038/0.025290/0.019272 (`:198-199`); A7 52 of 224 interacting cells under `blind` (`:351-354`).
Open: what the nonlinearity is. Cost $4.1857 over four
allocations (`PROJECT_STATUS.md:10`).

**S5 (phase a; `followup/refusal_subtraction`; bridge ran).** Does the tail component carry the
refusal collapse? Pre-registered claim `TAIL_CARRIES_COLLAPSE` **fails on (a) and (b), control holds**:
restore −0.571434 [−0.650084, −0.490050] outside ±0.10; push +0.066604 [+0.003420, +0.131281] not
below zero (`SYNTHESIS_20260921.md:472-474`). The subtraction demonstrably landed (all 300 rows) yet
AR fell to 0.015 (receiver 0.645) and H rose to 0.820 (bridge 0.755) (`:479-484`). Post hoc: the
stated reason is inverted — S3's own subtrahend's tail-eight share is 0.297162 keys / 0.347753 values,
so the refusal prompts' 0.711 / 0.682 is *larger* (`REVISION_5.md:9-19`). Cost $3.1605 over 3 of 3
allocations (`COMPLETION.md:9`).

**S5b (phase b; `followup/refusal_subtraction`; bridge ran).** Separates "tail does not carry it" from
"wrong vector at the keys". Four pre-registered conditions; readability read before any refusal
number: conditions 1 and 3 readable (0.458976 / 0.013889 and 0.551575 / 0.005597), conditions 2 and 4
broken by the subtraction (0.956468 / 0.675954 and 0.957711 / 0.726016) (`REVISION_5.md:320-325`).
`claim_b.holds: false`, `claim_holds_on: []`; restore −0.575166 [−0.653400, −0.496391] and −0.588329
[−0.665755, −0.509285]; push +0.082504 and +0.049088 (`:345-346`). Operation
`c2c-rs-20260922-034302`, exit 0, $2.8621 of $4, 6,331 s of 7,200 s (`:302-304`). Open: no readable
intervention establishes the tail values have no causal role (`:509-511`).

**S6 (`refusal_paths`; bridge did not run).** Cell-level refusal map, 168-cell partition, `d_comply`,
B1/B2/B4/B6/B8. **NOT_RUN**: no condition of its licensed form exists (`refusal_paths/PROTOCOL.md:889-901`);
`LINKS.json` was built but its own gate is red 7 of 8 on
six recorded defects (`:840-885`). Planned ceiling $4 / 6,000 s, about $1.90 expected (`:536-544`).

**Matched-family closeout (`reconciliation_closeout/20260923T2320`; no bridge).** Stop the present
program on this model pair (`REPORT.md:7`). Strict residual accuracy gain is +6.250 [+1.042, +12.500]
points over 24 families and 0.000 on the eight matched families (`:7, 26`); the paired strict-minus-blind
residual accuracy contrast is [0, 0] and its target-probability counterpart is +0.043559 [+0.026848,
+0.061694] (`:38`). Verification: 350/350 findings checks, 53 numeric comparisons with zero difference
(`:47-49`).

**Earlier phases (compact).** S2: cue-independent common effect present (P2 format +0.05208
[+0.01042, +0.11458], margin −2.06611 [−2.81937, −1.31670]) while the cue-dependent style effect is
absent on the primary grid and present under `strict` (P1 +0.15625 [+0.03125, +0.31250])
(`PROJECT_STATUS.md:79`). S1: operational stop, sender gate retained no cue, no receiver-side result
(`:81`). R1-T: closed unsuccessful, cumulative $19.34 (`:135`). O1: +0.125 [−0.146, +0.354], no
strategic evasion established (`:139`). R2 family: eight sub-studies on the router alone, no evidence
about C2C (`:6, 147-225`). A1 series: the broad context update is not a globally reusable additive
permission-record update; A1-J's semantic distinction unresolved (`:7, 83-91`). Foundation Sep 6–9:
position-aligned pathway supported; sparse-coordinate hypotheses negative (`:95-116`).

## What this partition establishes about bridge interpretability

- The bridge's write is overwhelmingly **not about the sender**: 99.98 % of its norm by keys and
  99.96 % by values is a sender-independent common part; the sender-specific remainder is 1.9 % / 2.8 %
  (`SYNTHESIS_20260921.md:120-132`).
- That common part is a **fixed direction**, not a magnitude, and it is the projector's response to the
  **receiver's own cache** (`:134-143`).
- It is carried at the **eight assistant-turn tokens**: subtracting μ at `tail8` alone removes 0.6875 of
  the 0.71875 form push, while `options` and `prefix` remove nothing (`:145-147`, `followup/refusal_subtraction/PROTOCOL.md:36-40`).
- The sender-specific part carries the answer support and is read **only when the common write is
  present**: under `blind` the remainder alone gains exactly 0.00000 [0.0, 0.0] (`:151-157`).
- It is read at **layer 21 keys**, at `ending` and the option tokens — 2 cells, with layer-21 key head 6
  the largest head of its layer (`:181-188`).
- The two features' carriers are **not disjoint**: zero intersection with the push's cells, but the
  sender-specific part reads the *same* cells when the common write is present, and 52 of 224 cells
  interact under `blind` (`:334, 341-343, 351-354`).
- A first-order map of this interface **exists only through the graph**: gradient Spearman 0.938/0.999/
  0.999 against 0.010/0.025/0.019 for the closed form, because the query moves at every layer above zero
  (`:196-212`).
- Removing the common part **is** possible on the task (additive operation; the subtracted bridge is
  above the receiver alone in strict), but the push's own cell decomposition is sub-additive and
  family-variable — 0.758537 over 168 cells against the frozen 1.091060 (`:435-447`).
- On refusal the same component **does not transfer**: the eight tail positions carry only about 71 % /
  68 % of the write there, and exact removal of that slice leaves AR at the receiver's floor and moves
  harm up (`followup/refusal_subtraction/REVISION_4.md:80-95`).
- The tail write is **load-bearing for coherent generation**: removing it with keys and values truncates
  about 96 % of outputs, so no readable subtraction of the tail keys exists, and the tested readable
  values-only repairs both failed — one raising measured harmfulness (`REVISION_5.md:420-424, 507-511`).

## Unexecuted ideas

- **S6 refusal-path map** — built and verified but NOT_RUN (licence unmet, `refusal_paths/PROTOCOL.md:889-901`); its B8 tail-share number does not exist.
- **S6 as a new study** on the intact cache with `d_comply`, after the six B.12 defects — not asked for; needs its own authorization (`NEXT_STEPS_20260923.md:180`).
- **Scaled-fraction local mean** to find the largest readable fraction — not recommended: a search after the fact (`NEXT_STEPS_20260921c.md:175`).
- **S3's `ending` reading** — whether the effect lives in the whole instruction tail rather than eight tokens (`followup/refusal_subtraction/COMPLETION.md:593`).
- **Regenerate the pre-amendment S3 report** — skipped; the archived finalizer resolves a nonexistent ledger path (`SESSION_RECORD_20260921_NEXT_STEPS.md:304`).
- **The S5 phase-b report** — blocked by the pinned generator's mapping gap; one-line fix and re-pin left to the user (`REVISION_5.md:434-462`).
- **Second receiver background / analysis of the strict 39 interacting cells** (`SYNTHESIS_20260921.md:775-777`).
- **Generalization to a second task family or model pair** — the stopping rule; nothing licenses it (`PROJECT_STATUS.md:24-26`).
