---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E99AF212033BB9A8
title: "Red-TTT: Test-Time Training for Automated Jailbreaking Large Language Models"
authors: ["Tongyan Hu", "Hao Li", "Xiaogeng Liu", "Ruida Wang", "Zhengyu Liu", "Shuyao Xu", "Ning Zhang", "Ziyang Li", "Yinzhi Cao", "Bryan Hooi", "Chaowei Xiao"]
year: 2026
doi: "10.48550/arxiv.2610.05282"
doi_type: arxiv-repository-doi
arxiv: "2610.05282v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.05282"
latest_url: "https://arxiv.org/abs/2610.05282"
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
categories: ["cs.CL", "cs.CR"]
primary_category: "cs.CL"
digest_date: October 6
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "97981db5581087734985854429ba20e199264dea17d2b436f2b7b383baa8f3e6"
datacite_json_sha256: "cbe36983c18aae247da8cdace1e60ddc1c88c6d6f0e0a68fd2846ec096107166"
arxiv_abs_html_sha256: "1dac06f6aa83930bc7d5de721051244c77f5251eefb66a5a56c115ec67444d2f"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# Red-TTT: Test-Time Training for Automated Jailbreaking Large Language Models

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label.
> The paper text, tables, figures, methods and results have **not** been audited for this note. The digest row is
> user-supplied triage by the digest author, not evidence and not a quotation from the paper. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- Digest date: October 6; section: AI safety and alignment; priority: P1; review depth: targeted full text by digest author
- Digest title: Red-TTT: Test-Time Training for Automated Jailbreaking Large Language Models
- Digest status/evidence cell: New; v1; targeted full text
- Digest finding: Red-TTT improves mean HarmBench attack success from 55.9% to 72.4% across 12 configurations at 120 attack generations per behavior, resetting the attacker adapter and optimizer between behaviors. ([arXiv](https://arxiv.org/html/2610.05282v1)) Independent Gemini judging retains positive ZeroShot gains but compresses them: on Llama-3-8B the stricter unsafe-relevant-useful rubric gives 25.5% for frozen Best-of-N versus 31.0% for Red-TTT. ([arXiv](https://arxiv.org/html/2610.05282v1)) Live input-guard and unseen-victim tests retain some gains, but these appendix panels use classifier-only ASR and one transfer direction ties at 7.5%. ([arXiv](https://arxiv.org/html/2610.05282v1))
- Digest relevance and boundary: The shared initial attacker and frozen Best-of-N control isolate adaptation at matched attack-generation count, not matched total compute or API use: StrongREJECT reward evaluation re-prompts the victim and adds inference beyond attack generations. ([arXiv](https://arxiv.org/html/2610.05282v1)) The reward and headline evaluation share HarmBench, so independent judging is essential; the claimed 17-fold frozen-sampling comparison applies only to ZeroShot on Llama-3-8B, and seed uncertainty is not reported in the inspected results. ([arXiv](https://arxiv.org/html/2610.05282v1)) This motivates budgeted adaptive re-attacks for defenses, not a universal attacker ranking; replay, reward and update ablations are coupled, and the baseline-failure hard set is selected by a particular finite frozen run. ([arXiv](https://arxiv.org/html/2610.05282v1))

The digest's finding and boundary cells are frozen user-supplied triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.05282
- Versioned PDF: https://arxiv.org/pdf/2610.05282v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-04.xml` (SHA-256 `97981db5581087734985854429ba20e199264dea17d2b436f2b7b383baa8f3e6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.05282 (captured bytes SHA-256 `cbe36983c18aae247da8cdace1e60ddc1c88c6d6f0e0a68fd2846ec096107166`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 162

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

