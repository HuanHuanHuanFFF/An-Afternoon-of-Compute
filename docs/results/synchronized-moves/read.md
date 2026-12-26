# A sharp Hamming connectivity bound from projection width

局部可扩展性与同步步幅锐界

**Question.** A sharp Hamming connectivity bound from projection width

**Answer.** A projection-width bound controls the largest necessary Hamming jump when quality and penalty are affine on a hard-feasible binary cube. Pairwise interactions require different bounds.

局部可扩展性可以约束同步步幅，但仿射前提不可省略。

**Evidence status (lead source):** Proof with formal components. Companion claims retain their individual status.

**Scope and limits.** The sharpness construction, main paper argument and specific Lean declarations have separate scopes.

**Check.** Identify the hard-feasible cube, write the two affine functions and match the quantified threshold to the linked theorem.

---

**Combinatorial reconfiguration · Boolean cube · Concave function of an additive weight**
局部可扩展性给出同步步幅的锐界。开关数、一次改变的坐标数和整条路径的长度是三个不同量。

Let H be a nonempty family of subsets S of k coordinates satisfying

**φ(Σ(i∈S) wᵢ) − Σ(i∈S) tᵢ ≥ b**, with φ concave, wᵢ ≥ 0 and arbitrary real costs tᵢ.

All corners must be feasible before thresholding. Define d so that every binary assignment on every set of d coordinates extends to H, taking the largest such d. This is a covering-array strength condition. Let r be the least positive Hamming radius at which the graph on H becomes connected.

## The bound

**r ≤ max(1, k − d₀ − d₁ + 2) ≤ max(1, k − 2d + 2).**

Here d₀ and d₁ are the analogous maximal widths for all-zero and all-one assignments after orienting the coordinates by nondecreasing weight. For a singleton use r = 1. In the proof, splitting a transition into two groups with same-sign weight changes guarantees that at least one intermediate corner is good, by concavity and additivity. An argument across two components then bounds the possible separation. The [full derivation and sharpness construction](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/reconfiguration/projection-width-and-synchronous-moves.md) gives the parameter ranges and the special handling of small radii.

A fixed family of 250 switches with d = 63 has upper bound 126. The [125-step example](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/local-projections.md) shows why even very rich projections can be misleading. The separate sharpness construction also attains 126 for these width parameters.

## What was checked

- The [Lean scope](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-general/formal/README.md), [source](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-general/formal/Visibility.lean) and [archived axiom report](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-general/formal/axioms.txt) cover the exchange-rule argument, dyadic case and abstract sharp examples. See Visibility.connectedLarge and Visibility.sharp.
- The [rational check](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-general/sharp.py) was rerun on 24 December 2026. It covers 164,059,875 parameter tuples by reduction to 497 distinct center shifts and checks nine selected physical examples. The passage to the real score and its encoding is separate from the Lean proof.
- A hard budget that removes corners, arbitrary pair interactions, or counting moved tasks instead of switches can change the conclusion. See [pairwise interactions](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/reconfiguration/pair-interactions-and-extendability.md).

[Background on binary covering arrays](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=51256) · [Background on reconfiguration](https://arxiv.org/abs/cs/0609072). These provide search vocabulary and related questions. The exact priority of the stated inequality remains unassessed beyond a targeted literature search.

## Fixed sources and checks

- [A sharp Hamming connectivity bound from projection width](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/synchronized-moves.md) · 局部可扩展性与同步步幅锐界 · Proof with formal components.
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-general/formal/README.md)
  - [Visibility.lean](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-general/formal/Visibility.lean)
  - [axioms.txt](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-general/formal/axioms.txt)
  - [sharp.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-general/sharp.py)
  - [tsapps.nist.gov / get_pdf.cfm](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=51256)
  - [arxiv.org / 0609072](https://arxiv.org/abs/cs/0609072)
- [Projection width and synchronized moves](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/reconfiguration/projection-width-and-synchronous-moves.md) · 局部可扩展性对全局同步步幅的锐界 · Mathematical note. The affine-cube proof assumes every hard corner is feasible. It does not authorize applying the same step bound after deleting arbitrary corners with an extra budget.
  - [visibility.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/visibility.md)
  - [two.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-cohorts/two.md)
  - [sharp.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-general/sharp.py)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-general/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-general/formal/README.md)
- [Synchronization under pairwise interactions](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/reconfiguration/pair-interactions-and-extendability.md) · 一条混合交互或一个三角形怎样改变同步界？ · Mathematical note. A single mixed edge and a triangle can change synchronous step bounds differently. Interaction structure, not just the count of visible pairs, matters.
  - [visibility-seams.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/visibility-seams.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-general/README.md)
  - [edge.in.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-seams/edge.in.gz)
  - [triangle.in.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-seams/triangle.in.gz)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-cost/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-seams/README.md)
  - [triangle.csv.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-seams/triangle.csv.gz)
  - [upper.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-cost/upper.md)
  - [square.in.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-seams/square.in.gz)
  - [square.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility-seams/square.json)

## Citation and source terms

HuanF with AI agents, [A sharp Hamming connectivity bound from projection width](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/synchronized-moves/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Original research writing: CC BY 4.0; covered code: MIT; external works excluded](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/optimization-and-reconfiguration/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/synchronized-moves/record.json)
