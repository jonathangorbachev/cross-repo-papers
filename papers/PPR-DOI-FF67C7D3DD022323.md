---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FF67C7D3DD022323
title: "Direction-Scale Decomposition in Action Representation: Rethinking What to Tokenize for Vision-Language-Action Models"
authors: ["Yufei Duan", "Hang Yin", "Alberta Longhini", "Chao Tang", "Danica Kragic"]
year: 2026
doi: "10.48550/arXiv.2609.28865"
doi_type: arxiv-repository-doi
arxiv: "2609.28865v1"
arxiv_version: v1
prior_arxiv_versions: []
url: "https://doi.org/10.48550/arXiv.2609.28865"
latest_url: "https://arxiv.org/abs/2609.28865"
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
digest_section: "Representation geometry, SAEs, spectral features, and optimizer mechanics"
digest_announcement: "New; v1; abstract"
digest_link_title: "Direction-Scale Decomposition in Action Representation: Rethinking What to Tokenize for Vision-Language-Action Models"
source_paths: ["https://export.arxiv.org/api/query?id_list=2609.28865", "https://arxiv.org/abs/2609.28865", "https://arxiv.org/pdf/2609.28865", "https://api.datacite.org/dois/10.48550/arXiv.2609.28865"]
source_index_hit_count: 0
arxiv_abs_html_sha256: "dfa484e0b97a49a27145d6820de0ecdbf699cf90deb74065f80cbced26d32710"
datacite_json_sha256: "78fe0133b9f72a577fd81ba7e425fc171ff3e71692254bb29d4ccee70e76403f"
digest_artifact_sha256: "9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-26
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest
digest_source: "[[SYN-ALL-TOPICS-ARXIV-DIGEST-20260925]]"
c2c_relevance: "excluded"
tags: [paper, external-literature, all-topics-arxiv-digest, metadata-only]
---

# Direction-Scale Decomposition in Action Representation: Rethinking What to Tokenize for Vision-Language-Action Models

> **Verification boundary:** Identity, author order, year, current version/status, categories, author abstract, landing page, and arXiv repository DOI were checked against the live official arXiv record, the official arXiv export API, and DataCite on 2026-09-26. The repository DOI does not establish journal publication or peer review. The full paper, tables, figures, methods, and results have not been independently audited here. The digest's "finding" column is user-supplied triage that reports targeted abstract/full-text checks by the digest author, not an audit performed for this note.

## Current record status

The current arXiv record is active (no withdrawal notice on the live abstract page). Scientific eligibility, comparability, independence, and peer-review status have not been assessed from metadata alone.

## Contribution

### Author-reported abstract

> Action representation plays a central role in discrete-token vision-language-action (VLA) learning but remains underexamined. Under conventional pose-increment representations, action tokens are sensitive to execution speed and dataset-specific normalization, potentially obscuring geometric structure shared across demonstrations and datasets. We introduce Direction-Scale Decomposition (DSD), an action representation that decomposes translation and rotation increments into direction and scale components before tokenization. DSD isolates motion direction while retaining magnitudes in separate scale channels. We evaluate DSD with uniform binning (BIN) and BEAST, a B-spline-based tokenizer, in simulation and real-world manipulation under both single-dataset and mixed-dataset training. On LIBERO, DSD improves average success rates with both tokenizers. On SimplerEnv, DSD-BIN outperforms BIN by 10.3 percentage points in overall success rate under mixed-dataset training. Real-robot experiments further show gains both with and without robotics pretraining. These results support DSD as an effective action representation for discrete-token VLA models and suggest its potential to mitigate performance degradation when training on large and diverse dataset mixtures. Our project page with additional resources is available at https://vla-dsd.github.io/

## Digest context

This identity was nominated by the user-provided All-Topics arXiv Digest for 2026-09-25 (digest artifact SHA-256 `9d33408f85d3495777f619c71ec5109b15bcc19b356e78724b9e1aa36f72c9bc`, frozen at [[attachments/digests/all-topics-arxiv-digest-20260925|attachments/digests/all-topics-arxiv-digest-20260925.md]]). The digest's 9D interpretation is not attributed to the authors and is not imported as paper-reported evidence.

### Digest classification

- Digest priority: **Promote**
- Ledger section: **Representation geometry, SAEs, spectral features, and optimizer mechanics**
- Listing status: New; v1; abstract
- Digest link title: "Direction-Scale Decomposition in Action Representation: Rethinking What to Tokenize for Vision-Language-Action Models"

### Digest-provided finding and assessment

The following came from the user-supplied Sep 25 digest; it is not a verified quotation from this note's own extraction.

**Digest finding:** Direction-Scale Decomposition separates action direction from magnitude before tokenization and improves mixed-dataset robot-policy results.

**Digest use / limitation:** Action-coordinate conventions and execution speed can confound apparent dataset value.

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
- Full-body substring scan of the indexed source corpus (4,320 documents) for `2609.28865`: `0`.
- Snapshot absence is a coverage boundary, not evidence about scientific support.

## Exact source locations

- Current record page (fetched and hashed for this curation): https://arxiv.org/abs/2609.28865
- Latest versioned abstract: https://arxiv.org/abs/2609.28865v1
- Latest versioned PDF: https://arxiv.org/pdf/2609.28865v1
- Official export API record: https://export.arxiv.org/api/query?id_list=2609.28865
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arXiv.2609.28865
- Published: `2026-09-24`; latest update: `2026-09-24`
- Version history on live page: v1
- Retrieved arXiv abstract-page HTML SHA-256: `dfa484e0b97a49a27145d6820de0ecdbf699cf90deb74065f80cbced26d32710`
- Retrieved DataCite JSON SHA-256: `78fe0133b9f72a577fd81ba7e425fc171ff3e71692254bb29d4ccee70e76403f`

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
- Reason: outside the frozen C2C proposition: representation/optimizer lane, no cross-model state transfer
