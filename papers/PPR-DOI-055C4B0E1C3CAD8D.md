---
type: paper
provenance: external-literature
paper_id: PPR-DOI-055C4B0E1C3CAD8D
title: "RegenHarness: A Robot Agent Harness with Evidence-Gated Recursive Self-Improvement"
authors: ["Kailin Wang", "Haoxiang Jie", "Yaoyuan Yan", "Zhiyou Heng", "Zhaosong Li"]
year: 2026
doi: "10.48550/arxiv.2609.27612"
doi_type: arxiv-repository-doi
arxiv: "2609.27612v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arxiv.2609.27612"
latest_url: "https://arxiv.org/abs/2609.27612"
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
digest_dates: ["2026-09-24"]
digest_priority: "Promote systems"
digest_section: "Memory architectures, retention, unlearning, and agent state"
digest_announcement: "New listing"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.27612", "https://arxiv.org/abs/2609.27612", "https://arxiv.org/pdf/2609.27612", "https://api.datacite.org/dois/10.48550/arxiv.2609.27612"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "960ebd9b47473623f9cd10d54889d5b09ec5dd89ff1eea87b1f89e479ed7dfdd"
datacite_json_sha256: "d1ff7da95aab2374e2aae6b1447005844825ed715d4b7ac2992c0119b545df25"
digest_artifact_sha256: "023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-24
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# RegenHarness: A Robot Agent Harness with Evidence-Gated Recursive Self-Improvement

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-24. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "verified finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Long-horizon robot execution requires a clear distinction between a model's proposal, a controller's termination, and verified task completion. We present RegenHarness, an evidence-gated robot-agent harness connecting task planning to heterogeneous robot skills. Its execution architecture couples a model loop for context-conditioned proposals with an agent loop for dispatch, observation, verification, commitment, and bounded recovery. Four role-isolated contexts separate planning, supervision, verification, and recovery inputs. Versioned memory distinguishes observed facts from accepted task progress, while an identity- and version-bound commit gate controls updates to trusted task state. The runtime combines duplicate-dispatch control, resource leases, and recovery budgets under explicit backend contracts, and checks the original user goal before reporting completion. To our knowledge, we are the first to introduce an evidence-gated recursive self-improvement (RSI) protocol for embodied robotic agents. Across missions, execution records motivate candidate changes to context rules, task templates, routing, and recovery policies; fixed regression checks and release authorization govern their acceptance; versioned rollout and rollback preserve configuration traceability. This RSI protocol revises the harness configuration without online model-weight updates or permission to weaken the commit gate. A real quadruped deployment documents voice-triggered warehouse navigation, panoramic inspection, visual analysis, message delivery, return, and spoken reporting through linked audio, images, trajectories, and receipts. A separate circuit demonstrates why completion depends on execution history rather than endpoint proximity alone. Together, the cases demonstrate integrated perception, physical execution, communication, and history-dependent completion in real-world robot tasks.

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-24 (digest artifact SHA-256 `023b3acce6b5ef5c5f77c640e8987c24806ab5935ccd53c20ea490608a424e48`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260924|attachments/digests/all-topics-arxiv-digest-20260924.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote systems**
- Ledger section: **Memory architectures, retention, unlearning, and agent state**
- Listing status: New listing

### Digest-provided finding and assessment

The following came from the user-supplied Sep 24 digest; it is not a verified quotation from this note's own extraction.

**Digest "verified finding":** RegenHarness separates proposal, dispatch, verification, commitment, recovery, and versioned memory; changes harness configurations without online model-weight updates.

**Digest use / limitation:** Relevant state provenance and gated release logic, but not a weight-training curriculum operator.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.27612`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.27612
- Latest versioned abstract: https://arxiv.org/abs/2609.27612v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.27612v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.27612
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.27612
- Published: `2026-09-23`; latest update: `2026-09-23`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `960ebd9b47473623f9cd10d54889d5b09ec5dd89ff1eea87b1f89e479ed7dfdd`
- Retrieved DataCite JSON SHA-256: `d1ff7da95aab2374e2aae6b1447005844825ed715d4b7ac2992c0119b545df25`

## Related work

- [[SYN-ALL-TOPICS-ARXIV-DIGEST-20260924|All-Topics arXiv Digest for 9D, 2026-09-24]]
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

## C2C relevance (classified 2026-09-24)

- Disposition against the frozen proposition in [[SYN-C2C-LATENT-BRIDGE-INTERPRETABILITY-CONTINUATION-20260923]]: **excluded**.
- Reason: outside the frozen C2C proposition: memory/agent-memory lane (text-channel or robot memory, no latent bridge)
