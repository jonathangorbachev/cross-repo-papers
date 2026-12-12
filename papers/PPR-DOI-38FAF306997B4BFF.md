---
type: paper
provenance: external-literature
paper_id: "PPR-DOI-38FAF306997B4BFF"
title: "Revisiting Model Stitching In the Foundation Model Era"
authors: ["Mai, Zheda", "Zhang, Ke", "Wang, Fu-En", "Wang, Zixiao Ken", "Chen, Albert Y. C.", "Xia, Lu", "Sun, Min", "Chao, Wei-Lun", "Kuo, Cheng-Hao"]
year: 2026
doi: "10.48550/arxiv.2603.12433"
doi_type: arxiv-repository-doi
arxiv: "2603.12433v3"
arxiv_version: "v3"
url: "https://doi.org/10.48550/arxiv.2603.12433"
latest_url: "https://arxiv.org/abs/2603.12433"
identity_status: verified-arxiv-and-datacite
publication_status: arxiv-preprint
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
source_paths: ["https://arxiv.org/abs/2603.12433v3", "https://arxiv.org/pdf/2603.12433v3.pdf", "https://api.datacite.org/dois/10.48550/arxiv.2603.12433"]
arxiv_abs_html_sha256: "9db74e6c158f4efcd7b7bc99a4444e482d576e3f5c8dc30a529b053686d1909c"
datacite_json_sha256: "c91fb12f51fdeaba6d435db398a04f67ff50962a1a51c580854f6ddf6286cb44"
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-20
created_from_corpus: "corpus-92c24eab30e4e33a6b31c1f2"
nomination_status: "c2c-source-bibliography-gap"
tags: ["paper", "external-literature", "metadata-only", "c2c-source-bibliography-gap"]
---

# Revisiting Model Stitching In the Foundation Model Era

> [!warning] Evidence boundary
> The arXiv identity, version, title, author list, abstract, and repository DOI were verified against the official arXiv page and DataCite. The repository DOI does not establish journal publication or peer review. The full paper was not claim-audited, so this note is not consensus-eligible.

## Contribution

### Author-reported abstract

> Model stitching, connecting early layers of one model (source) to later layers of another (target) via a light stitch layer, has served as a probe of representational compatibility. Prior work finds that models trained on the same dataset remain stitchable (negligible accuracy drop) despite different initializations or objectives. We revisit stitching for Vision Foundation Models (VFMs) that vary in objectives, data, and modality mix (e.g., CLIP, DINOv2, SigLIP 2) and ask: Are heterogeneous VFMs stitchable? We introduce a systematic protocol spanning the stitch points, stitch layer families, training losses, and downstream tasks. Three findings emerge. (1) Stitch layer training matters: conventional approaches that match the intermediate features at the stitch point or optimize the task loss end-to-end struggle to retain accuracy, especially at shallow stitch points. (2) With a simple feature-matching loss at the target model's penultimate layer, heterogeneous VFMs become reliably stitchable across vision tasks. (3) For deep stitch points, the stitched model can surpass either constituent model at only a small inference overhead (for the stitch layer). Building on these findings, we further propose the VFM Stitch Tree (VST), which shares early layers across VFMs while retaining their later layers, yielding a controllable accuracy-latency trade-off for multimodal LLMs that often leverage multiple VFMs. Taken together, our study elevates stitching from a diagnostic probe to a practical recipe for integrating complementary VFM strengths and pinpointing where their representations align or diverge.

## Curated role

- Collection entry: `C2C-GAP-05`.
- Curator-provided role and boundary: Model-stitching precedent for learned cross-model connectors; post-cut candidate without the complete C2C donor/control and receiver-cache identity.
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
