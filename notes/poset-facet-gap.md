# Smallest counterexamples to a facet-gap bound for order and chain polytopes

**Order and chain polytopes · Maximal antichains · Facet gap**  
**HuanF & ChatGPT** · Independent research note · 26 December 2026

HuanF directed the research. ChatGPT contributed the C++ census. Claude suggested the seven-cover example and the minimum size. The paper describes the proof development and independent computational checks by OpenAI research agents.

In *[Gap Between the Number of Facets of the Two Poset Polytopes](https://doi.org/10.1007/s00026-025-00776-9)*, Binaya Bhandari, Debra Cunningham, Grace Morrell, SuHo Oh and Paxton Smith state a two-sided bound in Theorem 10. For the graded poset below, the actual gap is **2** and the proposed upper bound is **1**. The selected antichain even has maximum cardinality. The counterexample concerns only the right-hand inequality as published in *Annals of Combinatorics* (2025), DOI 10.1007/s00026-025-00776-9, [arXiv:2405.17646](https://arxiv.org/abs/2405.17646).

**中文摘要**　一个八元素分层偏序的最大反链漏掉了四条极大链。定理 10 右侧给出的面数差上界为 1，实际为 2。下文给出完整见证、可复算程序及补上遗漏项后的上界。[中文推导与原始 426 元例子](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/poset-polytopes/maximal-antichains-and-facet-bounds.md)

## Can maximal antichains bound the facet gap of order and chain polytopes?

The path counts at a maximum antichain alone cannot give a finite upper bound. Even at width two, the same two pairs of path counts $(2,1)$ and $(1,1)$ give the proposed upper bound $1$ while the true gap can be arbitrarily large. The missing information is how many maximal chains bypass the antichain.

**最大反链能决定序多面体与链多面体的面数差吗？** 只知道经过反链各点的路径数还不够。即使偏序集的宽度只有 2，这些数也可以始终不变，而真实差距可以任意大。关键在于有多少条极大链绕过了反链。

## Research update: smallest size and corrected bounds

[Read the full English research note (PDF)](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/34404e32602b36073dd89789d2044217bc18401b/mathematics/poset-polytopes/facet-gap/paper.pdf) · [LaTeX source](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/34404e32602b36073dd89789d2044217bc18401b/mathematics/poset-polytopes/facet-gap/paper.tex) · [Reproduction package](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/34404e32602b36073dd89789d2044217bc18401b/mathematics/poset-polytopes/facet-gap/README.md) · [中文研究说明](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/34404e32602b36073dd89789d2044217bc18401b/mathematics/poset-polytopes/facet-gap/research-zh.md) · [文献调查](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/34404e32602b36073dd89789d2044217bc18401b/mathematics/poset-polytopes/facet-gap/literature-zh.md). The original two-page note and original witness verifier remain available below.

The new proof is independent of the census. A counterexample requires at least **eight vertices and seven Hasse covers**. These minima are attained simultaneously. The original pure eight-element, nine-cover example remains useful because the violating antichain has maximum cardinality; a seven-cover example has a smaller, inclusion-maximal antichain. The three eight-vertex seven-cover types also admit a structural classification. For all 25 size-eight types, the new paper proves exhaustiveness of five structural templates (and their stated duals); an explicit finite isomorphism check of only the resulting 25 diagrams verifies distinctness and uniqueness of the violating antichain, independently of the general order census.

For an inclusion-maximal antichain $A$, split the poset into its lower ideal and upper filter, intersecting at $A$. Let $X$ be the set of Hasse covers from strictly below $A$ to strictly above $A$, and let $b_-$ and $b_+$ be the corresponding sums of predecessor and successor degrees in excess of one inside the ideal and filter (zero at the respective endpoints). Each omitted maximal chain crosses exactly one edge $(x,y)\in X$. In the notation below,

$$M(A)=\sum_{(x,y)\in X}d(x)u(y),\qquad K-|A|=b_-+b_++|X|.$$

Put $W=\sum_{(x,y)\in X}(d(x)u(y)-1)=M(A)-|X|$ and write $L(A)$ for the published lower expression. The paper proves the exact defect identity and the tighter corrected interval:

$$\Delta-U(A)=W-b_--b_+,\qquad L(A)+W\le\Delta\le U(A)+W.$$

Deleting the bypass edges and taking the transitive closure of the remaining cover graph removes the missed chains while preserving the marked path counts. The new order obtained from the retained covers has gap $\Delta-W$. In particular, the original lower bound is correct, and the corrected upper bound $U(A)+W$ is at least as strong as $U(A)+M(A)$, because $W=M(A)-|X|$. These claims are specific to the antichain-dependent inequalities; the exact local gap formula of Fourier is prior work.

The structural proof of vertex minimality uses the fact that a positive defect forces a cross edge with a nontrivial prefix or suffix, after dualizing a lower side with at least three points and a marked antichain of at least two points. At size at most seven, the remaining cases force the bypass weights to be canceled by the two branching excesses. The full proof in the linked paper spells out this counting argument, rather than using the census as its sole justification.

The defect can be large. For $U(A)=1$ and an integer $T=\Delta\ge1$, the minimum possible cardinality is $T+\lceil 2\sqrt T\rceil+3$. A family of pure width-two posets even has the same maximum antichain path-count multiset $\{(2,1),(1,1)\}$ for all sizes in the family while $\Delta$ is unbounded. At the opposite scale, the freely varying maximum additive defect is $\Theta(3^{n/3})$, still attainable in order of growth among pure width-three posets with maximum marked antichains. These are statements about the defect of this specific upper estimate, not a new general formula for the facet gap.

An independent catalogue-based census verified all nonisomorphic orders through nine vertices, with separate isomorphism/completeness checks. Counts of violating orders were 0 for $n\le7$, 25 for $n=8$ (25 violating antichains) and 901 for $n=9$ (975 violating antichains, counted on representatives, not modulo automorphisms). For $n=8$, seven classes are both pure and admit a violating maximum antichain; all have nine covers. At size nine, 105 failing types have no failing size-eight induced subposet; the passing property is not hereditary. This is a bounded classification plus a specific hereditary-property counterexample, not a forbidden-subposet characterization. The typed data and code are linked above. The finite classification is not a characterization of arbitrary orders.

The paper is an openly archived independent research note, not a journal-reviewed result, formal proof-assistant certification or formal preprint submission. A targeted literature search through 26 December 2026 did not locate an independent explicit counterexample or minimum-size classification for this particular upper bound; that is not a priority claim.

## The witness

![Hasse diagram. The highlighted maximum antichain consists of 3, 11 and 7. The dashed route from 144 through 1 to 110 misses the antichain.](../docs/poset.svg)

Read upward. The nine covers are 144→1, 8→1, 1→11, 1→110, 1→86, 144→3, 3→110, 8→7 and 7→86. The labels retain their meaning in the archived order. No input file is needed.

The set A = {3, 11, 7} is an antichain. The three disjoint chains (144, 3, 110), (1, 11) and (8, 7, 86) cover all eight elements. Thus no antichain can be larger. Every maximal chain has three elements.

| Count | Calculation | Result |
| --- | --- | ---: |
| Facets of the order polytope O(P) | minima + maxima + covers | 2 + 3 + 9 = 14 |
| Facets of the chain polytope C(P) | elements + maximal chains | 8 + 8 = 16 |
| Facet gap Δ | facets of C(P) minus facets of O(P) | **2** |
| Proposed upper bound | maximal chains through each member of A, less one per member | (1−1) + (2−1) + (1−1) = **1** |

There are six maximal chains through 1 and two through the side branches. Four of the six through 1 avoid A entirely. Choose either minimum, then 1, then either 110 or 86. This is exactly where counting chains at A loses information.

## A corrected upper bound

For a finite nonempty poset, write n for its size, e for its cover count, c for its number of maximal chains and m₀, m₁ for its numbers of minima and maxima. Set K = e + m₀ + m₁ − n. By [Stanley's facet counts](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf), Δ = c − K. Let u(v) and d(v) count saturated paths from v to a maximum and from a minimum to v, respectively, allowing a path of length zero.

For any antichain A let M(A) count the maximal chains disjoint from A. A chain meets A at most once. Hence the proposed expression U(A) = Σ (u(v)d(v) − 1), summed over v in A, equals c − M(A) − |A|. It follows that

**U(A) − Δ = K − |A| − M(A).**

To prove |A| ≤ K, keep one incoming cover at every nonminimal element. In the resulting rooted forest each element of A has a descendant leaf, possibly itself. These leaves can be chosen distinctly because two ancestors of one leaf are comparable. The leaf count equals m₀ plus the sum of max(outdegree − 1, 0) over the forest. Replacing forest outdegrees by the original outdegrees can only increase this expression, giving m₀ + e − (n − m₁) = K. Consequently

**Δ ≤ U(A) + M(A) = c − |A|.**

The original bound holds exactly when M(A) ≤ K − |A|. Meeting every maximal chain suffices. For the witness K = 6, |A| = 3 and M(A) = 4.

## Reproduce and cite

Run [the independent Python verifier](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/tools/verify-poset.py) with Python 3.9 or later, without optimization flags.

```sh
python3 tools/verify-poset.py
```

Only one of the eight inclusion-maximal antichains violates the upper bound. The verifier also checks 728 maximal antichains in all 254 nonempty proper induced subposets. None violates it. Minimality here is relative to deleting vertices of this example. The original verifier establishes deletion-minimality only. The follow-up above gives a proof of global vertex and cover minimality. Publication priority is not established.

[Ghislain Fourier, *On facet gaps of order and chain polytopes*](https://arxiv.org/abs/2608.19989) gives a local formula and a classification for gap two. This note claims neither of those results. It documents a specific witness and a repair to the published inequality. It is an independent note, with no claim of endorsement by the authors or journal.

[Download the two-page note](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/poset-facet-gap.pdf) · [Research index](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/README.md) · [Reuse and attribution](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md)

## Reading this witness alongside the two papers

The [published Theorem 10](https://link.springer.com/article/10.1007/s00026-025-00776-9) quantifies over **any inclusion-maximal antichain**. The sentence immediately before it counts chains by their intersections with that antichain. Our witness is even maximum by cardinality, so changing “maximal” to “maximum” does not resolve the issue. The lower inequality is not at stake.

[Fourier, arXiv:2608.19989, Theorem 2.1 and Corollary 3.1](https://arxiv.org/pdf/2608.19989) resolves the earlier questions about a local formula and the gap-two classification. In the upward orientation, take the number of maximal chains ending at an element and its number of upper covers (using the paper’s endpoint convention). For this witness vertex 1 contributes $(2-1)(3-1)=2$; the other vertices contribute zero. This is the single-star, weight-two case of that classification. It checks the value of the gap **without selecting an antichain**. By contrast the defect identity above depends on the chosen antichain and counts precisely what it misses. Compare the two statements rather than claiming that the local formula or gap-two class originates here.

The published article and Fourier preprint were checked for this edition. This targeted comparison is not a proof of publication priority or an exhaustive search for errata. The DOI identifies **Bhandari et al.’s paper**, not this archive note.
