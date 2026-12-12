---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6AD88E590D90B04E
title: "ContactWorld: What Representations Matter for Vision-Tactile Latent World Models in Contact-Rich Manipulation"
authors: ["Zhiyuan Zhang", "Pokuang Zhou", "Kaidi Zhang", "Adeesh Desai", "Temitope Amosa", "Davood Soleymanzadeh", "Jiuzhou Lei", "Yuhao Zhou", "Minghui Zheng", "Yu She"]
year: 2026
doi: "10.48550/arXiv.2606.13877"
doi_type: arxiv-repository-doi
arxiv: "2606.13877v3"
arxiv_version: v3
prior_arxiv_versions: ["2606.13877v1", "2606.13877v2"]
url: "https://doi.org/10.48550/arXiv.2606.13877"
latest_url: "https://arxiv.org/abs/2606.13877"
identity_status: verified-arxiv+datacite-doi
datacite_title_agrees: true
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_dates: ["2026-09-25"]
digest_priority: "Revisit benchmark"
digest_section: "Robotics foundation models, world models, planning, and embodied adaptation"
digest_announcement: "Revision; v3; abstract"
digest_link_title: "ContactWorld: What Representations Matter for Vision-Tactile Latent World Models in Contact-Rich Manipulation"
source_paths: ["https://export.arxiv.org/api/query?id_list=2606.13877", "https://arxiv.org/abs/2606.13877", "https://arxiv.org/pdf/2606.13877", "https://api.datacite.org/dois/10.48550/arXiv.2606.13877"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "f43bd0bd30f9dc1dc197f4cd3875fbd440080329761ab8bee6480d7135912209"
datacite_json_sha256: "42d72d865817f40ab91ee4e3164bba383382721b335f51482dc5a641ab898c24"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# ContactWorld: What Representations Matter for Vision-Tactile Latent World Models in Contact-Rich Manipulation

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Contact-rich manipulation poses a fundamental challenge for world models: visual and tactile observations capture different aspects of physical interaction, and their utility depends critically on how this information is represented. We introduce ContactWorld, a controlled benchmark and empirical study of vision-tactile representations across 12 contact-rich manipulation tasks. Using a fixed world-model architecture, training procedure, and planning framework, we examine representation effects through three complementary properties: spatial fidelity, motion coherence, and predictive stability. Point clouds preserve task-relevant geometry and track physical motion more reliably than image observations, helping explain their higher average planning success of 32.1%, compared with 20.7% and 22.0% for wrist- and front-view RGB, respectively. Tactile observations generally reduce long-horizon prediction-error accumulation, but these gains do not translate uniformly into task success. Structured tactile force fields provide the most consistent downstream improvements, with PointCloud+TacFF achieving the highest overall simulated success rate of 36.1%. We further validate these trends through 900 physical trials spanning six tasks, two robot platforms, and three tactile sensing systems. Together, ContactWorld identifies sensory representation as a central design factor in vision--tactile world models and provides empirical guidance for predictive planning in contact-rich manipulation.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Revisit benchmark**
- Ledger section: **Robotics foundation models, world models, planning, and embodied adaptation**
- Listing status: Revision; v3; abstract
- Digest link title: "ContactWorld: What Representations Matter for Vision-Tactile Latent World Models in Contact-Rich Manipulation"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** ContactWorld holds world-model/planner training fixed across visual/tactile representations and evaluates 12 simulated tasks plus 900 physical trials.

**Digest use / limitation:** Tactile prediction stability does not uniformly improve task success; a valuable counterexample to proxy-only representation ranking.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2606.13877`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2606.13877
- Latest versioned abstract: https://arxiv.org/abs/2606.13877v3
- Latest versioned PDF: https://arxiv.org/pdf/2606.13877v3
- Official export API record: https://export.arxiv.org/api/query?id_list=2606.13877
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2606.13877
- Published: `2026-06-11`; latest update: `2026-09-24`
- Version history on live page: v1; v2; v3
- Retrieved arXiv abstract-page HTML SHA-256: `f43bd0bd30f9dc1dc197f4cd3875fbd440080329761ab8bee6480d7135912209`
- Retrieved DataCite JSON SHA-256: `42d72d865817f40ab91ee4e3164bba383382721b335f51482dc5a641ab898c24`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925|All-Topics arXiv Digest for 9D, 2026-09-25]]
- [[Literature Map]]

## Extraction audit

- [x] Metadata and submission history verified against the live official arXiv page
- [x] DOI/arXiv title, author order, year, and landing-page agreement checked through DataCite
- [x] Latest arXiv version and withdrawal status recorded
- [x] Author abstract copied from official export API metadata
- [x] Exact-ID source-index occurrence recorded (corpus snapshot bound)
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

## C2C relevance (classified 2026-09-26)

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **excluded**.
- Reason: outside the frozen C2C proposition: robotics/world-model lane
