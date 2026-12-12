---
type: paper
provenance: external-literature
paper_id: "PPR-DOI-C6A14FA753A5888D"
title: "KV Cache Steering for Controlling Frozen LLMs"
authors: ["Belitsky, Max", "Kopiczko, Dawid J.", "Dorkenwald, Michael", "Mirza, M. Jehanzeb", "Glass, James R.", "Snoek, Cees G. M.", "Asano, Yuki M."]
year: 2025
doi: "10.48550/arxiv.2507.08799"
doi_type: arxiv-repository-doi
arxiv: "2507.08799v2"
arxiv_version: "v2"
url: "https://doi.org/10.48550/arxiv.2507.08799"
latest_url: "https://arxiv.org/abs/2507.08799"
identity_status: verified-arxiv-and-datacite
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
source_paths: ["https://arxiv.org/abs/2507.08799v2", "https://arxiv.org/pdf/2507.08799v2.pdf", "https://api.datacite.org/dois/10.48550/arxiv.2507.08799"]
arxiv_abs_html_sha256: "9f4883c9684942c5e5b86135e59fea26b0619236bcc9b030c4a5bc2773197a3c"
datacite_json_sha256: "57e1e73157ce1ccb4f523d1fc198b69758ed04b09f8f8cee77546513838cd9fb"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-20
created_from_corpus: "corpus-92c24eab30e4e33a6b31c1f2"
nomination_status: "c2c-source-bibliography-gap"
tags: ["paper", "external-literature", "metadata-only", "c2c-source-bibliography-gap"]
---

# KV Cache Steering for Controlling Frozen LLMs

> [!warning] Evidence boundary
> The arXiv identity, version, title, author list, abstract, and repository DOI were verified against the official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper was not claim-audited, so this note is not consensus-eligible.

## Contribution

### Author-reported abstract

> We propose cache steering, a lightweight method for implicit steering of language models via a one-shot intervention applied directly to the key-value cache. To validate its effectiveness, we apply cache steering to induce chain-of-thought reasoning in small language models. Our approach constructs steering vectors from reasoning traces, obtained either from teacher models (e.g., GPT-4o) or existing human annotations, that shift model behavior toward more explicit, multi-step reasoning without fine-tuning or prompt modifications. Experimental evaluations on diverse reasoning benchmarks demonstrate that cache steering improves both the qualitative structure of model reasoning and quantitative task performance. Additional experiments show that the method also scales to larger models and yields further gains on challenging datasets such as GPQA and MATH. Compared to prior activation steering techniques that require continuous interventions, our one-shot cache steering offers substantial advantages in terms of inference latency, hyperparameter stability, and ease of integration with existing inference APIs. Beyond mere reasoning induction, we show that cache steering enables controllable transfer of reasoning styles (e.g., stepwise, causal, analogical), making it a practical tool for behavior-level guidance of language models.

## Curated role

- Collection entry: `C2C-GAP-04`.
- Curator-provided role and boundary: KV-cache intervention precedent and the closest cache-surface gap in the source bibliography; post-cut candidate with a changed estimand.
- This role statement comes from the supplied reading map or C2C gap ledger; it is not promoted to an author claim.

## Evidence scope

- Identity: verified.
- Abstract: verified from the official arXiv record.
- Full text: not audited.
- Independent replication: not established.
- Consensus eligibility: no.

## Local provenance

- Local source candidate registry: 10 mention(s) across 5 source file(s).
- Source roots: `9d-reasoning`.
- Indexed source path: `/Users/jonathangorbachev/dev/9d-reasoning/citations/citations.md`
- Indexed source path: `/Users/jonathangorbachev/dev/9d-reasoning/paper/manuscript/references.bib`
- Indexed source path: `/Users/jonathangorbachev/dev/9d-reasoning/tmp/pdfs/layout-atlas-audit/main.txt`
- Indexed source path: `/Users/jonathangorbachev/dev/9d-reasoning/tmp/pdfs/memory-method-audit/paper.txt`
- Indexed source path: `/Users/jonathangorbachev/dev/9d-reasoning/tmp/pdfs/model-plate-audit/manuscript.txt`

## Relations

- [[SYN-C2C-CAUSAL-BRIDGE-CROSSREF-20260920]]
