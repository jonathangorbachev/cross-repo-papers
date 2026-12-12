---
type: curated-snapshot-receipt-correction
corrects: "[[Curated Snapshot Receipt Bergson 20261004]]"
corrected_file_sha256: 0e7e64c4f0c0af36dbef4019ce481c2a50d9b43ac27e61e4aa9d9b89da6a1f9f
---

# Correction (2026-10-05) to the Bergson curated snapshot receipt of 2026-10-04

Pointer: line 31 of [[Curated Snapshot Receipt Bergson 20261004]] writes the file-URI scheme prefix inside code formatting, so the prefix is immediately followed by a backtick.
`scripts/verify_vault.py` treats that prefix followed by any non-space characters as a local link, so the receipt line registers as one unresolvable link whose target is two slashes and a backtick.
The original receipt is left unchanged, so `verify_vault.py` now reports 9 missing links: the 8 pre-existing ones and this one. It is not a broken reference to any file.

Checked on 2026-10-05 with `python3 scripts/verify_vault.py --vault .`: missing_count 9, of which 8 are in `sources/repositories/9d-reasoning.md` and `papers/PPR-DOI-A7A51EAFEBD87557.md` (deleted 9d-reasoning run paths), and 1 is the receipt line above.
This note does not write the prefix itself, so it adds no unresolvable link.

Revision (2026-10-05, same day): the first version of this note quoted the prefix literally twice and so added two unresolvable links itself; [[Curated Snapshot Receipt Manifold Steering 20261005 Successor]] records both versions' hashes.
