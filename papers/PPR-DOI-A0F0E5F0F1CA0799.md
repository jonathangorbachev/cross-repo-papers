---
type: paper
provenance: external-literature
paper_id: "PPR-DOI-A0F0E5F0F1CA0799"
title: "How Fast are Nonsymmetric Matrix Iterations?"
authors: ["Noël M. Nachtigal", "Satish C. Reddy", "Lloyd N. Trefethen"]
year: 1992
doi: "10.1137/0613049"
doi_type: publisher-doi
arxiv: null
arxiv_version: null
url: "https://doi.org/10.1137/0613049"
latest_url: "https://doi.org/10.1137/0613049"
identity_status: verified-crossref
publication_status: "journal-article"
venue: "SIAM Journal on Matrix Analysis and Applications"
eligibility_status: metadata-only-not-assessed
withdrawal_notice: null
peer_review_status: not-independently-audited
independence_group: unresolved
datasets: []
models: []
tasks: []
source_paths: ["https://doi.org/10.1137/0613049", "https://api.crossref.org/works/10.1137/0613049", "https://www.cs.ox.ac.uk/pseudospectra/biblio.html"]
crossref_json_sha256: "4a0dbf4442b2da1e62c87f8e6ebcf98258fa4ae666f5072f777549572267617d"
extraction_status: metadata-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: "corpus-92b04db81c08890e2d3e26df"
nomination_status: user-nominated-pseudospectra-origins-digest
tags: ["paper", "external-literature", "pseudospectra-origins-digest", "pseudospectra", "metadata-only"]
---

# How Fast are Nonsymmetric Matrix Iterations?

> [!warning] Evidence boundary
> DOI identity, title, author metadata, year, venue, and any deposited abstract were checked against Crossref on 2026-09-21. The full paper was not claim-audited, so this note is not consensus-eligible.

## Contribution

### Deposited abstract

> Three leading iterative methods for the solution of nonsymmetric systems of linear equations are CGN (the conjugate gradient iteration applied to the normal equations), GMRES (residual minimization in a Krylov space), and CGS (a biorthogonalization algorithm adapted from the biconjugate gradient iteration). Do these methods differ fundamentally in capabilities? If so, which is best under which circumstances? The existing literature, in relying mainly on empirical studies, has failed to confront these questions systematically. In this paper it is shown that the convergence of CGN is governed by singular values and that of GMRES and CGS by eigenvalues or pseudo-eigenvalues. The three methods are found to be fundamentally different, and to substantiate this conclusion, examples of matrices are presented for which each iteration outperforms the others by a factor of size $O(\sqrt N )$ or $O(N)$ where N is the matrix dimension. Finally, it is shown that the performance of iterative methods for a particular matrix cannot be predicted from the properties of its symmetric part.

## Bibliographic record

- Noël M. Nachtigal, Satish C. Reddy, Lloyd N. Trefethen (1992). How Fast are Nonsymmetric Matrix Iterations?. SIAM Journal on Matrix Analysis and Applications, vol. 13, no. 3, pp. 778-795. Publisher: Society for Industrial & Applied Mathematics (SIAM).
- Oxford Pseudospectra Gateway bibliography entry (page SHA-256 `f6b79020caf58058d61dd5f93c84716fe432d7fd5f9e562e45d49008b11a1dcc`, fetched 2026-09-21): `[NRT92a] N. M. Nachtigal, S. C. Reddy, and L. N. Trefethen, How fast are nonsymmetric matrix iterations?, SIAM J. Matrix Anal. Appl. 13 (1992) 778-795.`

## Curated role

- Digest entry: `H08` in [[SYN-PSEUDOSPECTRA-ORIGINS-TO-MECH-INTERP-20260921]].
- Curator-supplied significance: Oxford lists this SIAM paper in the pseudospectra bibliography.
- Curator-supplied relevance to current ML inspection: Important for iterative algorithms and non-symmetric/nonnormal convergence behavior.
- These role statements come from the supplied digest; they are not promoted to author claims.

## Evidence scope

- Identity: verified (Crossref).
- Abstract: available in Crossref metadata.
- Full text: not audited.
- Independent replication: not established.
- Consensus eligibility: no.

## Local provenance

- Local source candidate registry: no exact identifier record at the frozen corpus cut `corpus-92b04db81c08890e2d3e26df`.
- Source-corpus FTS (`scripts/corpus.py search`) for title/author terms returned no first-party hit.

## Relations

- [[SYN-PSEUDOSPECTRA-ORIGINS-TO-MECH-INTERP-20260921]]
- [[SYN-PSEUDOSPECTRA-NONNORMAL-HIDDEN-AMPLIFICATION-20260920]] (prior 53-entry reading map; this paper was not in it)
