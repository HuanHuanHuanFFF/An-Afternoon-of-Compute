# Extremal strict peak sets

受限交互图上的严格局部极大点

**Question.** Extremal strict peak sets

**Answer.** With k binary block switches and path-interaction graph F, the sharp peak-count bound in the specified model is 2^(k−α) times binomial(α, floor(α/2)), where α is the independence number of F.

相邻块相互作用会改变单翻严格峰的上限；“只有全体一起翻才改善”是另一个极值问题。

**Evidence status (lead source):** Mathematical note. Companion claims retain their individual status.

**Scope and limits.** Every cube corner is hard-feasible and positive, and peaks are compared against single flips; not a result for unrestricted move graphs.

**Check.** Recover F from nonzero mixed boundary differences, then compare counts and equality constructions; use the two companion studies for collective changes.

## Fixed sources and checks

- [Extremal strict peak sets](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/discrete-extremes/extremal-local-peak-sets.md) · 受限交互图上的严格局部极大点 · Mathematical note.
  - [peak-count.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/peak-count.md)
  - [codeforces.com / A](https://codeforces.com/contest/2291/problem/A)
  - [continuation-sealed.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/relay-verification-20261220/continuation-sealed.tar.gz)
  - [doi.org / S0021-9800(66)80035-2](https://doi.org/10.1016/S0021-9800%2866%2980035-2)
  - [realize.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/realize.py)
  - [k3-edges2.in](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/k3-edges2.in)
  - [peak.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/peak.json)
  - [k5-edges4.in](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/k5-edges4.in)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/odd-check/README.md)
  - [k250-edges249.in.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/k250-edges249.in.gz)
  - [k250-edges0.in.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/k250-edges0.in.gz)
  - [www.renyi.hu / AydElp-ENDM11.pdf](https://www.renyi.hu/~elp/Other/AydElp-ENDM11.pdf)
  - [real.mtak.hu / ORDE-S-12-00036.pdf](https://real.mtak.hu/9902/1/ORDE-S-12-00036.pdf)
  - [cross-proof.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/budget-check/cross-proof.md)
  - [extra-path.in](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/budget-check/extra-path.in)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/budget-check/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/stability/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/cactus/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/cactus/one-plus/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/peak-count/odd-cycle-review/README.md)
- [Collective improvement with no improving proper subset](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/discrete-extremes/collective-improvement-with-no-improving-subset.md) · 所有真子集都变差时，全体能改善多少？ · Mathematical note. With binary changes on disjoint contiguous blocks, every nonempty proper subcollection can lose while changing all blocks improves. The adjacency pattern matters to the attainable order.
  - [mosaic.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/mosaic.md)
  - [codeforces.com / A](https://codeforces.com/contest/2291/problem/A)
  - [FOUR-ONLY-GAIN.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/relay-verification-20261220/original-math/lead/FOUR-ONLY-GAIN.zh.md)
  - [THREE-ONLY-GAIN.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/relay-verification-20261220/original-math/lead/THREE-ONLY-GAIN.zh.md)
  - [longcheck.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/mosaic/longcheck.py)
  - [long.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/mosaic/long.json)
  - [bounds.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/mosaic/bounds.py)
  - [bounds.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/mosaic/bounds.json)
  - [witnesses.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/mosaic/witnesses.json)
  - [native.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/mosaic/native.py)
  - [native.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/mosaic/native.json)
  - [PREDICTIONS.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/mosaic/PREDICTIONS.md)
  - [fixtures.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/mosaic/fixtures.py)
  - [audit.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/mosaic/audit.py)
- [Extremal amplitude of adjacent-block interaction](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/discrete-extremes/extremal-interaction-amplitude.md) · 相邻块联合变化的极值幅度 · Mathematical note. The all-block improvement has a separate attained extremum under the stated integral and positivity conditions. An interaction amplitude is not the number of local peaks.
  - [seam-amplitude.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/seam-amplitude.md)
  - [codeforces.com / A](https://codeforces.com/contest/2291/problem/A)
  - [FOUR-ONLY-GAIN.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/relay-verification-20261220/original-math/lead/FOUR-ONLY-GAIN.zh.md)
  - [indispensable-gain-cap.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/global-models/whiteboard-lab/theory/indispensable-gain-cap.md)
  - [predictions.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/seam-amplitude/predictions.md)
  - [extension.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/seam-amplitude/extension.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/seam-amplitude/README.md)

## Citation and source terms

HuanF with AI agents, [Extremal strict peak sets](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/strict-peaks-and-collective-block-moves/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Original research writing: CC BY 4.0; covered code: MIT; external works excluded](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/optimization-and-reconfiguration/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/strict-peaks-and-collective-block-moves/record.json)
