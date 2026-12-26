# Supported points and the worst loss of scalarization

正线性标量化会遗漏多少最优值？

**Question.** Can linear scalarization miss unsupported efficient solutions even when every tie is retained?

**Answer.** Even retaining all tied positive weighted-sum winners misses a nonlinear optimum. The sharp loss is 8.213927409252… raw units in one bounded model, not a universal scalarization constant.

即使保留全部正线性权重的并列获胜者，也可能漏掉非线性目标最优解。8.213927… 仅属于此模型。

**Evidence status (lead source):** Mathematical note. Companion claims retain their individual status.

**Scope and limits.** Distinguish the full continuum of prices from a finite grid and from prices tangent to a particular reference.

**Check.** Use the bounded construction and the upper bound in the primary note; consult the grid and tangent papers only for their different price contracts.

---

**多目标优化与线性标量化**　即使尝试所有严格正权重，并且保留所有并列第一，仍可能遗漏非线性目标的唯一最优解。

Fix the feasible permutations of a single instance. For each strictly positive triple a, b, c, keep every maximizer of aG − bC − cR. Evaluate this union by the original nonlinear score. Let V denote its best value and P the best value over all feasible permutations.

## A model-specific extremum

The archived derivation gives **max(P − V) ≈ 8.213927409252** in the unrounded raw units of this bounded model. In the 500-task construction, the best raw value is about 21.77455 and the best supported value about 13.56062. Searching a finer grid of prices cannot make an unsupported point win a linear comparison.

The proof studies adjacent supported points, the price lattice and the restrictions that make the extremal configuration realizable. The numerical value depends on the allowed inputs and normalization. The formula was numerically re-evaluated when preparing this index. That check alone does not validate the optimality proof.

[Model and notation](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/model-and-notation.md) · [Upper bound](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/chords/rigidity/upper.md) · [Attainment](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/chords/rigidity/attain.md) · [Independent audit](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/extreme-audit/equality/README.md)

For related work on approximation guarantees see [The Power of the Weighted Sum Scalarization for Approximating Multiobjective Optimization Problems](https://arxiv.org/abs/1908.01181). Distinguish approximation of the objective vector from the additive loss in this single score.

## Literature

- [The Power of the Weighted Sum Scalarization for Approximating Multiobjective Optimization Problems](https://arxiv.org/abs/1908.01181) · Background on what supported solutions approximate in an objective vector; this is different from an additive raw-score loss in one fixed model.

## Fixed sources and checks

- [Supported points and the worst loss of scalarization](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/multiobjective-optimization/supported-points-and-worst-case-loss.md) · 正线性标量化会遗漏多少最优值？ · Mathematical note.
  - [price-loss.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/price-loss.md)
  - [codeforces.com / A](https://codeforces.com/contest/2291/problem/A)
  - [upper.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/chords/rigidity/upper.md)
  - [attain.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/chords/rigidity/attain.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/extreme-audit/equality/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/transfer/two-support/README.md)
  - [www.kurims.kyoto-u.ac.jp / 1570-15.pdf](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1570-15.pdf)
  - [bounds.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/bounds.py)
  - [TAIL.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/TAIL.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/tail-check/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/chords/physical/README.md)
  - [staircase.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/chords/physical/staircase.md)
  - [INVERSE.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/INVERSE.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/inverse-check/README.md)
  - [MENUS.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/inverse-check/MENUS.md)
  - [THEOREM.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/cut-law/transfer/THEOREM.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/panel-identification/transfer/general/README.md)
  - [FRONTIER.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/angular/contact-edge/FRONTIER.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/angular/contact-edge/README.md)
  - [FRONTIER.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/transfer/FRONTIER.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/ratio-gap/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/inverse-check/universal/low-cut/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/few/native/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/discrete-net/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/discrete-net/sparse/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/discrete-net/endpoints/four/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/chords/price-rank/README.md)
  - [ATTAIN.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/ratio-gap/ATTAIN.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/chords/fan/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/transfer/two-support/axes/README.md)
  - [EXTREMES.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/transfer/two-support/axes/EXTREMES.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/discrete-net/window/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/discrete-net/window/alternates/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/discrete-net/window/reserve/README.md)
  - [ALL.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/discrete-net/window/reserve/ALL.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/discrete-net/window/perturbation/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/discrete-net/window/cone/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/discrete-net/window/height/README.md)
  - [MARGIN.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/discrete-net/window/height/MARGIN.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/discrete-net/window/cone/precision/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/discrete-net/window/cone/precision/readback/README.md)
  - [bounds.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/bounds.json)
  - [certificate.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/certificate.json)
  - [PLAN.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/PLAN.md)
- [Finite-price grids and oscillating asymptotics](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/multiobjective-optimization/finite-price-grid-asymptotics.md) · 有限价格网格的指数收敛与振荡前因子 · Mathematical note. A fixed finite grid of prices is not the continuum of all prices. The asymptotic result concerns a continuous relaxation; it does not certify integer instance realizability.
  - [finite-prices.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/finite-prices.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/phase-review/README.md)
  - [NEXT.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/phase-review/NEXT.md)
  - [WAVE.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/WAVE.md)
  - [link.springer.com / s00224-021-10066-5](https://link.springer.com/article/10.1007/s00224-021-10066-5)
- [Loss under tangent scalarization](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/multiobjective-optimization/tangent-price-loss.md) · 以固定参考点作切线定价，一次比较能损失多少？ · Mathematical note. Tangent pricing at a supplied parent and pricing over the whole positive family optimize different menus. Parent quality and inclusion of tied winners change the loss bound.
  - [parent-prices.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/parent-prices.md)
  - [score-audit.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/score-audit.md)
  - [tangent-1.in.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/tangent-1.in.gz)
  - [tangent-1000.in.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/tangent-1000.in.gz)
  - [tangent.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/tangent.py)
  - [tangent.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/tangent.json)
  - [SCOPE.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/records/SCOPE.md)
  - [CHAIN.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/CHAIN.md)
  - [PLAN.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/PLAN.md)
  - [parents.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/parents.json)
  - [parents.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/price-loss/parents.py)

## Citation and source terms

HuanF with AI agents, [Supported points and the worst loss of scalarization](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/scalarization/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Original research writing: CC BY 4.0; covered code: MIT; external works excluded](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/optimization-and-reconfiguration/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/scalarization/record.json)
