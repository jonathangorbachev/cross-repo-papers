---
type: curated-snapshot-receipt
generated: true
curated_snapshot_id: curated-49c3a3c8af7c4e53ae181fde
corpus_snapshot_id: corpus-92b04db81c08890e2d3e26df
status: content-addressed-uncommitted
---

# Curated Snapshot Receipt — Bergson curation, 2026-10-04

Manifest: `generated/curated-snapshot-bergson-20261004.json` (1071 Markdown files hashed).

Operation: user-nominated addition of arXiv 2606.11660 (Bergson) plus a review of github.com/EleutherAI/bergson (commit `5f0a408fefc0066df0becd47fb95b8e08ea11bb5`) and bergson.readthedocs.io. Branch `curate/bergson-20261004`.

Pre-edit whole-layer re-hash reproduced the recorded id `curated-d6f0dc0cc687b1c8cf99099b` (1067 files), so the layer was unchanged before these edits. The live `generated/curated-snapshot.json` and `maps/Curated Snapshot Receipt.md` were deliberately not overwritten.

Attachment group `attachments/bergson-20261004/` (22 captured files + manifest), `MANIFEST.sha256` sha256 `1971ea5a1d1af47399d6292a0aaa14b9fa59006619350b4f8e4719750422309d`; manifest self-check passes.

Edited or created files, checked against this manifest by exact SHA-256:

| path | sha256 |
|---|---|
| `papers/PPR-DOI-456155BAA051BD30.md` | `08d028e04a934c06c4880f80ce60483b7e4448fead182e424bfdf672b117dcfa` |
| `claims/CLM-DOI-456155BAA051BD30-GPT2-WIKITEXT-LDS-ORDER.md` | `4d15151e376a4db5d1c33dd2c296c3e5c4e17017bcbe67207d5834f0de1bbcbc` |
| `syntheses/SYN-BERGSON-LIBRARY-AND-9D-PIPELINES-20261004.md` | `1a8ceb6b21f3494caa24d20e4aed114276b2ac7d0074d4387fe31ae4735a709c` |
| `papers/README.md` | `12b701f267a8929ad4bdc78c58b87d15adcd901394b0a4b36da2f8ccbff0639f` |
| `claims/README.md` | `88dd7b370a91b11c0ede45a2919d688fd232b30425a7a548241883d587700137` |
| `syntheses/README.md` | `9a74d6cd9185f34f0ef44eaa5159b4780691fd657d57f4b18f80e4575dccd2f5` |
| `maps/Literature Map.md` | `e0bc93bbbfed8101fa5662fd5c7f81a6de46c51287073cb388e3348cf5e1cfbc` |

Link check: `scripts/verify_vault.py` reports 8 missing `file://` targets, all pre-existing in unrelated notes (deleted 9d-reasoning run/benchmark paths); none are in the files above. All wikilinks in the files above resolve.
