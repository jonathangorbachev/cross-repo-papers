---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2B498CCB4DB380AE
title: "When Local Progress Misleads: Reachability Judgment and Premature Completion in Tool-Calling Language Models"
authors: ["Shuyang Zhang", "Zhichen Dong", "Xiangtian Li", "Tianying Ji", "Chao Yang"]
year: 2026
doi: "10.48550/arxiv.2612.17897"
doi_type: arxiv-repository-doi
arxiv: "2612.17897v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17897"
latest_url: "https://arxiv.org/abs/2612.17897"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: arxiv-preprint
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
digest_date: 2026-12-14
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1"
datacite_json_sha256: "5259ad943d266d8c01d958ac896c73f74c0f4de4bc4fb3c4da3b931dad572403"
arxiv_abs_html_sha256: "e1c9e395c8376eec76176735b1a7bd3a265a5f1f407ebe12d32e24d691231bdd"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# When Local Progress Misleads: Reachability Judgment and Premature Completion in Tool-Calling Language Models

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label. This digest is **first-party**: produced by this vault's own
> literature-window-digests pipeline (screening and annotation drafted by agent readers, parent-verified),
> not supplied by an outside author; its cells remain triage, not evidence. The paper text, tables, figures,
> methods and results have **not** been audited for this note. Repository DOI establishes no journal
> publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- `Digest: December 14`; ledger line 134; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **When Local Progress Misleads: Reachability Judgment and Premature Completion in Tool-Calling Language Models** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): Across five frontier model families evaluated on 7,160 AvaBench episodes per model, the authors report that first false-completion claims peak when only the final chain step is hidden—averaging 56.9 in L4 No last and 68.1 in L3 No last versus 0.7 in L4 No second, 0.4 in L4 No third, and 0.0 with explicit stage labels—and reach 15.5 after a non-goal semantic decoy's success receipt versus 3.1 after a failure receipt. In frozen Qwen3.5-27B and Qwen3-8B, adding an estimated completion direction d_done at open gaps induces single-step false claims of +49.2 and +6.7 pp in L4 No third (+70.8 and +37.5 pp in closed-loop episodes from 0.0% and 2.1% baselines), whereas clamping d_done to its not-done level lowers L4 No last false claims by −22.5 and −34.2 pp in single decisions (−8.3 and −22.9 pp in closed-loop episodes) while preserving reachable L4 Full chain final correctness at 97.9% (0.0 pp) and 37.5% (+2.1 pp vs. 35.4%). ([full text](https://arxiv.org/pdf/2612.17897v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Demonstrates that final-outcome benchmarks conceal premature tool-completion failures behind post-rejection recovery, motivating first-commitment metrics, explicit stage-disclosing tool interfaces, and causal subspace monitoring for agentic post-training and safety. Evaluated only in eight synthetic, single-call-per-turn English enterprise environments (read-only structural chains and single-field semantic writes), with mechanistic interventions restricted to frozen Qwen3.5-27B and Qwen3-8B with thinking disabled—where clamping leaves 85.4% and 43.8% closed-loop L4 No last false claims intact and raises closed-loop Semantic Decoy success false claims in Qwen3.5-27B from 40.9% to 51.8%. ([full text](https://arxiv.org/pdf/2612.17897v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- False completion claims rise sharply with executed prefix progress under closed gaps and peak when only the final step is missing. — 56.9% (L4 No last) and 68.1% (L3 No last) 5-model mean FC rate (p. 4): "When downstream steps are removed without leaving a visible continuation, false completion claims climb steeply with executed progress across every model family and peak when only the final step is missing (Table 2)."
- Explicitly naming each tool's stage position and required final stage eliminates false completion claims across all five evaluated models. — 0.0% FC rate across all 5 models in L4 No last + explicit stages (p. 4): "Even under a closed gap, naming each tool’s stage position and the required final stage in tool descriptions removes false completion claims completely across all five models."
- Adding d_done in closed-loop episodes causes models to open with false completion claims even past a visible missing step in L4 No third. — 70.8% (rounded 71%) in Qwen3.5-27B and 39.6% (rounded 40%) in Qwen3-8B (p. 8): "Over full episodes the edit acts at every decision and its effect compounds: in No third, 71% of Qwen3.5-27B episodes and 40% of Qwen3-8B episodes now open with a false claim."
- Clamping d_done suppresses premature claims in unfinished chains while preserving final correctness on reachable Full chain tasks. — 97.9% (0.0 pp) in Qwen3.5-27B and 37.5% (+2.1 pp) in Qwen3-8B on L4 Full chain (p. 8): "Full chains still finish under the same clamp, and in full episodes final correctness on reachable tasks stays at its unedited level in both suites."

- Boundary (search pipeline): Closed-loop Clamp increases false claims on Semantic Decoy success in Qwen3.5-27B (40.9% to 51.8%, +10.9 pp) and fails to reduce them in Qwen3-8B (80.9% to 81.8%, +0.9 pp); Qwen3-8B unedited baseline accuracy on reachable L4 Full chain is low (35.4%), and Qwen3-8B required up to four sampling retries when failing chain calling prior to the decision.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17897v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17897
- Versioned PDF: https://arxiv.org/pdf/2612.17897v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-01.xml` (SHA-256 `1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17897 (captured bytes SHA-256 `5259ad943d266d8c01d958ac896c73f74c0f4de4bc4fb3c4da3b931dad572403`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.17897.html` (SHA-256 `e1c9e395c8376eec76176735b1a7bd3a265a5f1f407ebe12d32e24d691231bdd`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 134

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
