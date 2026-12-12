---
type: synthesis
provenance: mixed
synthesis_id: SYN-PSEUDOSPECTRA-ORIGINS-TO-MECH-INTERP-20260921
title: "Pseudospectra, Non-Normality, and Hidden Amplification: From the 1970s Origins to Deep Learning and Mechanistic Interpretability"
query: "Which pre-Trefethen origins, computational, control/fluid, limit, neural, and transformer/mech-interp sources does the supplied 2026-09-21 digest add beyond the 2026-09-20 reading map, and what is each entry's verified identity?"
query_scope: "54 supplied table entries (H01–H11, C01–C07, T01–T06, L01–L04, M01–M07, N01–N10, A01–A09) plus the digest's must-read spine and open-cell tables"
source_roots: ["external-literature", "user-supplied-digest"]
corpus_snapshot: corpus-92b04db81c08890e2d3e26df
supersedes: null
extends: SYN-PSEUDOSPECTRA-NONNORMAL-HIDDEN-AMPLIFICATION-20260920
source_artifact_path: attachments/digests/pseudospectra-origins-to-mech-interp-digest-20260921.md
source_artifact_sha256: 340930efd6650d55a901a1df22917eaf04b6558708aa5b1c538f8c2c358d3671
source_session: "@session:default/20260921_142903_fc83fa"
source_entry_count: 54
unique_paper_identities: 42
canonical_paper_notes_created: 8
existing_canonical_notes_reused: 40
typed_resources_in_prior_synthesis: 4
bibliographic_records_without_doi: 2
full_text_claim_audits: 0
consensus_status: not-assessed
status: retrieved-evidence-pattern
created_on: 2026-09-21
tags: [synthesis, external-literature, pseudospectra, non-normality, transient-growth, history, model-inspection, metadata-only]
---

# Pseudospectra, Non-Normality, and Hidden Amplification: From the 1970s Origins to Deep Learning and Mechanistic Interpretability

## Decision

This note preserves the supplied 54-entry digest and binds every entry to one disposition. It adds **8 new DOI-verified paper notes** for the pre-Trefethen and classical-application spine (Landau 1975/1976/1977; Descloux–Nassif–Rappaz 1978; Varah 1979; Nachtigal–Reddy–Trefethen 1992; Reddy–Schmid–Henningson 1993; Toh–Trefethen 1999), reuses **40** rows that resolve to canonical notes already created for [[SYN-PSEUDOSPECTRA-NONNORMAL-HIDDEN-AMPLIFICATION-20260920|the Sep 20 reading map]], keeps **4** rows as typed non-paper resources, and records **2** entries (Varah 1967 Stanford TR; Godunov–Kirilyuk–Kostin 1990 Russian preprint) as bibliography-only identities with no DOI and no canonical note.

The digest's history claim (a pre-Trefethen spine running Varah → Landau → Descloux/Nassif/Rappaz → Varah 1979 → Godunov et al.) is a curator reading of the Oxford Pseudospectra Gateway bibliography. It is preserved as curator context, not as an audited priority claim.

## Evidence boundary

- The supplied artifact was recovered byte-exact from the live session store, frozen at [[attachments/digests/pseudospectra-origins-to-mech-interp-digest-20260921|attachments/digests/pseudospectra-origins-to-mech-interp-digest-20260921.md]] (SHA-256 `340930efd6650d55a901a1df22917eaf04b6558708aa5b1c538f8c2c358d3671`, 32637 bytes; four identical copies existed in the session store from repeated submissions).
- The 8 new identities were verified against Crossref on 2026-09-21 (raw JSON hashes in each note). The Oxford bibliography page was fetched the same day (SHA-256 `f6b79020caf58058d61dd5f93c84716fe432d7fd5f9e562e45d49008b11a1dcc`) and its citation string is quoted in each note; H05 is not in that bibliography and rests on Crossref plus EUDML.
- No paper in this digest received a full-text, claim-by-claim audit. Crossref deposits abstracts only for H04, H06, H08, T01, T03; H02, H03, H05 are identity-only records.
- The digest's "must-read spine", "what to add to a 9D/model-inspection protocol", "open cells", and "practical ranking" sections are curator proposals, not executed 9D experiments or author claims.
- Consensus is not assessed. Retrieval coverage is the digest itself plus the Sep 20 map; this is a `retrieved evidence pattern`.

## Relation to the Sep 20 reading map

- 6 digest rows repeat one identity already resolved once elsewhere in the same digest: `M04`/`A01` → `PPR-DOI-004248987B5D40B8`; `H11`/`L03` → `PPR-DOI-25A918B54904AD03`; `C05`/`T06` → `PPR-DOI-472FD45F0093BCA1`; `M06`/`A05` → `PPR-DOI-4F71E857FCD38F72`; `H09`/`T02` → `PPR-DOI-E2B8BF1DAD2294B9`; `M05`/`A04` → `PPR-DOI-EA1C723DA29047FF`. Each identity is counted once.
- Digest IDs are renumbered relative to Sep 20 (for example digest `C05` = Sep 20 `C03`, digest `M04` = Sep 20 `M06`). The index below records the prior entry ID for every reused note so the two maps can be joined mechanically.
- Net new paper identities relative to the whole vault: **8**. Every one is a pre-2000 or classical numerical-analysis / fluid-stability paper; the digest adds **no** new neural, transformer, optimizer, or mech-interp identity beyond Sep 20.

## Identity disposition index

| ID | Section | Type | Disposition | Vault record or resource | Verification |
|---|---|---|---|---|---|
| H01 | Historical and mathematical foundations | technical-report | bibliographic record only; no DOI, no canonical note | `[Var67] J. M. Varah, The computation of bounds for the invariant subspaces of a general matrix operator, Technical Report CS 66, Computer Science Department, Stanford University, May 1967.` | Oxford bibliography (SHA `f6b79020caf5…`); Crossref bibliographic query returns only Varah's 1968/1970 Math. Comp. papers; the Stanford CS-TR-67-66 PDF URL returned HTTP 404 on 2026-09-21. No DOI; no canonical paper note allocated. |
| H02 | Historical and mathematical foundations | paper | canonical paper note created (new) | [[papers/PPR-DOI-283287A566988C53\|On Szegö’s eingenvalue distribution theorem and non-Hermitian kernels]] | Crossref; Oxford bibliography listed |
| H03 | Historical and mathematical foundations | paper | canonical paper note created (new) | [[papers/PPR-DOI-C270D1E9419F8AD8\|Loss in unstable resonators]] | Crossref; Oxford bibliography listed |
| H04 | Historical and mathematical foundations | paper | canonical paper note created (new) | [[papers/PPR-DOI-C2E5B52F6AD1EE83\|The notion of approximate eigenvalues applied to an integral equation of laser theory]] | Crossref; Oxford bibliography listed |
| H05 | Historical and mathematical foundations | paper | canonical paper note created (new) | [[papers/PPR-DOI-1076C40FA163696C\|On spectral approximation. Part 1. The problem of convergence]] | Crossref + EUDML; Oxford bibliography not listed |
| H06 | Historical and mathematical foundations | paper | canonical paper note created (new) | [[papers/PPR-DOI-83A66FADF88B9C5E\|On the Separation of Two Matrices]] | Crossref; Oxford bibliography listed |
| H07 | Historical and mathematical foundations | preprint-russian | bibliographic record only; no DOI, no canonical note | `[GKK90] S. K. Godunov, O. P. Kirilyuk, and V. I. Kostin, Spectral Portraits of Matrices, Preprint 3, Inst. of Math., Siberian Branch of USSR Acad. Sci., 1990. [Russian]` | Oxford bibliography (SHA `f6b79020caf5…`); Crossref bibliographic query returns only later Godunov works (1993 book chapters; 2009 TsAGI paper on 1D spectral portraits). No DOI; no canonical paper note allocated. |
| H08 | Historical and mathematical foundations | paper | canonical paper note created (new) | [[papers/PPR-DOI-A0F0E5F0F1CA0799\|How Fast are Nonsymmetric Matrix Iterations?]] | Crossref; Oxford bibliography listed |
| H09 | Historical and mathematical foundations | paper | existing canonical note reused (Sep 20 `F03`) | [[papers/PPR-DOI-E2B8BF1DAD2294B9.md\|Hydrodynamic Stability Without Eigenvalues]] | crossref (Sep 20) |
| H10 | Historical and mathematical foundations | paper | existing canonical note reused (Sep 20 `F02`) | [[papers/PPR-DOI-F57BA5D0FBA26F77.md\|Pseudospectra of Linear Operators]] | crossref (Sep 20) |
| H11 | Historical and mathematical foundations | paper | existing canonical note reused (Sep 20 `F09`) | [[papers/PPR-DOI-25A918B54904AD03.md\|Pseudospectrum]] | crossref (Sep 20) |
| C01 | Computation, algorithms, and software | paper | existing canonical note reused (Sep 20 `T01`) | [[papers/PPR-DOI-F91FC5F3826FB11D.md\|Computation of pseudospectra]] | crossref (Sep 20) |
| C02 | Computation, algorithms, and software | software | typed resource; retained in Sep 20 synthesis as `T02` | EigTool (software) — [Oxford EigTool page](https://www.cs.ox.ac.uk/pseudospectra/eigtool/), [GitHub](https://github.com/eigtool/eigtool) | Sep 20 web-extract-ok |
| C03 | Computation, algorithms, and software | paper | existing canonical note reused (Sep 20 `C05`) | [[papers/PPR-DOI-FC6DB6F29789CD2F.md\|Robust stability and a criss-cross algorithm for pseudospectra]] | crossref (Sep 20) |
| C04 | Computation, algorithms, and software | paper | existing canonical note reused (Sep 20 `C04`) | [[papers/PPR-DOI-75E35563DAB81444.md\|Pseudospectra of Matrix Pencils for Transient Analysis of Differential-Algebraic Equations]] | official-arxiv+datacite (Sep 20) |
| C05 | Computation, algorithms, and software | paper | existing canonical note reused (Sep 20 `C03`) | [[papers/PPR-DOI-472FD45F0093BCA1.md\|Input-Output Pseudospectral Bounds for Transient Analysis of Networked and High-Order Systems]] | official-arxiv+datacite (Sep 20) |
| C06 | Computation, algorithms, and software | paper | existing canonical note reused (Sep 20 `T04`) | [[papers/PPR-DOI-F2C82577E4039352.md\|Scalable Pseudospectral Analysis via Low-Rank Approximations of Dynamical Systems]] | official-arxiv+datacite (Sep 20) |
| C07 | Computation, algorithms, and software | paper | existing canonical note reused (Sep 20 `T05`) | [[papers/PPR-DOI-D3A73E9D64797EDD.md\|Neural-Guided Domain Restriction to Accelerate Pseudospectra Computation for Structured Non-normal Banded Matrices]] | official-arxiv+datacite (Sep 20) |
| T01 | Control, fluids, and transient growth | paper | canonical paper note created (new) | [[papers/PPR-DOI-17E7FA6E64ED63B7\|Pseudospectra of the Orr–Sommerfeld Operator]] | Crossref; Oxford bibliography listed |
| T02 | Control, fluids, and transient growth | paper | existing canonical note reused (Sep 20 `F03`) | [[papers/PPR-DOI-E2B8BF1DAD2294B9.md\|Hydrodynamic Stability Without Eigenvalues]] | crossref (Sep 20) |
| T03 | Control, fluids, and transient growth | paper | canonical paper note created (new) | [[papers/PPR-DOI-19DFC59EACAB699C\|The Kreiss Matrix Theorem on a General Complex Domain]] | Crossref; Oxford bibliography listed |
| T04 | Control, fluids, and transient growth | paper | existing canonical note reused (Sep 20 `C06`) | [[papers/PPR-DOI-C08F8768BC0F7571.md\|Beyond optimal disturbances: a statistical framework for transient growth]] | crossref (Sep 20) |
| T05 | Control, fluids, and transient growth | paper | existing canonical note reused (Sep 20 `C07`) | [[papers/PPR-DOI-7829C5728053A32A.md\|Data-Driven Transient Growth Analysis]] | official-arxiv+datacite (Sep 20) |
| T06 | Control, fluids, and transient growth | paper | existing canonical note reused (Sep 20 `C03`) | [[papers/PPR-DOI-472FD45F0093BCA1.md\|Input-Output Pseudospectral Bounds for Transient Analysis of Networked and High-Order Systems]] | official-arxiv+datacite (Sep 20) |
| L01 | Limits and disconfirmation | paper | existing canonical note reused (Sep 20 `C01`) | [[papers/PPR-DOI-1278DDD7A426B08B.md\|Pseudospectra and matrix behaviour]] | crossref (Sep 20) |
| L02 | Limits and disconfirmation | paper | existing canonical note reused (Sep 20 `C02`) | [[papers/PPR-DOI-6270DEE6530543C2.md\|Pseudospectra and Simultaneous Power Control]] | official-arxiv+datacite (Sep 20) |
| L03 | Limits and disconfirmation | paper | existing canonical note reused (Sep 20 `F09`) | [[papers/PPR-DOI-25A918B54904AD03.md\|Pseudospectrum]] | crossref (Sep 20) |
| L04 | Limits and disconfirmation | paper | existing canonical note reused (Sep 20 `F10`) | [[papers/PPR-DOI-ED0B7C9FFBE0514D.md\|Eigenvalues, pseudospectrum and structured perturbations]] | crossref (Sep 20) |
| M01 | Direct neural and ML pseudospectra | paper | existing canonical note reused (Sep 20 `M01`) | [[papers/PPR-DOI-BFF5FFAF20E8A0F2.md\|How Robust are Deep Neural Networks?]] | official-arxiv+datacite (Sep 20) |
| M02 | Direct neural and ML pseudospectra | paper | existing canonical note reused (Sep 20 `M02`) | [[papers/PPR-DOI-1B8641501B77B9A2.md\|Contrastive Hebbian learning with random feedback weights]] | crossref (Sep 20) |
| M03 | Direct neural and ML pseudospectra | conference-slides | typed resource; retained in Sep 20 synthesis as `M03` | Basterrech 2024 HAMLET-Physics slides (conference-slides) — [slides](https://indico.nbi.ku.dk/event/2067/contributions/15513/attachments/4754/7600/RNN_RC_Slides%20(7).pdf) | Sep 20 web-extract-ok |
| M04 | Direct neural and ML pseudospectra | paper | existing canonical note reused (Sep 20 `M06`) | [[papers/PPR-DOI-004248987B5D40B8.md\|Transient Reserves, Sink Dampers, and the Failure of Eigenvalue Reasoning in the Attention Propagator]] | official-arxiv+datacite (Sep 20) |
| M05 | Direct neural and ML pseudospectra | paper | existing canonical note reused (Sep 20 `M04`) | [[papers/PPR-DOI-EA1C723DA29047FF.md\|Non-normal spectral signatures of instability in neural network training dynamics]] | official-arxiv+datacite (Sep 20) |
| M06 | Direct neural and ML pseudospectra | paper | existing canonical note reused (Sep 20 `M05`) | [[papers/PPR-DOI-4F71E857FCD38F72.md\|Pseudospectral Bounds for Transient Amplification in Coupled Gradient Descent]] | official-arxiv+datacite (Sep 20) |
| M07 | Direct neural and ML pseudospectra | paper | existing canonical note reused (Sep 20 `M07`) | [[papers/PPR-DOI-368A0F5D9F670DD9.md\|DAGGER: Gradient-Free Construction of Transiently Amplifying Networks under Hard Connectivity Constraints]] | official-arxiv+datacite (Sep 20) |
| N01 | Adjacent neural dynamics and memory | paper | existing canonical note reused (Sep 20 `N02`) | [[papers/PPR-DOI-AC218189AD6F9781.md\|Memory traces in dynamical systems]] | crossref (Sep 20) |
| N02 | Adjacent neural dynamics and memory | paper | existing canonical note reused (Sep 20 `N03`) | [[papers/PPR-DOI-CC1DC1DDE2C9B43B.md\|Balanced Amplification: A New Mechanism of Selective Amplification of Neural Activity Patterns]] | crossref (Sep 20) |
| N03 | Adjacent neural dynamics and memory | paper | existing canonical note reused (Sep 20 `N04`) | [[papers/PPR-DOI-F8EC42D93629379D.md\|Non-normal amplification in random balanced neuronal networks]] | crossref (Sep 20) |
| N04 | Adjacent neural dynamics and memory | paper | existing canonical note reused (Sep 20 `N05`) | [[papers/PPR-DOI-BB6815AED13C27E4.md\|Optimal Control of Transient Dynamics in Balanced Networks Supports Generation of Complex Movements]] | crossref (Sep 20) |
| N05 | Adjacent neural dynamics and memory | paper | existing canonical note reused (Sep 20 `N01`) | [[papers/PPR-DOI-A9765CBE55FFAEBF.md\|Non-normal Recurrent Neural Network (nnRNN): learning long time dependencies while improving expressivity with transient dynamics]] | official-arxiv+datacite (Sep 20) |
| N06 | Adjacent neural dynamics and memory | paper | existing canonical note reused (Sep 20 `N06`) | [[papers/PPR-DOI-633679529332AD96.md\|Coding with transient trajectories in recurrent neural networks]] | crossref (Sep 20) |
| N07 | Adjacent neural dynamics and memory | paper | existing canonical note reused (Sep 20 `N07`) | [[papers/PPR-DOI-1166A1E3FF089F22.md\|Regimes and mechanisms of transient amplification in abstract and biological neural networks]] | crossref (Sep 20) |
| N08 | Adjacent neural dynamics and memory | paper | existing canonical note reused (Sep 20 `N08`) | [[papers/PPR-DOI-6A1F6EC15F09B684.md\|Non-normality in neural networks]] | crossref (Sep 20) |
| N09 | Adjacent neural dynamics and memory | paper | existing canonical note reused (Sep 20 `N09`) | [[papers/PPR-DOI-18430D4DFC9A8E5F.md\|Non-normality, reactivity, and intrinsic stochasticity in neural dynamics: a non-equilibrium potential approach]] | official-arxiv+datacite (Sep 20) |
| N10 | Adjacent neural dynamics and memory | paper | existing canonical note reused (Sep 20 `N10`) | [[papers/PPR-DOI-B08B7C957A0E00EC.md\|Non-normal Dynamics on Non-reciprocal Networks: Reactivity and Effective Dimensionality in Neural Circuits]] | official-arxiv+datacite (Sep 20) |
| A01 | Transformers, optimizers, and mechanistic interpretability | paper | existing canonical note reused (Sep 20 `M06`) | [[papers/PPR-DOI-004248987B5D40B8.md\|Transient Reserves, Sink Dampers, and the Failure of Eigenvalue Reasoning in the Attention Propagator]] | official-arxiv+datacite (Sep 20) |
| A02 | Transformers, optimizers, and mechanistic interpretability | paper | existing canonical note reused (Sep 20 `A01`) | [[papers/PPR-DOI-531093E7A61D71D3.md\|Dynamics of the Transformer Residual Stream: Coupling Spectral Geometry to Network Topology]] | official-arxiv+datacite (Sep 20) |
| A03 | Transformers, optimizers, and mechanistic interpretability | paper | existing canonical note reused (Sep 20 `A03`) | [[papers/PPR-DOI-669D5695D0730A16.md\|Transient growth of accelerated optimization algorithms]] | official-arxiv+datacite (Sep 20) |
| A04 | Transformers, optimizers, and mechanistic interpretability | paper | existing canonical note reused (Sep 20 `M04`) | [[papers/PPR-DOI-EA1C723DA29047FF.md\|Non-normal spectral signatures of instability in neural network training dynamics]] | official-arxiv+datacite (Sep 20) |
| A05 | Transformers, optimizers, and mechanistic interpretability | paper | existing canonical note reused (Sep 20 `M05`) | [[papers/PPR-DOI-4F71E857FCD38F72.md\|Pseudospectral Bounds for Transient Amplification in Coupled Gradient Descent]] | official-arxiv+datacite (Sep 20) |
| A06 | Transformers, optimizers, and mechanistic interpretability | paper | existing canonical note reused (Sep 20 `A04`) | [[papers/PPR-DOI-5F2930A99AB41952.md\|Spectral Conditioning of Attention Improves Transformer Performance]] | official-arxiv+datacite (Sep 20) |
| A07 | Transformers, optimizers, and mechanistic interpretability | paper | existing canonical note reused (Sep 20 `A05`) | [[papers/PPR-DOI-65D3E58EAA641D00.md\|On the Stability of the Jacobian Matrix in Deep Neural Networks]] | official-arxiv+datacite (Sep 20) |
| A08 | Transformers, optimizers, and mechanistic interpretability | research-post | typed resource; retained in Sep 20 synthesis as `L01` | Power Steering (research-post) — [LessWrong](https://www.lesswrong.com/posts/EAE9u4YnE75eoiWDg/power-steering-behavior-steering-via-layer-to-layer-jacobian) | Sep 20 web-extract-ok |
| A09 | Transformers, optimizers, and mechanistic interpretability | research-post | typed resource; retained in Sep 20 synthesis as `L03` | Deep Causal Transcoding (research-post) — [LessWrong](https://www.lesswrong.com/posts/fSRg5qs9TPbNy3sm5/deep-causal-transcoding-a-framework-for-mechanistically) | Sep 20 web-extract-ok |

## Machine-readable coverage

- `generated/pseudospectra-origins-digest-20260921-coverage.json`
- One disposition, source row hash, and (where applicable) canonical note hash per supplied ID.

## Bearing on a small-ViT/CIFAR pseudospectra experiment

Nothing in this digest is an executed CIFAR or ViT pseudospectrum result. The closest external precedents remain Sep 20 `M01` (RNN recurrent-weight pseudospectra), `M06` (attention-propagator pseudospectra/Kreiss quantities in GPT-2/Pythia/Llama), and `A01` (residual-stream Jacobian products and Schur surgery). The digest's protocol section (pick the operator; measure direct Jacobian gains before resolvent contours; restrict to an input–output readout; include same-eigenvalue Schur and magnitude-matched random controls; report typical as well as worst-case gain) is a proposal that any 9D experiment contract must freeze before outcomes. The recall gate for such an experiment is **not** cleared by this note: first-party source repositories were searched only for the eight new author names and terms (`Landau`, `Varah`, `Godunov`, `Descloux`, `Nachtigal`, `Orr-Sommerfeld`, `Kreiss`, `spectral portrait`; 0 relevant hits at snapshot `corpus-92b04db81c08890e2d3e26df`), not for existing 9D spectral/ViT/CIFAR work.

## Audit trail

- Corpus snapshot ID from [[Corpus Snapshot Receipt]]: `corpus-92b04db81c08890e2d3e26df`
- Search queries: curated-layer `search_files` for `pseudospectr`, `Varah|Landau|Godunov|Descloux|Nachtigal|Toh|Kreiss Matrix Theorem|Orr.Sommerfeld|Reddy`; source-corpus `scripts/corpus.py search` for each of the eight terms above (only `Kreiss` returned one hit, an unrelated author surname in `9d-reasoning/citations/citations.md`).
- Original sources reopened: Crossref work records for all 8 new DOIs; Oxford bibliography page; EUDML record 193319; Stanford CS-TR URL (404).
- Quotations verified: Oxford bibliography citation strings copied from the fetched page; Crossref abstracts copied verbatim after MathML stripping.
- Duplicate and independence groups checked: 6 within-digest repeats collapsed; Landau 1975/1976/1977 share one author and are one research line, not three independent votes; Nachtigal–Reddy–Trefethen, Reddy–Schmid–Henningson, Toh–Trefethen, and the Sep 20 Trefethen papers share the Trefethen/Reddy group lineage.

## Supplied digest

The material below is preserved verbatim from the submitted artifact. Its interpretive descriptions are curator-supplied context, not automatically author claims.

<!-- BEGIN VERBATIM SOURCE ARTIFACT: SHA256 340930efd6650d55a901a1df22917eaf04b6558708aa5b1c538f8c2c358d3671 -->
i want to make a short experiment with a small ViT on CIFAR on the topic of analyzing pseudospectra. first, can you add all of these papers to our obsidian vault? # Pseudospectra, Non-Normality, and Hidden Amplification: From the 1970s Origins to Deep Learning and Mechanistic Interpretability

## Executive summary

The core pseudospectra story starts before the word “pseudospectra” became standard. The early trail runs through approximate eigenvalues, invariant-subspace perturbation, spectral approximation, non-Hermitian kernels, laser resonators, and Godunov-style “spectral portraits,” with Varah’s 1967 Stanford report, Landau’s 1975–1977 papers, Descloux–Nassif–Rappaz’s 1978 spectral-approximation work, Varah’s 1979 matrix-separation paper, and Godunov–Kirilyuk–Kostin’s 1990 spectral-portrait preprint forming the pre-Trefethen spine according to the Oxford Pseudospectra Gateway bibliography ([Oxford Pseudospectra bibliography](https://www.cs.ox.ac.uk/pseudospectra/biblio.html)). Trefethen’s 1990s papers then made pseudospectra a mainstream diagnostic for non-normal matrices and operators, especially by connecting resolvent growth, transient behavior, instability, and hydrodynamic examples where eigenvalues alone mislead ([Trefethen 1997](https://people.maths.ox.ac.uk/trefethen/publication/PDF/1997_72.pdf), [Hydrodynamic Stability Without Eigenvalues](https://people.maths.ox.ac.uk/trefethen/publication/PDF/1993_57.pdf)).

The modern mathematical foundation is Trefethen and Embree’s 2005 book, which frames pseudospectra as a remedy for the limitations of eigenvalue-only reasoning when matrices or operators are far from normal ([Trefethen and Embree book excerpt](https://beckassets.blob.core.windows.net/product/preamble/560317/9780691119465_intro_001.pdf)). The operational definition to keep in view is that \( \Lambda_\varepsilon(A) \) can be defined equivalently through eigenvalues of \(A+E\), small singular values of \(zI-A\), or large resolvent norms, and these equivalences are summarized in Trefethen’s lecture notes and the Scholarpedia article ([Trefethen lecture](https://people.maths.ox.ac.uk/trefethen/outline2.pdf), [Scholarpedia](http://www.scholarpedia.org/article/Pseudospectrum)).

For deep learning and mechanistic interpretability, the direct literature is still thin. The strongest direct neural precedents are Sengupta and Friston’s RNN robustness paper using pseudospectra, Detorakis et al.’s random-feedback contrastive Hebbian learning paper with pseudospectral feedback-matrix analysis, Li Hengyu’s 2026 attention-propagator pseudospectrum/Kreiss study, and Ghosh/Ariq-style 2026 optimizer or coupled-gradient preprints ([Sengupta and Friston](https://arxiv.org/abs/1804.11313v1), [Detorakis et al.](https://arxiv.org/abs/1806.07406), [Li Hengyu](https://arxiv.org/html/2607.09279v1), [Ghosh](https://arxiv.org/html/2605.23476v1), [Ariq](https://arxiv.org/html/2606.04031v1)). Most other ML-relevant work is adjacent: non-normal RNN architectures, transient neural trajectories, balanced amplification, layer-Jacobian steering, Schur-surgery transformer analyses, and Jacobian singular-vector methods that measure amplification but do not compute pseudospectra ([Kerg et al.](https://arxiv.org/abs/1905.12080), [Bondanelli and Ostojic](https://pmc.ncbi.nlm.nih.gov/articles/PMC7043794/), [Fernando and Guitchounts](https://arxiv.org/html/2605.14258v1), [Power Steering](https://www.lesswrong.com/posts/EAE9u4YnE75eoiWDg/power-steering-behavior-steering-via-layer-to-layer-jacobian)).

## How to read the field

The most important boundary is that pseudospectra are not “semantic activation-space heatmaps.” They are regions of the complex plane tied to an operator, a norm, and a perturbation model. The Oxford introduction emphasizes that normal matrices have pseudospectra that are just disks around eigenvalues, while non-normal matrices can have much larger pseudospectral sets because eigenvalues can be highly sensitive and transient growth can occur even when asymptotic eigenvalues look stable ([Oxford introduction](https://www.cs.ox.ac.uk/pseudospectra/intro.html)).

For model inspection, three questions must stay separate. A small operator edit moving eigenvalues is a pseudospectral perturbation question; a small initial-state disturbance growing before decay is a transient-growth question involving \(e^{tA}\) or \(A^k\); and a small ongoing input producing a large measured output is an input-output gain question involving \(C(zI-A)^{-1}B\), not just a whole-state resolvent norm ([Trefethen 1997](https://people.maths.ox.ac.uk/trefethen/publication/PDF/1997_72.pdf), [Hansson and Tegling](https://arxiv.org/abs/2210.08903v1)). This matters for transformers: attention matrices, layer Jacobians, optimizer-update Jacobians, recurrent hidden-state maps, and learned WAM transition operators are different operators and should not be conflated.

## Must-read spine

| Tier | Source | Why it matters | Boundary |
|---|---|---|---|
| Origins | [Oxford Pseudospectra bibliography](https://www.cs.ox.ac.uk/pseudospectra/biblio.html) | Best single public guide to pre-term and synonymous literature, including Varah, Landau, Godunov, Chatelin/Frayssé, and spectral-value-set work. | Bibliography, not a proof source for every item. |
| Foundations | [Trefethen 1997, *Pseudospectra of Linear Operators*](https://people.maths.ox.ac.uk/trefethen/publication/PDF/1997_72.pdf) | Canonical SIAM Review article tying spectra, resolvents, non-normality, semigroups, and operator examples together. | Not ML-specific. |
| Foundations | [Trefethen and Embree 2005, *Spectra and Pseudospectra*](https://beckassets.blob.core.windows.net/product/preamble/560317/9780691119465_intro_001.pdf) | Central book-length reference on behavior of non-normal matrices and operators. | The linked source is an excerpt, not the full book. |
| Fluid / empirical shock | [Trefethen et al. 1993, *Hydrodynamic Stability Without Eigenvalues*](https://people.maths.ox.ac.uk/trefethen/publication/PDF/1993_57.pdf) | Classic demonstration that eigenvalue stability can miss large transient disturbance growth in shear flows. | Fluid mechanics, not neural models. |
| Computation | [Trefethen 1999, *Computation of Pseudospectra*](https://www.cambridge.org/core/journals/acta-numerica/article/computation-of-pseudospectra/2749EE6CE8257502928AF6BDD233C038) | Reviews numerical computation beyond naive grid SVD. | Large neural operators need additional scalable approximations. |
| Theorem toolkit | [Embree and Trefethen 2001, *Generalizing Eigenvalue Theorems to Pseudospectra*](https://people.maths.ox.ac.uk/~trefethen/publication/PDF/2001_94.pdf) | Shows how many eigenvalue facts become pseudospectral facts at \(\varepsilon>0\). | Does not cover every transient-bound theorem. |
| Limits | [Ransford, *Pseudospectra and Matrix Behaviour*](https://www.analyse.mat.ulaval.ca/abstracts/2010-01.pdf) | Warns that identical pseudospectra do not determine all matrix-power behavior. | Mathematical counterweight to overclaiming. |
| Limits | [Ostermann 2020/2021, *Pseudospectra and Simultaneous Power Control*](https://www.arxiv.org/abs/2011.11154) | Constructs matrices with identical pseudospectra and arbitrarily different power norms at chosen times. | Finite-dimensional functional analysis, not ML. |
| Neural direct | [Sengupta and Friston 2018, *How Robust are Deep Neural Networks?*](https://arxiv.org/abs/1804.11313v1) | Directly uses \(\varepsilon\)-pseudospectra to analyze recurrent network robustness. | RNN/LSTM/GRU weight analysis, not full transformer computation. |
| Transformer direct | [Li Hengyu 2026, *Transient Reserves, Sink Dampers…*](https://arxiv.org/html/2607.09279v1) | Closest direct transformer-era use of pseudospectra/Kreiss quantities for causal attention propagators. | Attention-only; omits OV/MLP/full residual computation. |
| Transformer adjacent | [Fernando and Guitchounts 2026](https://arxiv.org/html/2605.14258v1) | Studies Jacobian products and Schur-structure interventions in transformer residual streams. | Non-normality adjacent, not a pseudospectrum method. |
| Mech-interp adjacent | [Power Steering](https://www.lesswrong.com/posts/EAE9u4YnE75eoiWDg/power-steering-behavior-steering-via-layer-to-layer-jacobian) | Uses layer-to-layer Jacobian singular vectors to find high-gain steering directions. | SVD/Jacobian gain, not resolvent/pseudospectra. |

## Historical and mathematical foundations

| ID | Source | Significance | Relevance to current ML inspection |
|---|---|---|---|
| H01 | J. M. Varah, *The computation of bounds for the invariant subspaces of a general matrix operator* (1967) | Oxford’s bibliography lists this Stanford technical report as a relevant early entry in the pseudospectra literature ([Oxford bibliography](https://www.cs.ox.ac.uk/pseudospectra/biblio.html)). | Important origin for singular-value/approximate-eigenvalue thinking, but source availability is limited. |
| H02 | H. J. Landau, *On Szegö’s eigenvalue distribution theory and non-Hermitian kernels* (1975) | Oxford lists Landau’s 1975 non-Hermitian-kernel paper among pre-term pseudospectral literature ([Oxford bibliography](https://www.cs.ox.ac.uk/pseudospectra/biblio.html)). | Shows that non-Hermitian/eigenvalue-distribution sensitivity predates ML by decades. |
| H03 | H. J. Landau, *Loss in unstable resonators* (1976) | Oxford lists Landau’s resonator paper as part of the early approximate-eigenvalue/pseudospectral line ([Oxford bibliography](https://www.cs.ox.ac.uk/pseudospectra/biblio.html)). | Useful physical example of non-normal/open-system behavior. |
| H04 | H. J. Landau, *The notion of approximate eigenvalues applied to an integral equation of laser theory* (1977) | Oxford records Landau’s explicit “approximate eigenvalues” use in laser-theory integral equations ([Oxford bibliography](https://www.cs.ox.ac.uk/pseudospectra/biblio.html)). | Helps anchor “pseudomode” intuition before modern terminology. |
| H05 | Jean Descloux, Nabil Nassif, Jacques Rappaz, *On spectral approximation. Part 1. The problem of convergence* (1978) | EUDML lists this ESAIM paper and its 1978 metadata; it is part of the spectral-approximation tradition that overlaps with pseudospectral concerns about spectral pollution and convergence ([EUDML](https://eudml.org/doc/193319)). | Relevant for discretization and approximation reliability, not neural interpretability by itself. |
| H06 | J. M. Varah, *On the separation of two matrices* (1979) | Oxford lists this SIAM Journal on Numerical Analysis paper as part of the bibliography ([Oxford bibliography](https://www.cs.ox.ac.uk/pseudospectra/biblio.html)). | Matrix separation and conditioning background for perturbation-aware spectral analysis. |
| H07 | S. K. Godunov, O. P. Kirilyuk, V. I. Kostin, *Spectral Portraits of Matrices* (1990) | Oxford lists this Russian preprint as “Spectral Portraits of Matrices,” a synonymically close precursor to pseudospectral plots ([Oxford bibliography](https://www.cs.ox.ac.uk/pseudospectra/biblio.html)). | “Spectral portrait” language is close to modern contour visualization of resolvent/singular-value sensitivity. |
| H08 | Nachtigal, Reddy, Trefethen, *How fast are nonsymmetric matrix iterations?* (1992) | Oxford lists this SIAM paper in the pseudospectra bibliography ([Oxford bibliography](https://www.cs.ox.ac.uk/pseudospectra/biblio.html)). | Important for iterative algorithms and non-symmetric/nonnormal convergence behavior. |
| H09 | Trefethen, Trefethen, Reddy, Driscoll, *Hydrodynamic Stability Without Eigenvalues* (1993) | Science paper showing that eigenvalues can fail to predict hydrodynamic transition because non-normal operators can produce large transient growth ([paper](https://people.maths.ox.ac.uk/trefethen/publication/PDF/1993_57.pdf)). | Canonical analogy for hidden amplification in model internals. |
| H10 | Trefethen, *Pseudospectra of linear operators* (1997) | Defines and surveys pseudospectra for matrices/operators, resolvent norms, and non-normal examples ([paper](https://people.maths.ox.ac.uk/trefethen/publication/PDF/1997_72.pdf)). | The mathematical entry point to cite before any ML adaptation. |
| H11 | Böttcher and Lindner, *Pseudospectrum* (2008) | Scholarpedia gives concise definitions, equivalent characterizations, pseudomodes, and perturbation views ([Scholarpedia](http://www.scholarpedia.org/article/Pseudospectrum)). | Good canonical definition source. |

## Computation, algorithms, and software

| ID | Source | Significance | Boundary |
|---|---|---|---|
| C01 | Trefethen, *Computation of Pseudospectra* (1999) | Reviews computational methods and emphasizes that pseudospectrum computation is more than grid SVD ([Acta Numerica](https://www.cambridge.org/core/journals/acta-numerica/article/computation-of-pseudospectra/2749EE6CE8257502928AF6BDD233C038)). | Large LLM-scale operators still require approximations. |
| C02 | EigTool / Wright and Embree | MATLAB package for computing and visualizing pseudospectra of dense and sparse matrices ([EigTool page](https://www.cs.ox.ac.uk/pseudospectra/eigtool/), [GitHub](https://github.com/eigtool/eigtool)). | Practical for matrix examples, not turnkey for full transformer Jacobians. |
| C03 | Burke, Lewis, Overton, *Robust stability and a criss-cross algorithm for pseudospectra* (2003) | Computes pseudospectral abscissa and robust stability via a criss-cross algorithm ([paper](http://sites.math.washington.edu/~burke/papers/reprints/47-criss-cross.pdf)). | Robust-stability computation, not neural representation analysis. |
| C04 | Embree and Keeler, *Pseudospectra of Matrix Pencils for Transient Analysis of Differential-Algebraic Equations* (2016/2017) | Extends pseudospectral transient analysis to matrix pencils and constrained dynamics, with Kreiss/numerical-abscissa style bounds ([arXiv](https://arxiv.org/html/1601.00044v3)). | Useful when dynamics are not a plain square \(A\). |
| C05 | Hansson and Tegling, *Input-Output Pseudospectral Bounds…* (2022) | Introduces input-output pseudospectral bounds using where perturbations enter and outputs are measured ([arXiv](https://arxiv.org/abs/2210.08903v1)). | This is the right bridge for task/logit-specific model inspection. |
| C06 | Kostić, Cvetković, Cvetković, *Scalable Pseudospectral Analysis via Low-Rank Approximations of Dynamical Systems* (2026) | Develops low-rank resolvent characterizations and scalable pseudospectral approximations for dynamical systems ([arXiv PDF](https://arxiv.org/pdf/2602.01721)). | More promising for large learned operators than brute-force contours. |
| C07 | Punia, Kumar, Lal, *Neural-Guided Domain Restriction…* (2026) | Uses neural classifiers to accelerate pseudospectra computation for structured non-normal banded matrices ([arXiv](https://arxiv.org/html/2605.04550v1)). | ML for computing pseudospectra, not pseudospectra for interpreting ML. |

## Control, fluids, and transient growth

| ID | Source | Significance | ML analogy |
|---|---|---|---|
| T01 | Reddy, Schmid, Henningson, and Trefethen / Orr–Sommerfeld pseudospectra line | Oxford’s bibliography includes Reddy/Trefethen-era hydrodynamic stability and Orr–Sommerfeld pseudospectra as major applications ([Oxford bibliography](https://www.cs.ox.ac.uk/pseudospectra/biblio.html)). | Linearized dynamics can be asymptotically stable yet practically amplifying. |
| T02 | Trefethen et al., *Hydrodynamic Stability Without Eigenvalues* (1993) | Demonstrates why eigenvalue-only stability fails in fluid transition problems ([paper](https://people.maths.ox.ac.uk/trefethen/publication/PDF/1993_57.pdf)). | Standard cautionary example for residual-stream or optimizer Jacobians. |
| T03 | Toh and Trefethen, *The Kreiss Matrix Theorem on a General Complex Domain* (1999) | Oxford lists this as a Kreiss-theorem reference connecting pseudospectra and transient growth ([Oxford bibliography](https://www.cs.ox.ac.uk/pseudospectra/biblio.html)). | Bounds matter, but constants and finite dimensionality matter too. |
| T04 | Frame and Towne, *Beyond Optimal Disturbances* (2024) | Shows expected transient amplification depends on disturbance covariance, not only worst-case optimal perturbations ([Cambridge PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D4C8ADCA45E1012800152DB2DF841EDC/S0022112024001009a.pdf/beyond_optimal_disturbances_a_statistical_framework_for_transient_growth.pdf)). | Avoid overinterpreting adversarial max-gain directions as typical behavior. |
| T05 | Kai, Frame, Towne, *Data-Driven Transient Growth Analysis* (2025) | Estimates transient growth from input-output data rather than explicit operators ([arXiv](https://arxiv.org/abs/2507.02525)). | Relevant if full model Jacobians are unavailable. |
| T06 | Hansson and Tegling, input-output pseudospectra (2022) | Uses \(C(zI-A)^{-1}B\)-style reasoning instead of whole-state gain ([arXiv](https://arxiv.org/abs/2210.08903v1)). | Best bridge to “which output/logit/skill changes?” |

## Limits and disconfirmation

| ID | Source | Finding | Why it matters |
|---|---|---|---|
| L01 | Ransford, *Pseudospectra and Matrix Behaviour* | Identical pseudospectra do not generally determine all matrix behavior or power norms ([paper](https://www.analyse.mat.ulaval.ca/abstracts/2010-01.pdf)). | Pseudospectra are not a complete dynamics fingerprint. |
| L02 | Ostermann, *Pseudospectra and Simultaneous Power Control* | Constructs matrices with identical pseudospectra but arbitrarily different norms at specified powers ([arXiv](https://www.arxiv.org/abs/2011.11154)). | Direct antidote to “pseudospectrum explains everything.” |
| L03 | Scholarpedia, structured/alternative variants | The Scholarpedia entry distinguishes equivalent definitions and discusses perturbation/pseudomode viewpoints ([Scholarpedia](http://www.scholarpedia.org/article/Pseudospectrum)). | Need declare norm and perturbation class. |
| L04 | Rump, structured perturbations | Structured pseudospectra can differ when perturbations are constrained, and arbitrary matrix edits may not be physically feasible ([Rump PDF](https://www.tuhh.de/ti3/paper/rump/Ru05.pdf)). | Neural weight edits, activation edits, and data interventions are different perturbation classes. |

## Direct neural and ML pseudospectra

| ID | Source | Contribution | Boundary |
|---|---|---|---|
| M01 | Sengupta and Friston, *How Robust are Deep Neural Networks?* (2018) | Uses \(\epsilon\)-pseudospectra to analyze robustness of RNN/LSTM/GRU recurrent weights on benchmark tasks ([arXiv](https://arxiv.org/abs/1804.11313v1)). | Weight-matrix analysis does not fully cover gated nonlinear dynamics. |
| M02 | Detorakis, Bartley, Neftci, *Contrastive Hebbian Learning with Random Feedback Weights* (2018/2019) | Uses random feedback weights and analyzes feedback-matrix pseudospectra in learning dynamics ([arXiv](https://arxiv.org/abs/1806.07406)). | CHL/random-feedback setting, not transformer interpretability. |
| M03 | Basterrech, *Exploring the Impact of Pseudospectra on the Stability of Echo State Networks* (2024 slides) | Reservoir/ESN-focused pseudospectral stability proposal ([slides](https://indico.nbi.ku.dk/event/2067/contributions/15513/attachments/4754/7600/RNN_RC_Slides%20(7).pdf)). | Slide/research-program level rather than mature paper. |
| M04 | Li Hengyu, *Transient Reserves, Sink Dampers…* (2026) | Computes pseudospectra, Kreiss quantities, and transient persistence for causal attention propagators in GPT-2/Pythia/Llama-style models ([arXiv](https://arxiv.org/html/2607.09279v1)). | Attention-only operator, not full transformer forward pass. |
| M05 | Ghosh, *Non-normal spectral signatures of instability in neural network training dynamics* (2026) | Studies non-normal optimizer update Jacobians, pseudospectral sensitivity, and transient amplification in training dynamics ([arXiv](https://arxiv.org/html/2605.23476v1)). | Small/synthetic setting and quasi-static optimizer assumptions. |
| M06 | Ariq, *Pseudospectral Bounds for Transient Amplification in Coupled Gradient Descent* (2026) | Develops pseudospectral bounds for block-coupled gradient-descent Jacobians ([arXiv](https://arxiv.org/html/2606.04031v1)). | Preprint; theorem assumptions need checking before use. |
| M07 | Ferguson, *DAGGER* (2026) | Constructs sparse stable networks with tunable transient amplification and pseudospectral changes under hard connectivity constraints ([arXiv PDF](https://arxiv.org/pdf/2606.01227)). | Synthetic network construction, not inspection of pretrained models. |

## Adjacent neural dynamics and memory

| ID | Source | Contribution | Boundary |
|---|---|---|---|
| N01 | Ganguli, Huh, Sompolinsky, *Memory traces in dynamical systems* (2008) | Introduces Fisher memory curves and shows hidden feedforward/non-normal structure can support memory traces ([PubMed](https://pubmed.ncbi.nlm.nih.gov/19020074/)). | Linear/noisy dynamical-system assumptions. |
| N02 | Murphy and Miller, *Balanced Amplification* (2009) | Biological-network mechanism for selective amplification of neural activity patterns ([PubMed](https://pubmed.ncbi.nlm.nih.gov/19249282/)). | No direct pseudospectrum computation. |
| N03 | Hennequin, Vogels, Gerstner, *Nonnormal amplification in random balanced neuronal networks* (2012) | Separates fast non-normal amplification from slow near-critical amplification ([arXiv](https://arxiv.org/abs/1204.2945)). | Biological/random balanced networks. |
| N04 | Hennequin, Vogels, Gerstner, *Optimal control of transient dynamics…* (2014) | Shows transient dynamics in balanced networks can support complex movement generation ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6364799/)). | Functional neural-control model, not ML interpretability. |
| N05 | Kerg et al., *Non-normal Recurrent Neural Network* (2019) | Schur-based RNN parameterization enables transient dynamics while improving expressivity ([arXiv](https://arxiv.org/abs/1905.12080)). | Architecture paper, not pseudospectrum diagnostic. |
| N06 | Bondanelli and Ostojic, *Coding with transient trajectories in recurrent neural networks* (2020) | Connects amplified inputs/readouts, propagator SVDs, and pseudospectra/Kreiss bounds in recurrent-network coding ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7043794/)). | Near-fixed-point/linear recurrent analysis. |
| N07 | Christodoulou, Vogels, Agnes, *Regimes and mechanisms of transient amplification…* (2022) | Varies eigenvalues and Schur/feedforward structure to expose amplification mechanisms ([PLoS/PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC9377633/)). | Abstract/biological network focus. |
| N08 | Kumar and Bouchard, *Non-normality in Neural Networks* (2022) | Explains how non-normal dynamics can separate high-variance PCA directions from predictive-information/DCA directions ([PDF](https://redwood.berkeley.edu/wp-content/uploads/2025/11/2022Kumar.pdf)). | Neuroscience/dimensionality reduction, not transformers. |
| N09 | di Santo et al., non-normality/reactivity/non-equilibrium potential | Studies stochastic excursions and avalanches in excitatory/inhibitory dynamics ([ar5iv](https://ar5iv.labs.arxiv.org/html/1803.07858)). | Adjacent nonlinear reactivity, not resolvent contours. |
| N10 | Poggialini et al., non-normal dynamics on non-reciprocal networks | Connects local/network non-normality to reactivity and effective dimensionality ([ar5iv](https://ar5iv.labs.arxiv.org/html/2507.19127)). | Network dynamics, not trained model inspection. |

## Transformers, optimizers, and mechanistic interpretability

| ID | Source | Contribution | Boundary |
|---|---|---|---|
| A01 | Li Hengyu, attention propagator pseudospectra (2026) | Direct pseudospectral/Kreiss analysis of causal attention as a forward-pass propagator ([arXiv](https://arxiv.org/html/2607.09279v1)). | Most direct transformer hit, but still attention-only. |
| A02 | Fernando and Guitchounts, transformer residual stream dynamics (2026) | Uses layer Jacobian products and Schur-structure interventions preserving eigenvalues to study residual-stream transport ([arXiv](https://arxiv.org/html/2605.14258v1)). | Non-normality adjacent; no contour pseudospectra. |
| A03 | Mohammadi, Samuelson, Jovanović, *Transient growth of accelerated optimization algorithms* (2021) | Shows heavy-ball/Nesterov-style methods can have non-normal transient growth despite asymptotic stability ([arXiv PDF](https://arxiv.org/pdf/2103.08017)). | Convex/quadratic optimization regime. |
| A04 | Ghosh, optimizer non-normality (2026) | Studies non-normal linearized optimizer dynamics and pseudospectra for neural training instability ([arXiv](https://arxiv.org/html/2605.23476v1)). | Early preprint; limited empirical substrate. |
| A05 | Ariq, coupled gradient descent (2026) | Pseudospectral bounds for coupled-gradient Jacobians and transient amplification ([arXiv](https://arxiv.org/html/2606.04031v1)). | Mathematical local model, not full training runs. |
| A06 | Saratchandran and Lucey, *Spectral Conditioning of Attention Improves Transformer Performance* (2026) | Adjusts attention projections via a Jacobian-conditioning bound ([arXiv](https://arxiv.org/html/2603.07162v1)). | Singular-value conditioning, not pseudospectra. |
| A07 | Dadoun et al., *On the Stability of the Jacobian Matrix in Deep Neural Networks* (2025) | Analyzes Jacobian-product spectral norms with sparse/correlated weights and pruning ([arXiv](https://arxiv.org/html/2506.08764v1)). | Spectral norm/Jacobian theory, not resolvent analysis. |
| A08 | Power Steering | Uses layer-to-layer Jacobian singular vectors to find steering directions ([LessWrong](https://www.lesswrong.com/posts/EAE9u4YnE75eoiWDg/power-steering-behavior-steering-via-layer-to-layer-jacobian)). | Practical high-gain directions, not non-normal resolvent analysis. |
| A09 | Deep Causal Transcoding | Models causal interventions through deep transformer slices and discusses Jacobian/SVD-style effects ([LessWrong](https://www.lesswrong.com/posts/fSRg5qs9TPbNy3sm5/deep-causal-transcoding-a-framework-for-mechanistically)). | Mechanistic intervention model, not pseudospectra. |

## What to add to a 9D/model-inspection protocol

First, pick the operator. For a transformer, attention-only, MLP-only, residual-block Jacobian, layer-to-layer Jacobian, and full prompt-conditioned end-to-end Jacobian answer different questions. For training, the operator must include optimizer state if the question is about update dynamics. For recurrent or WAM-like systems, the relevant operator may be a learned latent-transition map or a product of time-varying Jacobians, not a single static matrix.

Second, report direct gains before explanations. Singular vectors of a finite Jacobian, realized finite perturbations, and input-output gains should be measured before adding resolvent contours. Pseudospectra become explanatory only if they predict more than ordinary singular values or local Jacobian norms.

Third, use input-output restriction. Whole-hidden-state worst-case amplification may never reach the output that matters, while \(C(zI-A)^{-1}B\)-style analysis asks where perturbations enter and what measured output changes ([Hansson and Tegling](https://arxiv.org/abs/2210.08903v1)). For mechanistic interpretability this means measuring task logits, failure probabilities, retained skill, or a declared downstream observable, not just hidden-state norm growth.

Fourth, include controls that separate mechanisms. Compare same-eigenvalue Schur edits, singular-vector steering, random magnitude-matched directions, input-output-matched controls, and multiple perturbation sizes. Ransford and Ostermann show why pseudospectra alone cannot be treated as a complete finite-time dynamics fingerprint ([Ransford](https://www.analyse.mat.ulaval.ca/abstracts/2010-01.pdf), [Ostermann](https://www.arxiv.org/abs/2011.11154)).

## Open cells for deep learning and mech interp

| Open cell | Current closest work | Missing experiment |
|---|---|---|
| Full transformer residual-block pseudospectra | Attention propagator pseudospectra and residual-stream Schur/Jacobian analysis ([Li Hengyu](https://arxiv.org/html/2607.09279v1), [Fernando and Guitchounts](https://arxiv.org/html/2605.14258v1)) | Prompt-conditioned full-block Jacobian or low-rank operator approximation with resolvent/Kreiss analysis. |
| Observable-specific amplification | Input-output pseudospectra in control ([Hansson and Tegling](https://arxiv.org/abs/2210.08903v1)) | \(C\) as task logit/skill/failure readout and \(B\) as activation, token, weight, or data-induced perturbation. |
| Training-update hidden amplification | Optimizer non-normality and coupled-gradient pseudospectral bounds ([Ghosh](https://arxiv.org/html/2605.23476v1), [Ariq](https://arxiv.org/html/2606.04031v1)) | Real optimizer-state Jacobians for practical fine-tuning and robot-policy updates. |
| Representation-space semantic link | Power Steering and Deep Causal Transcoding ([Power Steering](https://www.lesswrong.com/posts/EAE9u4YnE75eoiWDg/power-steering-behavior-steering-via-layer-to-layer-jacobian), [Deep Causal Transcoding](https://www.lesswrong.com/posts/fSRg5qs9TPbNy3sm5/deep-causal-transcoding-a-framework-for-mechanistically)) | Show that non-normal/resolvent directions correspond to stable, interpretable behavior mechanisms rather than arbitrary high-gain directions. |
| WAM/robot latent operator analysis | Current WAM work is increasingly explicit about latent transitions, but mostly not pseudospectral yet. | Compute non-normality/resolvent/input-output gains for learned action-conditioned latent transitions and evaluate whether they predict rollout failure or data-update sensitivity. |

## Practical ranking of what to read first

1. Start with the Oxford introduction, Trefethen’s 1997 SIAM Review paper, and Trefethen and Embree’s book excerpt to fix definitions and avoid conflating spectral-plane contours with semantic directions ([Oxford introduction](https://www.cs.ox.ac.uk/pseudospectra/intro.html), [Trefethen 1997](https://people.maths.ox.ac.uk/trefethen/publication/PDF/1997_72.pdf), [book excerpt](https://beckassets.blob.core.windows.net/product/preamble/560317/9780691119465_intro_001.pdf)).
2. Read Hydrodynamic Stability Without Eigenvalues and the Kreiss/transient-growth material to internalize how stable eigenvalues can coexist with large finite-time excursions ([Trefethen et al. 1993](https://people.maths.ox.ac.uk/trefethen/publication/PDF/1993_57.pdf), [Trefethen lecture](https://people.maths.ox.ac.uk/trefethen/outline2.pdf)).
3. Read input-output pseudospectra before trying to apply this to interpretability, because model inspection usually cares about a chosen readout rather than undifferentiated hidden-state norm ([Hansson and Tegling](https://arxiv.org/abs/2210.08903v1)).
4. Read the direct neural set: Sengupta/Friston, Detorakis et al., Li Hengyu, Ghosh, and Ariq ([Sengupta and Friston](https://arxiv.org/abs/1804.11313v1), [Detorakis et al.](https://arxiv.org/abs/1806.07406), [Li Hengyu](https://arxiv.org/html/2607.09279v1), [Ghosh](https://arxiv.org/html/2605.23476v1), [Ariq](https://arxiv.org/html/2606.04031v1)).
5. Read the adjacent non-normal neural dynamics work for mechanism intuitions, especially Ganguli et al., Hennequin/Vogels/Gerstner, Kerg et al., Bondanelli/Ostojic, and Kumar/Bouchard ([Ganguli et al.](https://pubmed.ncbi.nlm.nih.gov/19020074/), [Hennequin et al.](https://arxiv.org/abs/1204.2945), [Kerg et al.](https://arxiv.org/abs/1905.12080), [Bondanelli and Ostojic](https://pmc.ncbi.nlm.nih.gov/articles/PMC7043794/), [Kumar and Bouchard](https://redwood.berkeley.edu/wp-content/uploads/2025/11/2022Kumar.pdf)).

## Search and evidence note

This map was built from targeted web searches for historical pseudospectra, spectral portraits, approximate eigenvalues, non-normal transient growth, hydrodynamic stability, control input-output pseudospectra, recurrent networks, transformer attention propagators, optimizer dynamics, and mechanistic interpretability Jacobian methods. The Oxford Pseudospectra Gateway bibliography is used as the main evidence source for older technical reports and pre-term literature where no clean web copy was found ([Oxford bibliography](https://www.cs.ox.ac.uk/pseudospectra/biblio.html)). Recent neural and ML entries were included only when a fetched arXiv, PubMed, PMC, LessWrong, or stable PDF page could verify the title and contribution.
<!-- END VERBATIM SOURCE ARTIFACT -->
