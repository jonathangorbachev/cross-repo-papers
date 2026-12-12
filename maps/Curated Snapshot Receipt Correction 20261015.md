---
type: curated-snapshot-receipt-correction
corrects: "[[Curated Snapshot Receipt]]"
corrected_file_sha256: a612895a874ebb6185334a9e770482317ecbdab8d7f495c8a80d1e1522ef6244
corrected_json: generated/curated-snapshot.json
corrected_json_sha256: ee0305ca26ddcea5bc3fb24cb375c2e9081bc600732faf09b5902fbe68e0d91f
---

# Correction (2026-10-15) to the main curated snapshot pointer files

Pointer: the vault's main curated-snapshot pointer, `generated/curated-snapshot.json` and [[Curated Snapshot Receipt]] (`maps/Curated Snapshot Receipt.md`).
During the small-to-large crossref curation of 2026-10-15, the host session ran `python3 scripts/curated_snapshot.py --vault .` in place, to reproduce the import's snapshot id.
That script rewrites both pointer files. The import had deliberately left them alone and written a dated successor instead, [[Curated Snapshot Receipt Crossref Small To Large 20261015]].

| file | sha256 before | sha256 after (current) |
|---|---|---|
| `generated/curated-snapshot.json` | `79e343953c2641e46ba1ddc1097e192fdbf3783758478694290a47b4c1f707a2` (id `curated-d6f0dc0cc687b1c8cf99099b`) | `ee0305ca26ddcea5bc3fb24cb375c2e9081bc600732faf09b5902fbe68e0d91f` (id `curated-5fcac1703c53c45334aff58e`) |
| `maps/Curated Snapshot Receipt.md` | `e5597cff42ddad4d40b3763f2923121043fe26ce974901cacbee20658c27f5a2` | `a612895a874ebb6185334a9e770482317ecbdab8d7f495c8a80d1e1522ef6244` |

Edit reason: none. The overwrite was an unintended side effect of a verification run, not a curation decision.
Both files are left exactly as they now are. This note does not restore or edit them.

The earlier bytes are not recoverable. Both files were uncommitted working-tree edits, and no byte-identical copy is known.
The earlier id is still on record: `curated-d6f0dc0cc687b1c8cf99099b` is the id in [[Curated Snapshot Receipt Arxiv Digest 20261001-20261002]] and in `generated/curated-snapshot-arxiv-digest-20261001-20261002.json`.
[[Curated Snapshot Receipt Bergson 20261004]] records that a pre-edit whole-layer re-hash reproduced that id and that the pointer files were left alone at that time.

Since then: a user-approved follow-up the same day added one paper note (`2305.13169`) and this note to the curated layer.
The pointer files therefore now describe the layer as it was at `curated-5fcac1703c53c45334aff58e`, one step older than the current layer.
The current layer is recorded in [[Curated Snapshot Receipt Crossref Small To Large 20261015]] and its dated JSON.

## Cross-checks actually run

Checked on 2026-10-15 by the import session that writes this note:

- Current sha256 of both files: `ee0305ca…0d91f` and `a612895a…f6244`, as in the table. The JSON's `curated_snapshot_id` is `curated-5fcac1703c53c45334aff58e`. Both files have a modification time of 2026-10-15 16:31:56 local time.
- The import's own final check ran shortly before the overwrite. It printed the 20-hex-digit prefixes `79e343953c2641e46ba1` (JSON) and `e5597cff42ddad4d40b3` (receipt), which match the before values above.
- Git `HEAD` holds different bytes for both files. The JSON has sha256 `7f5cfc8ff83b9eac70b661635516640351c98405515bae25ff2e02b019caa760` (id `curated-99baa305d8325e628008c21e`) and the receipt has `d8a300bcb6f8fa4d4b5c3dbdbc2375a286a40b5391d114ed718289b6e7f80b1a`. `HEAD` is therefore not a copy of the overwritten versions.
- Before the overwrite, the import's in-memory rebuild (`build_curated_snapshot`, no writes) produced `curated-5fcac1703c53c45334aff58e` over 1,850 files. That is the id the host's in-place run then wrote, a positive cross-check of the import's dated snapshot.
- A text search of the vault finds `curated-d6f0dc0cc687b1c8cf99099b` in the two dated 20261001-20261002 receipt files, in the October 1–2 coverage receipt and its correction, and in the Bergson receipt.

Reported by the host and not re-run here:
- the before value of the JSON's id;
- the full before sha256 values;
- the absence of a copy among unreachable git objects and local Time Machine snapshots.

The source of these host-reported facts is `CURATION_NOTES.md` in the crossref working folder of `9d-learnability-research`.
