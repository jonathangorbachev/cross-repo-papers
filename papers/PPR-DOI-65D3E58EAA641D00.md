---
type: paper
provenance: external-literature
paper_id: "PPR-DOI-65D3E58EAA641D00"
title: "On the Stability of the Jacobian Matrix in Deep Neural Networks"
authors: ["Dadoun, Benjamin", "Hayou, Soufiane", "Salam, Hanan", "Seddik, Mohamed El Amine", "Youssef, Pierre"]
year: 2025
doi: "10.48550/arxiv.2506.08764"
doi_type: arxiv-repository-doi
arxiv: "2506.08764v3"
arxiv_version: "v3"
url: "https://doi.org/10.48550/arxiv.2506.08764"
latest_url: "https://arxiv.org/abs/2506.08764"
identity_status: verified-arxiv-and-datacite
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
source_paths: ["https://arxiv.org/abs/2506.08764v3", "https://arxiv.org/pdf/2506.08764v3.pdf", "https://api.datacite.org/dois/10.48550/arxiv.2506.08764", "https://arxiv.org/html/2506.08764v1"]
arxiv_abs_html_sha256: "b2228e0a880949cb9beb5b734acd963deb465ab64508dc7e3ba02cd3ea2a2a49"
datacite_json_sha256: "a06378455c29b8373ed88e913c152f45c4d640d81be76790acbb9f3e0b0c43a7"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-20
created_from_corpus: "corpus-92c24eab30e4e33a6b31c1f2"
nomination_status: "user-nominated-pseudospectra-reading-map"
tags: ["paper", "external-literature", "metadata-only", "pseudospectra-reading-map"]
---

# On the Stability of the Jacobian Matrix in Deep Neural Networks

> [!warning] Evidence boundary
> The arXiv identity, version, title, author list, abstract, and repository DOI were verified against the official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper was not claim-audited, so this note is not consensus-eligible.

## Contribution

### Author-reported abstract

> Deep neural networks are known to suffer from exploding or vanishing gradients as depth increases, a phenomenon closely tied to the spectral behavior of the input-output Jacobian. Prior work has identified critical initialization schemes that ensure Jacobian stability, but these analyses are typically restricted to fully connected networks with i.i.d. weights. In this work, we go significantly beyond these limitations: we establish a general stability theorem for deep neural networks that accommodates sparsity (such as that introduced by pruning) and non-i.i.d., weakly correlated weights (e.g. induced by training). Our results rely on recent advances in random matrix theory, and provide rigorous guarantees for spectral stability in a much broader class of network models. This extends the theoretical foundation for initialization schemes in modern neural networks with structured and dependent randomness.

## Curated role

- Collection entry: `A05`.
- Curator-provided role and boundary: Analyzes Jacobian-product spectral norms with sparse/correlated weights and pruning; initialization-scale MLP theory, not direct pseudospectral analysis ([paper](https://arxiv.org/html/2506.08764v1)).
- This role statement comes from the supplied reading map or C2C gap ledger; it is not promoted to an author claim.

## Evidence scope

- Identity: verified.
- Abstract: verified from the official arXiv record.
- Full text: not audited.
- Independent replication: not established.
- Consensus eligibility: no.

## Local provenance

- Local source candidate registry: no exact identifier record at the frozen corpus cut.

## Relations

- [[SYN-PSEUDOSPECTRA-NONNORMAL-HIDDEN-AMPLIFICATION-20260920]]
