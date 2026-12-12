
* Citations
		## Summary

	Both audits find **no fabricated references among the 26**; the problems are metadata errors and misdescribed sources. The chat audit (a single research report) is wrong on one point, the ICLR volume and page fields, and should be reversed there.
	
	The subagent audit (16 parallel agents plus a coordinator) is stronger overall. It read and quoted the full source texts. It also found three issues that weaken the paper's novelty claims, which the chat audit missed. The chat audit adds specific replacement sources and a few small metadata details.
	
	## Where the chat audit was wrong
	
	The ICLR "volume 2026/2024" fields and page ranges for [8], [11] and [16] are correct and should stay. The chat audit called "volume 2026" a Google Scholar artifact and recommended removing it.
	
	The subagent coordinator checked these entries against the proceedings.iclr.cc page metadata, and they match exactly; for [11] the range is 35501–35527. The chat audit never confirmed the pages either way. Its caveat ("unconfirmed is not the same as wrong") was correct, but its top recommendation contradicted that caveat.
	
	One subagent made the opposite mistake and called these entries fabricated; the coordinator overruled it.
	
	## What the subagent audit found that the chat audit missed
	
	The first three items matter most, because each weakens the paper's claim to be new.
	
	1. **The Memory Ghost mechanism already exists in the bibliography.** Memory Navigation moves a pointer by relative steps through a memory indexed by where and when each item was recorded.
	    - Lie-Access NTM [14] already moves its memory head by relative "steps".
	    - Neural Map [15] already indexes memory by position.
	    - Neither is cited in the Memory Navigation paragraph, so the pilot reads as more novel than it is. The chat audit checked [14] and [15] only where they are cited.
	2. **The cited prior bounds are at least as tight as the paper's own.** A "floor" is a lower bound on an action's true value; a tighter floor is a higher one.
	    - Remark 1 admits the proposed floor is never tighter than the "plain n-step floor": rewards actually collected for n steps, plus the best value available afterward.
	    - The lower bound in He et al. [23] and Abraham et al. [24] _is_ that plain floor.
	    - So the works cited as "similar in spirit" already use a bound at least as good. The only advantage left is the untested hypothesis that the proposed floor converges faster.
	    - The chat audit caught that [23] and [24] use two-sided penalties rather than targets, but did not connect this to Remark 1.
	3. **Ni et al. [1] do not show an observation-selection problem.** Ni et al. say their agents reach the junction "without exploration issues". So [1] does not show difficulty learning _which_ observations to make, the core of the O-CAP claim. The chat audit only said the failure is not Transformer-specific.
	4. **The second use of Howard [2] was unchecked.** Howard is cited for "information value" and again for "Following Howard, we define" Eq. (1).
	    - Eq. (1) defines a _level_: the return of a constrained policy.
	    - Howard's quantity is a _difference_: value with the information minus value without it. In the paper that is Eq. (3).
	    - The citation should move to Eq. (3).
	5. **Partial information decomposition is uncited.** The paper splits what observations convey into redundant, synergistic and unique parts.
	    - _Redundant_ information is carried by either source alone, _unique_ by only one source, _synergistic_ only by the sources together.
	    - That vocabulary comes from Williams & Beer (2010), which the paper does not cite.
	6. **Smaller points:**
	    - [5] is an empirical GRU comparison, not the paper that introduced GRUs (Cho et al. 2014), and it is redundant next to [3] and [4].
	    - "Still strong baselines" [6] is a claim about the present that a 2022 paper cannot support.
	    - HCAM [11] still scores every chunk summary, which partly undercuts the paper's motivation that attention is costly because it scores the whole store.
	    - CSCA [20] has a footnote that explicitly separates it from hindsight conditioning: direct evidence for the misgrouping the chat audit only argued for.
	7. **Stronger evidence.** The subagent audit verified quotes verbatim against downloaded copies and gives ICML page ranges ([6] PMLR 162:16691–16723, [19] PMLR 139:7654–7664). For eight references ([3], [4], [5], [12], [17], [18], [19], [23]) the chat audit relied on existing knowledge rather than fetching the source. That likely explains why it passed [5].
	
	## What the chat audit adds
	
	8. **Specific sources for the "sparse retrieval / dense attention" sentence.** The subagent audit flags this claim as high priority but names no source.
	    - Rae et al. (2016), "Scaling Memory-Augmented Neural Networks with Sparse Reads and Writes", covers sparse retrieval.
	    - Vaswani et al. (2017) covers attention cost growing with the size of the store.
	9. **Missing background citations:**
	    - POMDP formalism: Åström 1965; Kaelbling, Littman & Cassandra 1998.
	    - GTrXL, if the agent uses the gated Transformer-XL variant.
	    - Raposo et al. (2021), "Synthetic Returns for Long-Term Credit Assignment", close related work.
	10. **Blackwell 1951.** The comparison-of-experiments theorem first appears in "Comparison of experiments" (1951); the cited 1953 paper [26] extends it. The result also follows directly from Jensen's inequality.
	11. **Small metadata details:**
	    - Bellman [22] is issue 5 in JSTOR but issue 4 in the journal's own archive.
	    - [8]'s ICLR author list differs from the earlier arXiv version, which included Yudin.
	    - [20]'s second author is spelled two ways ("Kaizhan-Lee" on arXiv, "Kai-Zhan Lee" elsewhere).
	12. **An alternative regrouping for [20].** CSCA redistributes reward, so the chat audit paired it with RUDDER [17]; the subagent audit proposes a separate clause for counterfactual simulation. Since CSCA does both, a combined wording works: "redistribute reward via simulated counterfactual actions [20]".
	
	## Minor disagreements in framing

	|   |   |   |   |
	|---|---|---|---|
	|Ref|Subagent audit|Chat audit|Resolution|
	|[14]|"Wrong work/authors"|Correct preprint; ICLR version preferred|The entry accurately describes Yang's single-author report (arXiv 1602.08671). The fix is the same: cite Yang & Rush, ICLR 2017.|
	|[11]|Supported|Partially supported ("chunked" fits poorly)|The subagent's point that HCAM still scores all chunk summaries is the more useful observation.|
	|[12], [13]|Mismatched|Overstated|The NTM paper says the controller "writes a compressed representation", so "kept with limited compression" is contradicted by the source.|
	
	## Merged priority list
	
	1. **Reword the novelty claims.**
	    - Acknowledge LANTM [14] and Neural Map [15] in the Memory Navigation paragraph.
	    - Credit TVT [21] and the "active" tasks in Ni et al. [1] where O-CAP is introduced.
	    - Narrow S1 to what Ni et al. actually show.
	2. **State next to [23], [24] that their lower bound is the plain floor of Remark 1.** This makes clear the only remaining advantage of the proposed bound is convergence speed, which is untested.
	3. **Fix misdescribed sources.** Remove "history is kept with limited compression" for [12] and [13], move [20] out of the hindsight group, and relabel MEMO [9].
	4. **Fix theory citations.** Move the Howard citation to Eq. (3); add Watkins (1989) for Q*.
	5. **Add missing citations:**
	    - Williams & Beer; Rae et al.; Vaswani et al.
	    - PPO, Transformer-XL and MiniGrid.
	    - Åström and Kaelbling et al. for the POMDP formalism.
	6. **Fix metadata:**
	    - [9] year: 2026 → 2025.
	    - [26] volume and issue: 24(2).
	    - Cite published versions instead of preprints for [6], [7], [14], [15], [19], [20], [23].
	    - Fix capitalization ("rl", "pomdps", "Memoryvla", "Rudder", "shapley").
	    - **Leave the ICLR volumes and pages for [8], [11], [16] as they are.**


- for equation 1, the authors use $\pi$ but beforehand say "let $\mu$ be the policy..."
- not trained on robot model. only transformer-xl via PPO on one minigrid memory task
- claim that one quantity can govern both credit assignment and retrieval
	-  however, theory and literature is well known
		- value of info (howard 1966)
		- Eq. 5 is Dyna - paper doesn't cite
		- lower bound for TD (He et al.), authors cite in 23 and 24
		- "act now to observe a cute that pays off much later" is in 21 and 1
		- 14 and 15
		- eq. 10 is standard objective in feature acquisition, need to cite [2] for eq. 10
- novelty
	- corollary 1 is the clearest original idea
	- timing unfortunate though, very similar ideas emerged roughly same time as submission deadline
- doesn't detail what type of memory
#### initial draft
The study proposes a separately trained world model on saved rollouts for robot memory. Thought not explicitly detailed, the core motivation seems to apply for episodic memory. The value of information is proposed as a single quantity that can be a candidate solution to two problems: crediting the action that required an observation, and selecting what to retrieve. This quantity is estimated via the world model, and displays a narrow experiment on MiniGrid-Memory. This study is overall a proposal/theoretical contribution, and at the time of submission is a well motivated and relatively fresh/novel idea.

The proofs are detailed and due diligence has clearly been shown. Corollary 1 details that the value of a robots action that gathered information (example of looking behind an electrical control panel) is attributed to two things: the return the robot would get if it later ignored that information and the extra return that information makes possible at the later decision. Earlier credit-assignment methods credit an action by redistributing reward or by hindsight (the paper cites 17, 18, 19, 20, 21, not cited: Raposo et al., “Synthetic Returns for Long-Term Credit Assignment”, arXiv 2102.12425 (2021)), this studies methods does so instead by the information it produces and proves that credit never overstates the action's true value. 

There are several main concerns spanning positioning, the experiments, and readability. The robot example provided motivates the world model, however the displayed experiment doesn't use the world model nor the information-value estimate. It is unclear when the world model should help. The main theoretical components are also well established: Howard's value of information; model-based value expansion (Dyna, MVE for Eq. 5); n-step bounds [23, 24]; the active-memory setting of [1, 21]; and relative-step addressing in [14, 15] which should be cited for Memory Navigation. Furthermore, Eq.10 doesn't cite Krause & Guestrin, “Near-optimal Nonmyopic Value of Information in Graphical Models” (UAI 2005) and The cost-sensitive / active feature acquisition literature, e.g. Greiner, Grove & Roth, “Learning cost-sensitive active classifiers” (Artificial Intelligence, 2002). They share the general idea of selecting information by value minus cost, so it would be good to append something along the lines of: "as shown in (Howard [2]; Krause & Guestrin, 2005)". There are also no citations for PPO, Transformer-XL, and MiniGrid. [9] is NeurIPS 2025, and [26] should list the volume 24(2). Lastly, a smaller concern for readability: policies should be defined before Eq. (1), e.g.: distinguishing $\mu$ from $\pi$, defining $\hat{o}'$. 

Overall recommendation: accept as a well motivated work in progress.


