# Late source-only review of paused replication work

This is an asynchronous review result from the earlier replication task, received during September25 digest curation. It does not authorize coding, integration or experiments in the current vault task.

Delegation: deleg_ea1178f7. Review scope: SPEC only, full frequency-conditioned exposure-control primitive plus narrow weight-value guard. Reported verdict: SPEC FAIL. The weight guard itself passed source review.

Reported material gap: runtime_schedule_controls_v3/gpdf/schedule_controls.py passes large integer token lengths to the frozen matching helper through an interface that converts them to floating point; per-frequency exact token totals are recorded but not required to agree, while only the full schedule token total is gated. Opposite group discrepancies can cancel over repeated exposure. Reviewer locations: schedule_controls.py:546-548,612-615,650-652 and controls.py:585-593. Its proposed counterexample is source-derived and UNEXECUTED, not a parent-reproduced numeric result.

The earlier 551-test parent pass remains a real local test result, but it is insufficient for SPEC acceptance. No QUALITY pass, runtime integration, native evaluation, scientific efficacy or full-study certification follows. No code was changed or run in response during this curation task. Original first-party files and the pending-state parent receipt are preserved read-only; this dated addendum records the later review chronologically.

Reviewed source SHA256 reported by reviewer: a1dc14d67b60234e1cf67294903791df0c11ba5a06ad1b5b4958e22ed16334d4. This addendum does not independently re-execute or rehash that review.

Reading-map relevance remains unchanged: distinguish local matching/test results from admitted execution; preserve exact data/weight/token schedules and continuation conditions. This is not evidence against any imported external paper.
