---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F448AA4C3E3DB02D
title: "DexTouch-WM: Learning Action-Conditioned Tactile World Models from Human Touch for Dexterous Robot Manipulation"
authors: ["Yan Qin", "Yue Chen", "Wenwei Lin", "Shujia Liu", "Chuqiao Lyu", "Kailun Su", "Weiyang Jin", "Chenze Yu", "Ping Luo", "Wenbo Ding", "Tianxing Chen", "Renjing Xu"]
year: 2026
doi: "10.48550/arxiv.2609.20649"
doi_type: arxiv-repository-doi
arxiv: "2609.20649v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.20649"
latest_url: "https://arxiv.org/abs/2609.20649"
prior_arxiv_versions: ["2609.20649v1"]
identity_status: verified-arxiv+datacite-doi
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.CV"]
primary_category: "cs.RO"
digest_dates: ["2026-09-18", "2026-09-21"]
source_paths: ["https://arxiv.org/abs/2609.20649v1", "https://arxiv.org/pdf/2609.20649v1", "https://api.datacite.org/dois/10.48550/arxiv.2609.20649"]
source_index_hit_count: 0
representative_source_path: null
representative_source_sha256: null
arxiv_abs_html_sha256: "38e5d1f9b4154ae707b4937a09affeeb9e8a4da9a99b2d5c1adbca73b4941237"
datacite_json_sha256: "9a867c27cf36f6ea059d6e8e96ec489e71485af222eae17687a59a138a8632b7"
folded_digest_sha256: "164d13f1097ce5d51a6e382e32ed1fa3b272e76499c8a00ee17c5113c5e94061"
additional_digest_sources: ["[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921]]"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-19
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-folded-arxiv-digest
tags: [paper, external-literature, folded-arxiv-digest, metadata-only]
---

# DexTouch-WM: Learning Action-Conditioned Tactile World Models from Human Touch for Dexterous Robot Manipulation

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited.

## Current record status

The current arXiv record is active. Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Learning predictive models of contact-rich dexterous manipulation requires dense tactile interaction, but such data are costly to scale on real robots and remain tied to embodiment-specific sensors. We introduce DexTouch-WM, an action-conditioned world model that learns from scalable human touch to jointly predict future RGB observations and bilateral tactile dynamics. Our insight is that human and robot manipulation share transferable contact dynamics when their tactile observations and action spaces are made compatible. We deploy flexible piezoresistive arrays with a shared sensing layout on both human and dexterous robot hands, and retarget human motion into the robot action space so that human interaction can supervise the same dynamics model used for real-robot prediction. DexTouch-WM couples a pretrained video expert with a lightweight tactile expert using anatomy-aware tactile tokens and aligned action conditioning. In human-to-robot scaling experiments, we keep five hours of real-robot supervision fixed while increasing human interaction from 0 to 100 hours, and observe substantial improvements in held-out robot-domain visual, geometric, and contact prediction despite disjoint human and robot task sets. Beyond prediction, we evaluate the world models as surrogate environments for policy evaluation and as generators of synthetic trajectories for real-robot policy learning, showing that scalable human interaction provides a complementary data axis for learning dexterous robot world models.

## Folded-digest context

This identity was nominated by the user-provided folded Sep 14–18 all-topics digest on: 2026-09-18. The digest's 9D interpretation is not attributed to the authors and is not imported here as paper-reported evidence.

The identity re-appears in the user-provided Sep 21 all-topics digest as a repeated listing (artifact SHA-256 `a835bb1baadd71d1624c258a53c8302e6821f4d9c7a46d64a1a4bf65a98e1613`); Sep 21 re-verification details are in Version history below.

## System and setting

Not independently extracted beyond the author-reported abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative claims remain ineligible for load-bearing synthesis until checked against immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

This record establishes identity and discoverability only. It does not establish proposition-level comparability with a 9D experiment, scientific independence, external consensus, or implementation readiness.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, effect sizes, implementation details, or research-group and dataset lineage.

## Local corpus occurrence

- Corpus snapshot: `[[Corpus Snapshot Receipt|corpus-92b04db81c08890e2d3e26df]]`.
- Exact-ID FTS hits: `0`.
- This paper was nominated by the user-provided folded digest and is absent from the bound Sep 4 source snapshot.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Latest versioned abstract: https://arxiv.org/abs/2609.20649v2
- Latest versioned PDF: https://arxiv.org/pdf/2609.20649v2
- Prior versioned abstract (folded-digest curation): https://arxiv.org/abs/2609.20649v1
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.20649
- Published: `2026-09-17`; latest revision (v2): `2026-09-18`
- Retrieved arXiv HTML SHA-256: `38e5d1f9b4154ae707b4937a09affeeb9e8a4da9a99b2d5c1adbca73b4941237`
- Retrieved DataCite JSON SHA-256: `9a867c27cf36f6ea059d6e8e96ec489e71485af222eae17687a59a138a8632b7`

## Version history

- Sep 18–19 folded-digest curation recorded `2609.20649v1` (11 authors).
- Sep 21 re-verification resolved `2609.20649v2` (Fri, 18 Sep 2026 07:30:24 UTC): a 12th author, `Weiyang Jin`, was added; the abstract text is unchanged; and the arXiv comment field reports acceptance to the IROS 2026 Workshop RoBoWoMo (Lightning Talk). The repository DOI still does not establish journal publication or peer review.

## Related work

- [[SYN-FOLDED-ALL-TOPICS-ARXIV-DIGEST-20260918|Folded Sep 14–18 arXiv digest index]]
- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260921|All-Topics arXiv Digest for 9D Lanes, 2026-09-21]]
- [[Literature Map]]

## Extraction audit

- [x] Metadata and submission history verified against the live official arXiv page
- [x] DOI/arXiv title, author order, year, and landing-page agreement verified through DataCite
- [x] Latest arXiv version and withdrawal status recorded
- [x] Author abstract copied from official page metadata
- [x] Exact-ID source-index occurrence recorded
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
