---
type: paper
provenance: external-literature
paper_id: "PPR-DOI-2FF6AD2A5AFC09D9"
title: "Universal Neurons in GPT2 Language Models"
authors: ["Gurnee, Wes", "Horsley, Theo", "Guo, Zifan Carl", "Kheirkhah, Tara Rezaei", "Sun, Qinyi", "Hathaway, Will", "Nanda, Neel", "Bertsimas, Dimitris"]
year: 2024
doi: "10.48550/arxiv.2401.12181"
doi_type: arxiv-repository-doi
arxiv: "2401.12181v1"
arxiv_version: "v1"
url: "https://doi.org/10.48550/arxiv.2401.12181"
latest_url: "https://arxiv.org/abs/2401.12181"
identity_status: verified-arxiv-and-datacite
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
source_paths: ["https://arxiv.org/abs/2401.12181v1", "https://arxiv.org/pdf/2401.12181v1.pdf", "https://api.datacite.org/dois/10.48550/arxiv.2401.12181"]
arxiv_abs_html_sha256: "1ae5f05b2854d1ad508edbeed474a53331e97daed03b9e75994b8f032c2e7aaf"
datacite_json_sha256: "6c5fd6d765ede5cfb3babd99231deb8987d3d72aade1312ae74ef4b2e83bc839"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-20
created_from_corpus: "corpus-92c24eab30e4e33a6b31c1f2"
nomination_status: "c2c-source-bibliography-gap"
tags: ["paper", "external-literature", "metadata-only", "c2c-source-bibliography-gap"]
---

# Universal Neurons in GPT2 Language Models

> [!warning] Evidence boundary
> The arXiv identity, version, title, author list, abstract, and repository DOI were verified against the official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper was not claim-audited, so this note is not consensus-eligible.

## Contribution

### Author-reported abstract

> A basic question within the emerging field of mechanistic interpretability is the degree to which neural networks learn the same underlying mechanisms. In other words, are neural mechanisms universal across different models? In this work, we study the universality of individual neurons across GPT2 models trained from different initial random seeds, motivated by the hypothesis that universal neurons are likely to be interpretable. In particular, we compute pairwise correlations of neuron activations over 100 million tokens for every neuron pair across five different seeds and find that 1-5\% of neurons are universal, that is, pairs of neurons which consistently activate on the same inputs. We then study these universal neurons in detail, finding that they usually have clear interpretations and taxonomize them into a small number of neuron families. We conclude by studying patterns in neuron weights to establish several universal functional roles of neurons in simple circuits: deactivating attention heads, changing the entropy of the next token distribution, and predicting the next token to (not) be within a particular set.

## Curated role

- Collection entry: `C2C-GAP-09`.
- Curator-provided role and boundary: Cross-model neuron-alignment precedent; post-cut candidate without learned KV transport or a causal receiver endpoint.
- This role statement comes from the supplied reading map or C2C gap ledger; it is not promoted to an author claim.

## Evidence scope

- Identity: verified.
- Abstract: verified from the official arXiv record.
- Full text: not audited.
- Independent replication: not established.
- Consensus eligibility: no.

## Local provenance

- Local source candidate registry: 2 mention(s) across 1 source file(s).
- Source roots: `9d-reasoning`.
- Indexed source path: `/Users/jonathangorbachev/dev/9d-reasoning/citations/citations.md`

## Relations

- [[SYN-C2C-CAUSAL-BRIDGE-CROSSREF-20260920]]
