# When a finite benchmark cannot be recalibrated

正权重与单调校准的反例

**Question.** When a finite benchmark cannot be recalibrated

**Answer.** Among 21 implementations one pair reverses the target ordering on all six local coordinates. No shared coordinatewise nondecreasing rule can reproduce every strict ranking in that panel.

六个坐标同时逆序的见证，排除了该面板上的共同单调校准。

**Evidence status (lead source):** Benchmark evidence. Companion claims retain their individual status.

**Scope and limits.** One fixed empirical panel, not a general impossibility of predictive benchmarking.

**Check.** Compare the two rows with the same orientation on all coordinates and compare them again on the independent target.

---

**单调校准反例**　同一组 21 份实现有六项本地读数和一项外部汇总读数。有一对实现的六项本地读数都较低，外部读数却高出 0.824。

Suppose a single function F, nondecreasing in each coordinate, could recover all strict external rankings from six local scores. Whenever x(A) ≤ x(B) coordinate by coordinate, this would force F(x(A)) ≤ F(x(B)).

## A certificate from one pair

On the archived panel, compare BreezeDock with KeystonePocket. Even the closest of the six local differences is about −0.011005. The external difference is **+0.824**. This one pair rules out every shared coordinatewise nondecreasing map, including any nonnegative weighted sum, as an exact ranking rule for this panel.

The example leaves open predictive accuracy on other panels and the origin of the reversal. No population estimate follows from the selected pair. A separate weighted certificate covers 41 comparisons with external gaps at least 0.50.

## Reproduction

The [verifier](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/engineering/benchmarking/verify-fixed-panel.py) checks the archived data digest and uses decimal arithmetic. Run it from the source repository.

```sh
python3 engineering/benchmarking/verify-fixed-panel.py
```

[Raw panel](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/closed-loop-panel/archive-first-family/balanced-126.csv) · [Weighted certificates](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/family-mixture-consistency/result.json) · [Baseline drift in ablations](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/engineering/benchmarking/ablation-baseline-drift.md)

## Fixed sources and checks

- [When a finite benchmark cannot be recalibrated](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/engineering/benchmarking/monotone-calibration-counterexample.md) · 正权重与单调校准的反例 · Benchmark evidence.
  - [balanced-126.csv](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/closed-loop-panel/archive-first-family/balanced-126.csv)
  - [result.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/family-mixture-consistency/result.json)
  - [verify.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/family-mixture-consistency/verify.py)
  - [REPORT.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/family-mixture-consistency/nonlinear-monotone-rank-audit/REPORT.zh.md)

## Citation and source terms

HuanF with AI agents, [When a finite benchmark cannot be recalibrated](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/monotone-calibration/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Original research writing: CC BY 4.0; covered code: MIT; external works excluded](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/benchmark-evidence/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/monotone-calibration/record.json)
