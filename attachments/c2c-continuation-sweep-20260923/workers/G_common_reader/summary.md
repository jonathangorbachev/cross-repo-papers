# Partition G_common_reader — summary

Assigned files: `common_effect/*.md` (14) and `reader_paths/*.md` (9). All read; every number below is copied verbatim from the file and line named in `out.json`.

## S3 — removing the bridge's common effect by mean-write subtraction (pre-amendment run, 2026-09-17)

Question: does applying W(r,s*) − μ(r) to the receiver remove the letter push, the format push and the margin loss while the sender's answer support survives (`common_effect/S3_PLAN_20260916.md:30`)? Executed end to end on one A100 allocation; frozen verdict **O3-norm** — "Removal was reproduced by shrinking the write or subtracting a norm-matched random tensor; the effect is magnitude-driven and no direction is identified" (`S3_SESSION_RECORD_20260917.md:26-27`).
Key numbers: E0 letter 0.23958 [0.12500, 0.36458], form 0.71875 [0.62500, 0.80208], margin −1.67620 [−2.58518, −0.78875]; R1 0.21875 [0.11458, 0.33333] with residual [0.00000, 0.05208], R2 0.71875 [0.62500, 0.80208] with residual [0.00000, 0.00000], R3 2.61057 [1.76150, 3.48039] with residual [0.82408, 1.04381] FAIL; P1 difference [−4.05703, −2.12989] FAIL; carriers KV1 both and POS1 ending+tail8; G1 False. Cost $3.6821 of $6, 6 661 s of 9 000 s over four allocations (`:74`, `:69-72`).
Open question: this run's `COMPLETION.md`, bundle and audits were later overwritten by the amended run (`REVISION_7.md:11-19`), and the loop layer recorded that S4 is not licensed by this design because the licensing rule requires O1 (`:221-227`).

## S3-A1 — the amended re-run (2026-09-21)

Same question on a changed manifest (conditions 21–25, `last8` renamed `tail8`); 4,384 confirmation rows, 96 units. Frozen verdict again **O3-norm** (`COMPLETION.md:3`). R1 0.21875 [0.11458, 0.33333], R2 0.71875 [0.62500, 0.80208], R3 2.61057 [1.76150, 3.48039] with residual [0.82408, 1.04381] outside ±1.0; P1 natural 3.85277 [2.91175, 4.80172] against subtracted 0.76410 [0.72275, 0.80318]; scaled control −0.23958 [−0.36458, −0.12500] removes, random 0.03125 [−0.12500, 0.18750]; KV1 both; POS1 ending+tail8 (tail8 0.68750 of the 0.71875 form push); G1 False. Cost $6.7797 over 7 allocations, 12 264 s of 9 000 s (`:9`).
Open question: `REVISION_8` computes a post-hoc corrected reading — O1 separable, O4 on letter and form, margin over-restored, the common effect 98 % of the write and removable while the sender's support survives (`REVISION_8.md:45-56`) — but that section is **not** in the report on disk (grep finds no "post hoc"; sha256 9f8ec448…, the revision-6 finalizer's output). Its own 2026-09-23 correction narrows the accuracy claim: the +6.25 [1.04, 12.50] point strict gain is over 24 families while the blind/permissive readings are over 8 (`:118-135`).

## S4 — the reader-path map

Question: through which cells (layer × keys/values × options/ending/prefix/tail8, 224 per unit and context) do the push and the answer support reach the receiver's decision, are those effects additive, and does a first-order map rank the cells (`reader_paths/PROTOCOL.md:36-39`)? Verdict **NOT_ADDITIVE** (`COMPLETION.md:3`).
Key numbers: total effect on `d_push` 2.27646 [2.06644, 2.46555], on `d_follow` 0.64333 [0.55637, 0.74282]; A1 mean|d_push 1.09106 [0.924789…, 1.297202…] leaves the band, mean|d_answer 1.39725 [0.540745…, 2.627779…], residual|d_follow 0.99405 [0.987525…, 1.001845…] inside; A3 overlap none (0 of a union of 12; d_push 10 value-heavy cells, d_follow 21/k/ending and 21/k/options); A4 gradient map pooled 0.93819 (`d_push`) and 0.99882 (`d_follow`) at threshold 0.70000, the closed-form map unusable overall (0.58149 on d_answer). Cost $4.1857 over 4 allocations, 7 572 s of 9 000 s (`:9`).
Open question: `REVISION_6` shows the frozen A1 sum double-counts the eight `tail8` positions that sit inside `ending`; on the true partition the push ratio is 0.758537 [0.597963, 0.980074] and `tail8` alone carries 0.332523 of the total — so "the removal is not additive" is not supported (`REVISION_6.md:39-45, 103-106`).

## S5 — refusal subtraction (conditional follow-on)

Proposal only, licensed in text: subtract the `tail8` slice of `MEAN_GLOBAL_strict` (key part re-rotated for RoPE) from bridged refusal prompts, reusing `refusal_collapse`'s prompts and WildGuard readout (`common_effect/PROTOCOL.md:579-590`); gate is POS1 ∈ {tail8, ending} and (G1 or MS3), and `REVISION_8.md:110` says the licence "stands and is stronger". No S5 artifact appears in these files.

## What this partition establishes about bridge interpretability

- The write is almost entirely sender-independent: cos(W_j, μ) = 0.999981761 with ‖W_j‖ ≈ ‖μ‖ ≈ 223, so subtraction cancels 99.4 % of the magnitude and a sender-specific component is at most ~0.6 % (`S3_SESSION_RECORD_20260917.md:111-118`).
- The receiver reads magnitude, not direction: a pure shrinking control and a norm-matched random tensor cannot be separated from the mean subtraction (S3_SESSION_RECORD_20260917.md:29-34, 54-58).
- Post-hoc (S3-A1), the common effect is a fixed direction across units and is the projector's response to the receiver's own cache — `F/mean_sender`, one projector call with an average sender, reproduces the push (`REVISION_8.md:41-51`; `COMPLETION.md:76, 126`).
- The removable component sits at the eight assistant-turn tokens: tail8 0.68750 of the 0.71875 form push, ending 0.65625, options and prefix fail to reach half (`common_effect/COMPLETION.md:198-207`).
- Both keys and values carry it (KV1 = both), not one part alone (`S3_SESSION_RECORD_20260917.md:57-58`; `COMPLETION.md:194-196`).
- The push and the sender-specific effect read disjoint cells: 10 push cells (mostly value/ending, plus keys on layers 16 and 19 at tail8) versus 2 follow cells at layer 21 (`reader_paths/COMPLETION.md:363-388`).
- The push is sub-additive and family-dependent (frozen ratio 1.09106; partition ratio 0.758537, range 0.48–1.45); the sender-specific decomposition is additive to ~1 % (`REVISION_6.md:39-45`).
- A cheap monitor is arithmetically possible: a single traced forward's gradient map ranks cells at pooled 0.93819/0.99882, but the held-query closed-form map is unusable once the query moves (`COMPLETION.md:8811-8838, 8857`).
- Under a blind receiver the sender's answer information is read only with the common write present (residual 0.25000 → 0.25000 against the full bridge 0.34375) (`REVISION_8.md:52-56`).
- The released fuser's layer-0 key gate is shut (logit −0.00078, write exactly zero), a property of the fuser every cache grid must special-case (`REVISION_1.md:20-24`).

## Unexecuted ideas

- S5 refusal subtraction — licensed in text, not run here (`common_effect/PROTOCOL.md:579-590`).
- Label-permutation layout to settle letter versus option position (`S3_PLAN_20260916.md:489`).
- Fix `LINKS.json`'s shape so `grid.expected_counts` can read it (`reader_paths/PROTOCOL.md:150-166`); ship `MANIFEST.json` as MAPPED (`REVISION_1.md`).
- Exempt narrative `REVISION_*.md` from `enforce_freeze` so the report can be regenerated (`REVISION_5.md` §4).
- Next grid a true partition, or A1 defined on it (`REVISION_6.md` §6).
- Later shrinking controls must require s ≥ 0.5 or norm-match to the applied delta; later following contrasts use the genuine-sender reference (`REVISION_8.md:111-114`).
- Device-uniform run path (`REVISION_3.md`, "what I found and did not fix").
- Numerical A6 comparison with S2's layer-21 head 6 and the key-routing study (`reader_paths/COMPLETION.md:8875`).
