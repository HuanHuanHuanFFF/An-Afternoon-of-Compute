# The analog category of C120 and three equivariant mapping thresholds

循环群 C₁₂₀ 的模拟范畴与三种源空间

**Question.** The analog category of C120 and three equivariant mapping thresholds

**Answer.** For the cyclic group of order 120, the proposed support threshold depends on which kind of contractible source is quantified over. The integral comparison is presented for independent review.

C₁₂₀ 的候选结果有多个不同的源空间量词；不能把已发表下界当成整条上界证明。

**Evidence status (lead source):** For review. Companion claims retain their individual status.

**Scope and limits.** The archived argument is not a peer-reviewed confirmation. Keep the cited published bounds separate from the proposed integral construction.

**Check.** Follow the dependency map from the established lower estimate to the Tate lift and skeleton compatibility. Compare the separate prime and fundamental group computations.

---

**Research claim for independent review · Equivariant topology**
循环群 C₁₂₀ 的模拟范畴。三种源空间对应三个不同问题，本文整理原证明的依赖关系。最值得复核的是整 Tate 提升与不同骨架上的映射如何相容。

Let G be cyclic of order 120 acting regularly on the vertices of a simplex. Let Kₘ be its (m−1)-skeleton, so each point has support at most m. How small can m be for a continuous G-map from a contractible G-CW complex to Kₘ?

| Source condition | Minimum m claimed in the archive | Critical step |
| --- | ---: | --- |
| A free contractible source EG of unrestricted dimension | 16 | Integral Tate argument and a finite Postnikov tower argument at each truncation |
| Some finite-dimensional contractible source, allowing stabilizers | 24 | Smith theory and an action on a tree |
| Some contractible source with finitely many cells | 120 | Lefschetz fixed point theorem applied to a generator |

## What the literature supplies

[Knudsen and Weinberger, *On the analog category of finite groups*](https://doi.org/10.2140/agt.2026.26.1585), [arXiv:2411.14958](https://arxiv.org/abs/2411.14958), Proposition 2.1, Proposition 4.3 and Theorem 1.2 give the convention and bounds used here. The largest Sylow subgroup has order 8 and is normal and proper. Thus 16 ≤ acat(C₁₂₀) + 1 ≤ 24. The archive proposes equality at the lower end, **acat(C₁₂₀) = 15**.

## Where the proposed improvement enters

1. In the [archived integral construction](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/c120-integral-tate.zh.md), specialize to j = 17. The only divisor of both 17 and 120 is 1, and 17 exceeds twice each Sylow order. Sections 1 and 2 are the critical argument for an equivariant self-map of K₁₆ which is null-homotopic after forgetting the action. The [v5 source bundle](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-window120-actual-full-map-classification-v5.tar.gz) includes the classification and arithmetic checks.
2. Postcompose with the self-map before extending over the next free cell orbits. This provides a map on each finite skeleton individually. Compatibility across the whole tower needs a separate argument.
3. The [Postnikov argument](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/equivariant-topology/analog-category-of-the-cyclic-group-c120.md) uses finite positive-degree group cohomology with finitely generated coefficients. The nonempty finite sets of homotopy classes of truncated sections have a compatible branch. The proof then passes to the homotopy limit.
4. Compare the [finite-dimensional case](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/equivariant-topology/finite-dimensional-versus-finite-sources.md) and [cyclic subgroup calculations](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/equivariant-topology/thresholds-for-cyclic-subgroups.md). For 16 ≤ m < 24 the C₈-fixed graph is the complete graph on 15 vertices with a residual C₁₅ action. The finite-dimensional source hypothesis matters in the fixed-set argument.

**Review boundary.** The numerical bounds from the cited paper and the arithmetic at j = 17 are directly checkable. The construction of continuous maps and the inverse-limit step remain paper proofs in this archive. No Lean verification, journal endorsement or priority is claimed. A useful independent review would check the extension over stabilizer strata and the integral transfer argument first.

## Literature

- [On the analog category of finite groups](https://doi.org/10.2140/agt.2026.26.1585) · Published finite-group bounds supply an input, not independent validation of the archive’s proposed sharper C120 result.

## Fixed sources and checks

- [The analog category of C120 and three equivariant mapping thresholds](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/analog-category-c120.md) · 循环群 C₁₂₀ 的模拟范畴与三种源空间 · For review.
  - [doi.org / agt.2026.26.1585](https://doi.org/10.2140/agt.2026.26.1585)
  - [arxiv.org / 2411.14958](https://arxiv.org/abs/2411.14958)
  - [fixed-window120-actual-full-map-classification-v5.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-window120-actual-full-map-classification-v5.tar.gz)
- [Analog category of the cyclic group C120](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/equivariant-topology/analog-category-of-the-cyclic-group-c120.md) · 循环群 C120 的模拟范畴与同伦不动点阈值 · Mathematical note. For the regular C120 action, distinguish an unrestricted free contractible source from a finite or finite-dimensional contractible one. The source-quantifier changes the threshold.
  - [fixed-window120-homotopy-fixed-threshold.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-window120-homotopy-fixed-threshold.zh.md)
  - [doi.org / agt.2026.26.1585](https://doi.org/10.2140/agt.2026.26.1585)
- [Equivariant K-index tests for a cyclic action](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/equivariant-topology/equivariant-k-index-tests.md) · 循环群作用的等变 K 指标测试 · Mathematical note. An equivariant representation-ring index is an obstruction test; vanishing of one obstruction is not a constructed equivariant map.
  - [fixed-window120-eight-sixteen-twentyfour.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-window120-eight-sixteen-twentyfour.zh.md)
- [Finite-dimensional versus finite contractible sources](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/equivariant-topology/finite-dimensional-versus-finite-sources.md) · 有限维可缩源与有限可缩源的差异 · Mathematical note. Compare the claimed threshold 24 for some finite-dimensional contractible source with the ordinary EG claim. Finite dimension need not mean finitely many cells.
  - [fixed-window120-finite-dimensional-source-boundary.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-window120-finite-dimensional-source-boundary.zh.md)
  - [doi.org / agt.2026.26.1585](https://doi.org/10.2140/agt.2026.26.1585)
  - [msp.org / agt-v26-n4-p12-s.pdf](https://msp.org/agt/2026/26-4/agt-v26-n4-p12-s.pdf)
- [First nontrivial families of homotopy fixed points](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/equivariant-topology/first-nontrivial-families.md) · 同伦不动点的首个非平凡高阶族 · Mathematical note. Existence of a map is not a description of the whole mapping space. The archived Postnikov discussion distinguishes components from the first nonzero higher families.
  - [fixed-window120-homotopy-fixed-first-family.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-window120-homotopy-fixed-first-family.zh.md)
  - [people.math.rochester.edu / sullivan-gtop.pdf](https://people.math.rochester.edu/faculty/doug/otherpapers/sullivan-gtop.pdf)
  - [msp.org / agt-v26-n4-p12-s.pdf](https://msp.org/agt/2026/26-4/agt-v26-n4-p12-s.pdf)
- [Graph skeleta and nonabelian fundamental groups](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/equivariant-topology/graph-skeleta-and-components.md) · 图骨架与非交换基本群 · Mathematical note. For skeleton levels 16 through 23, the graph-skeleton calculation concerns the fundamental group of the mapping space, not the lower threshold for map existence.
  - [fixed-window120-homotopy-fixed-graph-levels.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-window120-homotopy-fixed-graph-levels.zh.md)
  - [link.springer.com / 978-3-540-38117-4](https://link.springer.com/book/10.1007/978-3-540-38117-4)
  - [msp.org / gt-v23-n3-p03-p.pdf](https://msp.org/gt/2019/23-3/gt-v23-n3-p03-p.pdf)
- [Integral Tate construction for cyclic simplex skeleta](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/c120-integral-tate.zh.md) · 循环群作用下的整 Tate 提升与骨架映射 · Proof source. The integral Tate construction is a dependency of the archived equivariant-map argument. It concerns these skeleta and must not be cited as a general map-existence principle.
  - [fixed-window120-actual-full-map-classification-v5.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-window120-actual-full-map-classification-v5.tar.gz)
- [Prime components and extension data](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/equivariant-topology/prime-components-and-extension-data.md) · 同伦不动点的素数分解与扩张数据 · Mathematical note. The companion calculation identifies low Postnikov products. Merely listing homotopy groups would not rule out a nontrivial action or twisting class.
  - [fixed-window120-homotopy-fixed-first-products.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-window120-homotopy-fixed-first-products.zh.md)
- [Pro-2 rank of fixed homotopy spaces](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/equivariant-topology/pro-two-rank-of-homotopy-fixed-spaces.md) · 固定同伦空间的自由 pro-2 秩 · Mathematical note. The group identified in the specified low levels is the underlying abstract group of a free pro-2 group of countably infinite rank, not a discrete free group of countable rank.
  - [fixed-window120-homotopy-fixed-countable-rank.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-window120-homotopy-fixed-countable-rank.zh.md)
- [Thresholds for cyclic subgroups of C120](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/equivariant-topology/thresholds-for-cyclic-subgroups.md) · C120 的循环子群与三类临界阈值 · Mathematical note. The subgroup table has separate columns for ordinary EG, some finite-dimensional contractible source, and a finite contractible source. Read the support cutoff with the chosen column.
  - [fixed-window120-subgroup-thresholds.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-window120-subgroup-thresholds.zh.md)
  - [doi.org / agt.2026.26.1585](https://doi.org/10.2140/agt.2026.26.1585)
  - [msp.org / agt-v26-n4-p12-s.pdf](https://msp.org/agt/2026/26-4/agt-v26-n4-p12-s.pdf)

## Citation and source terms

HuanF with AI agents, [The analog category of C120 and three equivariant mapping thresholds](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/analog-category-c120/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Original research writing: CC BY 4.0; covered code: MIT; external works excluded](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/algebra-and-topology/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/analog-category-c120/record.json)
