# Identifiability from edge marginals

逐时完整边分布仍可能丢失路径事件

**Question.** Identifiability from edge marginals

**Answer.** Even knowing the full state distribution at every single date can leave cross-time events unidentified in the fixed nested-window family. Pairing transitions to states carries additional information.

知道每一帧的状态边际仍可能不知道哪条轨迹经过哪两帧。

**Evidence status (lead source):** Mathematical note. Companion claims retain their individual status.

**Scope and limits.** This is nonidentification from the stated observations, not a failure of every possible measurement; order, ratio and value readouts preserve different information.

**Check.** Compare the two witnessed trajectory laws on exactly the recorded marginals and then on their cross-time event.

## Fixed sources and checks

- [Identifiability from edge marginals](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/inverse-problems/identifiability-from-edge-marginals.md) · 逐时完整边分布仍可能丢失路径事件 · Mathematical note.
  - [edge-observability.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/edge-observability.md)
  - [codeforces.com / A](https://codeforces.com/contest/2291/problem/A)
  - [paths.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-spectrum/observability/paths.json)
  - [coupling.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-spectrum/observability/coupling.json)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-spectrum/observability/README.md)
- [Identifiability from permutation readouts](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/inverse-problems/identifiability-from-order-readouts.md) · 从排列的全部读数能辨识哪些参数？ · Mathematical note. Equal scalar readouts, proportional readouts and the same rankings encode different equivalence relations. Fix which permutations were observed before deducing identifiability.
  - [route-gauge.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/route-gauge.md)
  - [codeforces.com / A](https://codeforces.com/contest/2291/problem/A)
  - [inputs.jsonl](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/inputs.jsonl)
  - [spaces.txt](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/spaces.txt)
  - [check_realization.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/check_realization.py)
  - [realization.txt](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/realization.txt)
  - [stability.txt](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/stability.txt)
  - [check_legal.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/check_legal.py)
  - [legal.txt](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/legal.txt)
  - [link.springer.com / BF01585767](https://link.springer.com/article/10.1007/BF01585767)
  - [windows.txt](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/windows.txt)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/given-routes/README.md)
  - [panel.tsv](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/panel.tsv)
  - [panel-prediction.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/panel-prediction.md)
  - [certificates.tsv](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/certificates.tsv)
  - [local-witness.tsv](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/local-witness.tsv)
  - [joint.tsv](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/joint.tsv)
  - [shared.tsv](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/shared.tsv)
  - [opposites.tsv](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/opposites.tsv)
  - [ranges.txt](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/ranges.txt)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/route-gauge/README.md)

## Citation and source terms

HuanF with AI agents, [Identifiability from edge marginals](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/identifiability-from-marginals/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Original research writing: CC BY 4.0; covered code: MIT; external works excluded](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/permutation-geometry/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/identifiability-from-marginals/record.json)
