# An equal interval LCM divides a short difference-window LCM

等长不交区间的公共最小公倍数整除差值窗 LCM

**Question.** An equal interval LCM divides a short difference-window LCM

**Answer.** Two disjoint equal-length consecutive integer intervals with the same LCM would have that LCM divide the LCM of the difference window [m−n+1−k,m−n+k−1]. A separate bounded certificate excludes collisions for m<89693.

两段等长不交整数区间若最小公倍数相同，必满足差值窗口整除条件；有限高度排除不是无界结论。

**Evidence status (lead source):** Lean-checked · library module. Companion claims retain their individual status.

**Scope and limits.** The divisor test is necessary, not sufficient; some infinite-region exclusions assume an external short-prime input.

**Check.** Check k>0 and n+k≤m, then test the exact endpoints of the difference window. Use the bounded and conditional results only in their stated regimes.

## Fixed sources and checks

- [An equal interval LCM divides a short difference-window LCM](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/interval-lcm-difference-window.md) · 等长不交区间的公共最小公倍数整除差值窗 LCM · Lean-checked · library module.
  - [IntervalLcm.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/Math/B677/IntervalLcm.lean)
  - [B677IntervalLcm.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/Tests/B677IntervalLcm.lean)
  - [IntervalLcm.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/Examples/IntervalLcm.lean)
- [Two infinite interval-LCM regions conditional on a short-prime theorem](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/interval-lcm-dusart-regions.md) · 短素数区间假设下排除 LCM 碰撞的两个无界区域 · Conditional theorem · Lean-checked. Two infinite noncollision regions use a short-prime assertion as an explicit input. A conditional Lean proof does not supply an unconditional short-prime theorem.
  - [report.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B677-Lcm/runs/20260908-formalization-92c221/report.md)
  - [frontier.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B677-Lcm/runs/20260908-formalization-92c221/frontier.md)
- [Noncollision of interval LCMs below 89,693](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/interval-lcm-small-height.md) · 后起点小于 89693 的区间 LCM 不相等 · Lean-checked · bounded certificate. The independent bounded result excludes equal LCMs for k>0, n+k≤m<89693. The right endpoint is strict.
  - [report.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B677-Lcm/runs/20260908-formalization-92c221/report.md)
  - [Consumer.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B677-Lcm/runs/20260908-formalization-92c221/lean/finite/Consumer.lean)
  - [ledger.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B677-Lcm/runs/20260908-formalization-92c221/ledger.md)
- [Prime-power anchors and a span obstruction for interval LCMs](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/prime-power-anchors-and-span.md) · 素数幂锚点、共同斜率与跨度排除 · Author paper proof · not independently replayed. The anchor/span obstruction is sufficient to rule out a collision. A window that fails the hypothesis is not an example of equal LCMs.
  - [HANDOFF.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B677-Lcm/runs/20260909-far-interval-a48ab240/HANDOFF.md)
  - [derivation.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B677-Lcm/runs/20260909-far-interval-a48ab240/derivation.md)
  - [frontier.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B677-Lcm/runs/20260909-far-interval-a48ab240/frontier.md)

## Citation and source terms

HuanF with AI agents, [An equal interval LCM divides a short difference-window LCM](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/equal-lcm-disjoint-intervals/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Apache-2.0 repository; cited third-party works retain their terms](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/LICENSE).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/binomial-primes-and-intervals/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/equal-lcm-disjoint-intervals/record.json)
