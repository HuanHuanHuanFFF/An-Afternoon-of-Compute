# Lifting invariant subspaces modulo powers of two

模二的幂时不变子空间的提升与相容

**Question.** Lifting invariant subspaces modulo powers of two

**Answer.** For one pair of integer matrices, 803 invariant binary planes do not lift uniformly: seven lift to modulus four, and five to modulus eight. Remembering a complement is a different problem.

对给定矩阵对，803 个模二不变平面中只有七个升到模四、五个升到模八。

**Evidence status (lead source):** Mathematical note. Companion claims retain their individual status.

**Scope and limits.** A finite-level check is not an all-level argument; the original construction supplies the separate compatibility reasoning.

**Check.** Use the fixed matrix pair, distinguish the invariant-subspace scheme from the idempotent scheme, and inspect the compatible lift criterion.

---

**整数提升与相容性**　同一对整数矩阵在模 2 下有 803 个共同不变的秩六平面。其中 7 个可以提升到模 4，5 个可以提升到模 8。

Take the adjacency and degree matrices of the fixed twelve-vertex graph in the linked study. The object being lifted is a common invariant rank-six direct summand. No invariant complement is specified.

## Two distinct counts

Start with the **803** planes over the binary field. Ask how many of these starting planes have at least one lift. The archive reports **7** at modulus 4 and **5** at modulus 8.

Now count every plane at the higher modulus, including distinct lifts of the same starting point. The paper argument gives **2,560** at each modulus 2ᵏ for k ≥ 3. A stable count alone cannot tell which points survive in a compatible tower. The source treats this further question using an integral tangent calculation and control of the quadratic remainder.

All figures refer to the specific matrix pair. This note directs readers to its derivation. There was no independent rebuild of the all-level proof for this edition.

[Forgetting the complement](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/integral-linear-algebra/forgetting-the-invariant-complement.md) · [Grassmannian charts](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/integral-linear-algebra/invariant-subspaces-across-charts.md) · [The integral double centralizer](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/integral-linear-algebra/integral-double-centralizer.md)

## Fixed sources and checks

- [Lifting invariant subspaces modulo powers of two](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/integral-linear-algebra/lifting-invariant-planes-to-all-levels.md) · 模二的幂时不变子空间的提升与相容 · Mathematical note.
  - [fixed-twelve-grassmann-all-levels.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-twelve-grassmann-all-levels.md)
- [Complementary decompositions in characteristic two](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/integral-linear-algebra/complementary-decompositions-in-characteristic-two.md) · 特征二中的互补不变直和分解 · Mathematical note. There are 1,024 mod-two complementary decompositions of the fixed module. Existence of an invariant summand does not imply an invariant complement lifts.
  - [fixed-twelve-matrix-mod-two.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-twelve-matrix-mod-two.md)
- [Counting invariant subspaces across Grassmannian charts](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/integral-linear-algebra/invariant-subspaces-across-charts.md) · Grassmann 图册中的不变子空间计数 · Mathematical note. A single affine chart does not exhaust a Grassmannian. The finite-field and higher-modulus counts use all charts of the specified 12-dimensional example.
  - [fixed-twelve-grassmann-five-components.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-twelve-grassmann-five-components.md)
- [Forgetting an invariant complement](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/integral-linear-algebra/forgetting-the-invariant-complement.md) · 遗忘不变补空间后的提升障碍 · Mathematical note. Forgetting the choice of an invariant complement changes what can lift. Stable subspaces and stable pairs are distinct moduli problems.
  - [fixed-twelve-single-subspace-grassmann.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-twelve-single-subspace-grassmann.md)
- [Idempotent schemes and obstructed lifts](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/integral-linear-algebra/integral-idempotent-scheme.md) · 幂等元概形与模二分解的提升障碍 · Mathematical note. A count over fields cannot detect all idempotent-scheme structure over nonreduced rings. The archived statement is for a fixed adjacency/degree matrix pair.
  - [fixed-twelve-idempotent-scheme.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-twelve-idempotent-scheme.md)
- [Integral double centralizers and failure to lift modulo four](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/integral-linear-algebra/integral-double-centralizer.md) · 整数双中心化子与模四提升失败 · Mathematical note. The integral centralizer and its reduction are not interchangeable: the highlighted rational equality coexists with a nontrivial 2-primary additive lattice quotient.
  - [fixed-twelve-matrix-double-centralizer.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-twelve-matrix-double-centralizer.md)

## Citation and source terms

HuanF with AI agents, [Lifting invariant subspaces modulo powers of two](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/invariant-planes/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Original research writing: CC BY 4.0; covered code: MIT; external works excluded](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/algebra-and-topology/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/invariant-planes/record.json)
