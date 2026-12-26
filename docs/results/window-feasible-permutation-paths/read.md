# Shortest adjacent-transposition paths

何时存在沿途合法的最短相邻换位链？

**Question.** Shortest adjacent-transposition paths

**Answer.** Between two orders, the unconstrained adjacent-swap distance counts disagreeing pairs. Shared precedence characterizes the possible intermediate linear extensions without extra restrictions; position windows and endpoint-slot support are stricter.

最短换位路径、位置窗和双亲原槽是不同约束，不能用其中一个替代另外两个。

**Evidence status (lead source):** Mathematical note. Companion claims retain their individual status.

**Scope and limits.** Budget and adjacency objectives are not automatically preserved. The quota test in the companion records is for a specified prefix and two endpoint schedules.

**Check.** Fix the endpoints and compare each proposed intermediate with the common precedences, its window and, if requested, original slots and supported arcs.

## Fixed sources and checks

- [Shortest adjacent-transposition paths](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/permutation-geometry/shortest-adjacent-transpositions.md) · 何时存在沿途合法的最短相邻换位链？ · Mathematical note.
  - [braid.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/braid.md)
  - [codeforces.com / A](https://codeforces.com/contest/2291/problem/A)
  - [MODEL.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/problem/MODEL.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/braid/README.md)
  - [certificate.txt](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/braid/certificate.txt)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-stability/braid-review/README.md)
  - [Column.lean](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/braid/Column.lean)
- [Failure of basis exchange for feasible prefixes](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/permutation-geometry/failure-of-prefix-basis-exchange.md) · 可行前缀不满足拟阵基交换：两个固定反例 · Mathematical note. An explicit family of feasible prefixes fails basis exchange. A proof that uses a matroid exchange step must establish that axiom for its own feasible sets.
  - [PREFIX-BASE-EXCHANGE.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/fixed-prefix-exchange/PREFIX-BASE-EXCHANGE.zh.md)
- [Position windows and linear extensions](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/permutation-geometry/position-windows-and-linear-extensions.md) · 端点位置窗与线性扩张计数 · Mathematical note. Choosing only between two original slots per label yields a binary variable for each alternating component. Allowing positions between the endpoints admits a different feasible set.
  - [window-rigidity.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/window-rigidity.md)
  - [feasibility.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/feasibility.md)
  - [codeforces.com / A](https://codeforces.com/contest/2291/problem/A)
  - [SlotClosure.lean](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/window-rigidity/SlotClosure.lean)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/window-rigidity/README.md)
- [Prefix feasibility from two sets of date quotas](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/permutation-geometry/prefix-feasibility-by-cut-quotas.md) · 两组日期配额刻画给定切口的前缀可行性 · Mathematical note. The prefix criterion combines downward closure with left/right slot quotas. It checks a prescribed prefix, not the additional integer cost or adjacency score.
  - [CUT-QUOTAS.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/geometry/parent-cut-quotas/CUT-QUOTAS.zh.md)
- [Slot support versus adjacency support](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/permutation-geometry/slot-and-edge-support.md) · 槽位支撑与邻边支撑何时等价？ · Mathematical note. A word made only of original slots need not use only original adjacency edges. Their intersection is characterized with a sentinel and common precedence, before any independent budget test.
  - [dual-support.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/dual-support.md)
  - [intersection-small.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/intersection-small.json)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/bridge-review/README.md)
  - [joint.tsv](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/joint.tsv)
  - [joint.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/joint.json)
  - [INTERSECTION.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/INTERSECTION.md)

## Citation and source terms

HuanF with AI agents, [Shortest adjacent-transposition paths](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/window-feasible-permutation-paths/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Original research writing: CC BY 4.0; covered code: MIT; external works excluded](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/permutation-geometry/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/window-feasible-permutation-paths/record.json)
