# Interlacement graphs and single-cycle recombination

环交错图与单路拼接计数

**Question.** Interlacement graphs and single-cycle recombination

**Answer.** Relative cycle lengths constrain successor recombinations. For fixed circular order the interlacement graph controls how many cycles each switch mask produces. Many geometrically valid cycles can leave only two budget-feasible choices.

重组所得单环与满足预算的单环不是同一集合；弦次序和物理槽约束也不可互换。

**Evidence status (lead source):** Mathematical note. Companion claims retain their individual status.

**Scope and limits.** The extremal example with 2^249 single cycles fixes 500 tasks and a particular budget. Separate studies measure chord interactions, circular cuts and insertion distance.

**Check.** Inspect the endpoint permutations and cycle masks; count successor cycles before applying the independent budget test.

## Fixed sources and checks

- [Interlacement graphs and single-cycle recombination](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/permutation-geometry/cycle-recombination.md) · 环交错图与单路拼接计数 · Mathematical note.
  - [parent-circles.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/parent-circles.md)
  - [codeforces.com / A](https://codeforces.com/contest/2291/problem/A)
  - [MODEL.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/problem/MODEL.md)
  - [www.sciencedirect.com / 0097316572900106](https://www.sciencedirect.com/science/article/pii/0097316572900106)
  - [archive.mpim-bonn.mpg.de / preprint_1994_29.pdf](https://archive.mpim-bonn.mpg.de/id/eprint/1869/1/preprint_1994_29.pdf#page=9)
  - [verify_determinant.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/parent-circles/verify_determinant.json)
  - [verify_binary.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/parent-circles/verify_binary.json)
  - [verify_capacity.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/parent-circles/verify_capacity.json)
  - [isolated-500.in.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/parent-circles/isolated-500.in.gz)
  - [judge_isolated.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/parent-circles/judge_isolated.json)
  - [check_detour.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/parent-circles/check_detour.json)
  - [detour.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/orbit-statistics/crosscheck/detour.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/orbit-statistics/crosscheck/README.md)
  - [pinned-original.in.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/parent-circles/pinned-original.in.gz)
  - [pinned-equal.in.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/parent-circles/pinned-equal.in.gz)
  - [pinned-missing.in.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/parent-circles/pinned-missing.in.gz)
  - [verify_pinned.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/parent-circles/verify_pinned.json)
  - [www.sciencedirect.com / 0012365X80900011](https://www.sciencedirect.com/science/article/pii/0012365X80900011)
  - [arxiv.org / 2612.04448](https://arxiv.org/pdf/2612.04448#page=9)
  - [dlmf.nist.gov / 18.5.ii](https://dlmf.nist.gov/18.5.ii)
  - [two_layer_audit.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/structural-discovery/scripts/two_layer_audit.py)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/parent-circles/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/README.md)
  - [conditional_law.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/parent-circles/conditional_law.json)
  - [two_layer_oracle.csv](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/structural-discovery/raw/two_layer_oracle.csv)
  - [summary.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/parent-circles/summary.json)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/receipt-audit/circle-review/README.md)
- [Chord diagrams of block transpositions](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/permutation-geometry/transposition-chord-costs.md) · 从弦的交错读出块换位费用 · Mathematical note. For disjoint exchanges with fully alternating endpoints and matched gap totals, flipping each pair once can avoid exceeding the larger endpoint cost. An unmatched gap can invalidate this.
  - [chord-inertia.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/chord-inertia.md)
  - [codeforces.com / A](https://codeforces.com/contest/2291/problem/A)
  - [MODEL.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/problem/MODEL.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/chord-inertia/README.md)
  - [gap-five.in](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/chord-inertia/gap-five.in)
  - [threshold.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/chord-inertia/threshold.py)
  - [paths.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/chord-inertia/paths.json)
  - [threshold.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/chord-inertia/threshold.json)
- [Circular cuts, reversals and rankings](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/permutation-geometry/circular-cuts-and-reversals.md) · 正反断口的可行性与保序条件 · Mathematical note. Changing a circular cut or reversing direction is not the same operation as moving labels while keeping slots fixed; rankings depend on which operation and budget are imposed.
  - [cut-law.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/cut-law.md)
  - [codeforces.com / A](https://codeforces.com/contest/2291/problem/A)
  - [MODEL.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/problem/MODEL.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/cut-law/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/cut-law/orbit/README.md)
  - [area.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/cut-law/area.json)
  - [masks.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/cut-law/masks.json)
  - [order.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/cut-law/order.json)
  - [single.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/cut-law/orbit/single.json)
  - [binary.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/cut-law/orbit/binary.json)
  - [family.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/cut-law/orbit/family.json)
  - [stabilizer.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/cut-law/orbit/stabilizer.json)
  - [direct.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/cut-law/orbit/direct.json)
- [Mixed differences of insertion distance](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/permutation-geometry/mixed-differences-of-insertion-distance.md) · 抽插距离的四角交错差 · Mathematical note. In the specified two-parent model on at most 500 labels, the mixed insertion-distance difference lies between −228 and 91. Different witnesses attain the two ends.
  - [four-corner-sharp-distance.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/four-corner-sharp-distance.md)
  - [positive-macro-bounds.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/sync-class-dynamics/positive-macro-bounds.tar.gz)
  - [SIGNED-RUNS.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/sync-class-dynamics/sync-macro-signed-runs/SIGNED-RUNS.zh.md)
  - [EXCLUDE92.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/sync-class-dynamics/sync-positive92-endpoint/EXCLUDE92.zh.md)
  - [sharp-positive-signed-runs.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/sync-class-dynamics/sharp-positive-signed-runs.tar.gz)
  - [macro-sharp-negative-and-positive-lens.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/sync-class-dynamics/macro-sharp-negative-and-positive-lens.tar.gz)

## Citation and source terms

HuanF with AI agents, [Interlacement graphs and single-cycle recombination](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/cycle-recombination-and-interlacement/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Original research writing: CC BY 4.0; covered code: MIT; external works excluded](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/permutation-geometry/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/cycle-recombination-and-interlacement/record.json)
