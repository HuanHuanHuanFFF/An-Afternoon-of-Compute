# An eight-element counterexample to the upper bound in Theorem 10 of Bhandari et al. (2025)

偏序多面体面数差 · 定理 10 上界的八元素反例

**Question.** Must a maximal antichain meet every maximal chain in the facet-gap bound?

**Answer.** A maximum antichain can miss maximal chains. An eight-element graded poset has facet gap 2 where the published upper estimate gives 1.

最大反链仍可能漏掉极大链；八元素例子的实际面数差为 2，文献给出的上界为 1。

**Evidence status (lead source):** Counterexample. Companion claims retain their individual status.

**Scope and limits.** Only the right inequality of Theorem 10 is refuted; neither global minimality nor discovery priority is claimed.

**Check.** Count covers and maximal chains. Run the linked verifier; compare the repair and Fourier’s independent local formula.

---

**Order and chain polytopes · Maximal antichains · Facet gap**
HuanF (HuanHuanHuanFFF) with AI agents · Independent research note · 24 December 2026

In *[Gap Between the Number of Facets of the Two Poset Polytopes](https://doi.org/10.1007/s00026-025-00776-9)*, Binaya Bhandari, Debra Cunningham, Grace Morrell, SuHo Oh and Paxton Smith state a two-sided bound in Theorem 10. For the graded poset below, the actual gap is **2** and the proposed upper bound is **1**. The selected antichain even has maximum cardinality. The counterexample concerns only the right-hand inequality as published in *Annals of Combinatorics* (2025), DOI 10.1007/s00026-025-00776-9, [arXiv:2405.17646](https://arxiv.org/abs/2405.17646).

**中文摘要**　一个八元素分层偏序的最大反链漏掉了四条极大链。定理 10 右侧给出的面数差上界为 1，实际为 2。下文给出完整见证、可复算程序及补上遗漏项后的上界。[中文推导与原始 426 元例子](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/poset-polytopes/maximal-antichains-and-facet-bounds.md)

## The witness

![Hasse diagram. The highlighted maximum antichain consists of 3, 11 and 7. The dashed route from 144 through 1 to 110 misses the antichain.](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/poset.svg)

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

Only one of the eight inclusion-maximal antichains violates the upper bound. The verifier also checks 728 maximal antichains in all 254 nonempty proper induced subposets. None violates it. Minimality here is relative to deleting vertices of this example. Global minimality and priority are open in this note.

[Ghislain Fourier, *On facet gaps of order and chain polytopes*](https://arxiv.org/abs/2608.19989) gives a local formula and a classification for gap two. This note claims neither of those results. It documents a specific witness and a repair to the published inequality. It is an independent note, with no claim of endorsement by the authors or journal.

[Download the two-page note](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/poset-facet-gap.pdf) · [Research index](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/README.md) · [Reuse and attribution](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md)

## Reading this witness alongside the two papers

The [published Theorem 10](https://link.springer.com/article/10.1007/s00026-025-00776-9) quantifies over **any inclusion-maximal antichain**. The sentence immediately before it counts chains by their intersections with that antichain. Our witness is even maximum by cardinality, so changing “maximal” to “maximum” does not resolve the issue. The lower inequality is not at stake.

[Fourier, arXiv:2608.19989, Theorem 2.1 and Corollary 3.1](https://arxiv.org/pdf/2608.19989) resolves the earlier questions about a local formula and the gap-two classification. In the upward orientation, take the number of maximal chains ending at an element and its number of upper covers (using the paper’s endpoint convention). For this witness vertex 1 contributes $(2-1)(3-1)=2$; the other vertices contribute zero. This is the single-star, weight-two case of that classification. It checks the value of the gap **without selecting an antichain**. By contrast the defect identity above depends on the chosen antichain and counts precisely what it misses. Compare the two statements rather than claiming that the local formula or gap-two class originates here.

The published article and Fourier preprint were checked for this edition. This targeted comparison is not a proof of publication priority or an exhaustive search for errata. The DOI identifies **Bhandari et al.’s paper**, not this archive note.

## Literature

- [Gap Between the Number of Facets of the Two Poset Polytopes](https://doi.org/10.1007/s00026-025-00776-9) · The upper inequality of published Theorem 10 is the statement tested by the eight-element witness; the lower inequality is not refuted.
- [On facet gaps of order and chain polytopes](https://arxiv.org/abs/2608.19989) · Theorem 2.1 computes the gap from star weights; Corollary 3.1 classifies gap two. Neither uses the arbitrary antichain in the faulty estimate. The local formula already answers Question 16; no priority claim for the witness or repair.
- [Two poset polytopes](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf) · The defining inequalities and facet counts give an independent way to check the witness. Equal Ehrhart polynomials are not equality of faces.

## Fixed sources and checks

- [An eight-element counterexample to the upper bound in Theorem 10 of Bhandari et al. (2025)](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/poset-facet-gap.md) · 偏序多面体面数差 · 定理 10 上界的八元素反例 · Counterexample.
  - [doi.org / s00026-025-00776-9](https://doi.org/10.1007/s00026-025-00776-9)
  - [arxiv.org / 2405.17646](https://arxiv.org/abs/2405.17646)
  - [poset.svg](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/poset.svg)
  - [math.mit.edu / 66.pdf](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf)
  - [verify-poset.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/tools/verify-poset.py)
  - [arxiv.org / 2608.19989](https://arxiv.org/abs/2608.19989)
  - [poset-facet-gap.pdf](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/poset-facet-gap.pdf)
- [Maximal antichains and facet bounds of order and chain polytopes](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/poset-polytopes/maximal-antichains-and-facet-bounds.md) · 极大反链未必截到所有极大链：一个八元素面数反例 · Counterexample. The Chinese source includes the original 426-label context and the smaller eight-element induced witness. Minimality by vertex deletion is not a global smallest-example claim.
  - [doi.org / s00026-025-00776-9](https://doi.org/10.1007/s00026-025-00776-9)
  - [arxiv.org / 2405.17646](https://arxiv.org/abs/2405.17646)
  - [poset-facet-gap.pdf](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/poset-facet-gap.pdf)
  - [verify-poset.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/tools/verify-poset.py)
  - [precedence-order-chain-426.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/precedence-order-chain-426.md)
  - [math.mit.edu / 66.pdf](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf)
  - [arxiv.org / 2608.19989](https://arxiv.org/pdf/2608.19989)
  - [arxiv.org / 1208.4029](https://arxiv.org/pdf/1208.4029)
  - [arxiv.org / 1508.00187](https://arxiv.org/pdf/1508.00187)
  - [link.springer.com / s00026-025-00776-9](https://link.springer.com/article/10.1007/s00026-025-00776-9)

## Citation and source terms

HuanF with AI agents, [An eight-element counterexample to the upper bound in Theorem 10 of Bhandari et al. (2025)](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/poset-facet-gap/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Original research writing: CC BY 4.0; covered code: MIT; external works excluded](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/poset-polytopes/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/poset-facet-gap/record.json)
