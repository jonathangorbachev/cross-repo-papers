---
type: paper
provenance: external-literature
paper_id: "PPR-DOI-19DFC59EACAB699C"
title: "The Kreiss Matrix Theorem on a General Complex Domain"
authors: ["Kim-Chuan Toh", "Lloyd N. Trefethen"]
year: 1999
doi: "10.1137/s0895479897324020"
doi_type: publisher-doi
arxiv: null
arxiv_version: null
url: "https://doi.org/10.1137/s0895479897324020"
latest_url: "https://doi.org/10.1137/s0895479897324020"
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
source_paths: ["https://doi.org/10.1137/s0895479897324020", "https://api.crossref.org/works/10.1137/s0895479897324020", "https://www.cs.ox.ac.uk/pseudospectra/biblio.html"]
crossref_json_sha256: "737207c642eec33a7722f92b3758b07fa998acfcdc4d2dd69a07d2c00f92bb24"
extraction_status: metadata-verified-full-text-not-read
metadata_verified_on: 2026-09-21
created_from_corpus: "corpus-92b04db81c08890e2d3e26df"
nomination_status: user-nominated-pseudospectra-origins-digest
tags: ["paper", "external-literature", "pseudospectra-origins-digest", "pseudospectra", "metadata-only"]
---

# The Kreiss Matrix Theorem on a General Complex Domain

> [!warning] Evidence boundary
> DOI identity, title, author metadata, year, venue, and any deposited abstract were checked against Crossref on 2026-09-21. The full paper was not claim-audited, so this note is not consensus-eligible.

## Contribution

### Deposited abstract

> Let A be a bounded linear operator in a Hilbert space $\H$ with spectrum $\Lam(A)$. The Kreiss matrix theorem gives bounds based on the resolvent norm $\norm{(zI-A)^{-1}}$ for $\norm{A^n}$ if $\Lam(A)$ is in the unit disk or for $\norm{e^{tA}}$ if $\Lam(A)$ is in the left half-plane. We generalize these results to a complex domain $\Ome$, giving bounds for $\norm{F_n(A)}$ if $\Lam(A) \subset \Ome$, where F n denotes the nth Faber polynomial associated with $\Ome$. One of our bounds takes the form \til{\K}(\Ome) \; \leq \; 2\,\sup_{n} \, \norm{F_n(A)}, \qquad \norm{F_n(A)} \; \leq \; 2\,e \, (n+1) \, \til{\K}(\Ome), where $\til{\K}(\Ome)$ is the "Kreiss constant" defined by \til{\K}(\Ome) & = & \inf \left\{\, C \, : \, \norm{(zI-A)^{-1}} \; \leq \; C/\dist(z,\Ome) \ \forall \ z \not\in \Ome \right\}. By means of an inequality due originally to Bernstein, the second inequality can be extended to general polynomials p n . In the case where $\H$ is finite-dimensional, say, ${\rm dim}(\H) = N$, analogous results are also established in which ||F n (A)|| is bounded in terms of N instead of n when the boundary of $\Ome$ is twice continuously differentiable.

## Bibliographic record

- Kim-Chuan Toh, Lloyd N. Trefethen (1999). The Kreiss Matrix Theorem on a General Complex Domain. SIAM Journal on Matrix Analysis and Applications, vol. 21, no. 1, pp. 145-165. Publisher: Society for Industrial & Applied Mathematics (SIAM).
- Oxford Pseudospectra Gateway bibliography entry (page SHA-256 `f6b79020caf58058d61dd5f93c84716fe432d7fd5f9e562e45d49008b11a1dcc`, fetched 2026-09-21): `[TT99b] K.-C. Toh and L. N. Trefethen, The Kreiss matrix theorem on a general complex domain, SIAM J. Matrix Anal. Appl. 21 (1999), 145-165.`

## Curated role

- Digest entry: `T03` in [[SYN-PSEUDOSPECTRA-ORIGINS-TO-MECH-INTERP-20260921]].
- Curator-supplied significance: Oxford lists this as a Kreiss-theorem reference connecting pseudospectra and transient growth.
- Curator-supplied relevance to current ML inspection: Bounds matter, but constants and finite dimensionality matter too.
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
