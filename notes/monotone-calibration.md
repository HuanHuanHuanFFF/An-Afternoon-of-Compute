# When six benchmarks cannot reproduce one ranking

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
