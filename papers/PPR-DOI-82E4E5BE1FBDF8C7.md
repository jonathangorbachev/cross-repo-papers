---
type: paper
provenance: external-literature
paper_id: PPR-DOI-82E4E5BE1FBDF8C7
title: "DeltaWAM: Delta World Action Models for Bimanual Manipulation"
authors: ["Han Yan", "Zishang Xiang", "Haokai Jiang", "Zeyu Zhang", "Qilin Wang", "Weiyu Guo", "Yandong Guo", "Boxin Shi", "Hao Tang"]
year: 2026
doi: "10.48550/arXiv.2609.28811"
doi_type: arxiv-repository-doi
arxiv: "2609.28811v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.28811"
latest_url: "https://arxiv.org/abs/2609.28811"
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
categories: ["cs.CV", "cs.RO"]
primary_category: "cs.CV"
digest_dates: ["2026-09-25"]
digest_priority: "Promote"
digest_section: "Robotics foundation models, world models, planning, and embodied adaptation"
digest_announcement: "New; v1; abstract"
digest_link_title: "DeltaWAM: Delta World Action Models for Bimanual Manipulation"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.28811", "https://arxiv.org/abs/2609.28811", "https://arxiv.org/pdf/2609.28811", "https://api.datacite.org/dois/10.48550/arXiv.2609.28811"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "17b71b70694f91a19016a5c74b9b5d2a48c5e4b63b1efe9e6444cec0ae0cc845"
datacite_json_sha256: "05794057354b3bca0a6c999ed250aee686aaebd105ca17bd7be3c64e38037ffd"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# DeltaWAM: Delta World Action Models for Bimanual Manipulation

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> World-action models (WAMs) transfer visual and motion priors from pretrained video generators to robot control by jointly modeling visual dynamics and actions. Existing WAMs, however, predict dense future frames during training, repeatedly modeling largely unchanged content and coupling action-conditioned dynamics to nuisance appearance variations. At inference, processing each complete observation with the heavy video expert bottlenecks few-step action generation. Accordingly, we propose DeltaWAM, which jointly predicts visual deltas and actions using dense-anchor, sparse-delta, and action streams, with three architectures that differ in representation and computation sharing. We further develop Streaming Delta Memory (SDM), which updates cached anchor context with compact observed deltas, reducing heavy video-expert processing. On RoboTwin, DeltaWAM with SDM improves average success over Fast-WAM from 81.3% to 85.4% in the clean setting and from 75.8% to 83.9% under visual randomization. The three architectures reduce training FLOPs by 17.78-23.77%, while SDM reduces one-step inference latency and FLOPs by 36.57% and 31.55%, respectively; real-world evaluations further show the highest overall success rate and normalized progress among the evaluated policies. Code: https://github.com/AIGeeksGroup/DeltaWAM. Website: https://aigeeksgroup.github.io/DeltaWAM.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **Robotics foundation models, world models, planning, and embodied adaptation**
- Listing status: New; v1; abstract
- Digest link title: "DeltaWAM: Delta World Action Models for Bimanual Manipulation"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** DeltaWAM predicts deltas alongside dense anchors and actions, updating cached context with observed deltas; reports improved RoboTwin success and lower computation.

**Digest use / limitation:** Distinguish observed-state deltas from predicted learner-representation changes; both require alignment and refresh rules.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.28811`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.28811
- Latest versioned abstract: https://arxiv.org/abs/2609.28811v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.28811v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.28811
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.28811
- Published: `2026-09-23`; latest update: `2026-09-23`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `17b71b70694f91a19016a5c74b9b5d2a48c5e4b63b1efe9e6444cec0ae0cc845`
- Retrieved DataCite JSON SHA-256: `05794057354b3bca0a6c999ed250aee686aaebd105ca17bd7be3c64e38037ffd`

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
