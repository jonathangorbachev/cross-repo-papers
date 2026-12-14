---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E689F894AEC9B9CB
title: "A Unified Approach to Risk-constrained Reinforcement Learning"
authors: ["Kai Ren", "Tingting Ni", "Maryam Kamgarpour"]
year: 2026
doi: "10.48550/arxiv.2612.07728"
doi_type: arxiv-repository-doi
arxiv: "2612.07728v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07728"
latest_url: "https://arxiv.org/abs/2612.07728"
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
categories: ["eess.SY"]
primary_category: "eess.SY"
sweep_id: sweep-20261213-saferl-latest
sweep_track: "Risk-Constrained & Spectral Risk RL"
reported_venue: "Dec 2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b4c0cf46e3568cc651ccf35e81e291a905c067d8dd00a504462aaa5dfaa96e1c"
datacite_json_sha256: "ec4e02b1b1726ef7ad7f50481d53e8589b9f835c6e90442ddc6631c4b90c0b82"
arxiv_abs_html_sha256: "b8eb54ca1942634a610b51dfe3b442a04430b659ac37e008ec523caf32cb3e10"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-saferl-latest
tags: [paper, external-literature, sweep-20261213-saferl-latest, safe-rl, metadata-only]
---

# A Unified Approach to Risk-constrained Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.07728v1` (published 2026-12-04, updated 2026-12-04; live abs label `v1`; primary category `eess.SY`).
- **Sweep track:** Risk-Constrained & Spectral Risk RL (Dec 2026 preprint).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We consider reinforcement learning in finite-horizon Markov decision processes under risk constraints. We show that any spectral risk-constrained problem can be conservatively reformulated as a standard constrained Markov decision process on an augmented state. In particular, we show that any spectral risk constraint with a finite-step spectrum can be reformulated as a constraint on an expected cost, and any other spectrum can be conservatively approximated by a finite-step spectrum. The approximation error vanishes as the number of steps goes to infinity. We illustrate the framework and compare the policies trained with different risk constraints on a robot navigation case study under actuation uncertainty.

## Triage summary (abstract-level; NOT full-text audited)

- Unified framework conservatively reformulating any spectral risk-constrained finite-horizon MDP as a standard CMDP.
- **Collection index:** [[papers/sweep-20261213-saferl-latest/README|Latest SafeRL Papers (Nov 23 – Dec 10, 2026)]]
- **Related SafeRL synthesis:** [[SYN-SAFERL-LANDSCAPE-20261211]]
