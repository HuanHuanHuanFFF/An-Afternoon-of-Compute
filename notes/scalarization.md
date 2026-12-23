# What can all positive weighted sums miss?

**多目标优化与线性标量化**　即使尝试所有严格正权重，并且保留所有并列第一，仍可能遗漏非线性目标的唯一最优解。

Fix the feasible permutations of a single instance. For each strictly positive triple a, b, c, keep every maximizer of aG − bC − cR. Evaluate this union by the original nonlinear score. Let V denote its best value and P the best value over all feasible permutations.

## A model-specific extremum

The archived derivation gives **max(P − V) ≈ 8.213927409252** in the unrounded raw units of this bounded model. In the 500-task construction, the best raw value is about 21.77455 and the best supported value about 13.56062. Searching a finer grid of prices cannot make an unsupported point win a linear comparison.

The proof studies adjacent supported points, the price lattice and the restrictions that make the extremal configuration realizable. The numerical value depends on the allowed inputs and normalization. The formula was numerically re-evaluated when preparing this index. That check alone does not validate the optimality proof.

[Model and notation](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/model-and-notation.md) · [Upper bound](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/chords/rigidity/upper.md) · [Attainment](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/chords/rigidity/attain.md) · [Independent audit](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/extreme-audit/equality/README.md)

For related work on approximation guarantees see [The Power of the Weighted Sum Scalarization for Approximating Multiobjective Optimization Problems](https://arxiv.org/abs/1908.01181). Distinguish approximation of the objective vector from the additive loss in this single score.
