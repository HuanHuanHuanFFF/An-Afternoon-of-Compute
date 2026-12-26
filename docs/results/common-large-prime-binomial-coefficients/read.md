# Common large binomial primes: complete index ranges

公共大素因子：哪些指标对全部合法 n,j 已验收

**Question.** When do two binomial coefficients in the same row share a large prime divisor?

**Answer.** For 1≤i<j≤floor(n/2), the archived acceptance chain supplies a common prime p≥i dividing both binomial coefficients for i in {1,2,11,29} or [35,30000], for every legal n,j at each such i.

同一素数需同时整除两个二项式系数。整指标范围不是 [1,30000]；高度截断、纸证和重新打包验收要分开。

**Evidence status (lead source):** Lean-checked · research artifact. Companion claims retain their individual status.

**Scope and limits.** This does not settle all indices. Separate paper-supported indices are not automatically part of that kernel-accepted set. The portable package independently completed all five stages only for {1,2}.

**Check.** Use the pinned acceptance records to distinguish a whole index from a bound on n−i, a single slope or a smooth-row hypothesis. Inspect each source’s proof status before combining coverage.

## Fixed sources and checks

- [Common large binomial primes: complete index ranges](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/binomial-index-coverage.md) · 公共大素因子：哪些指标对全部合法 n,j 已验收 · Lean-checked · research artifact.
  - [REPORT.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20261001-lean-nonr7-01a0f779/continuations/20261005-lean-formal-seventyfive/REPORT.md)
  - [CURRENT-SCOPE.json](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20261001-lean-nonr7-01a0f779/continuations/20261005-lean-formal-seventyfive/reviews/CURRENT-SCOPE.json)
  - [TAIL30000-INDEPENDENT-ACCEPTED.json](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20261001-lean-nonr7-01a0f779/continuations/20261005-lean-formal-seventyfive/reviews/TAIL30000-INDEPENDENT-ACCEPTED.json)
  - [FINAL-REPORT-20261007.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20261001-lean-nonr7-01a0f779/publications/20261006-contribution30000/FINAL-REPORT-20261007.md)
- [Asymmetric Padé constraints give absolute heights, not exhaustive exclusions](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/asymmetric-pade-height.md) · 非对称 Padé 析取约束给出绝对高度，而非全域排除 · Author paper proof · not independently replayed. Absolute height estimates from Padé constraints are not exhaustive exclusions below those heights. Keep the affected indices and checked coverage separate.
  - [REPORT.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20260910-asymmetric-pade-022987af/delivery/REPORT.md)
  - [frontier.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20260910-asymmetric-pade-022987af/frontier.md)
- [Coprime cofactors force a common large binomial prime](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/binomial-coprime-cofactors.md) · 互素余因子迫使两个二项式系数有公共大素因子 · Lean-checked · library module. Coprime cofactors in two nearby prime-power representations supply a sufficient criterion with strict size and prime assumptions. Not all rows admit those representations.
  - [CofactorCriterion.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/Math/B699/CofactorCriterion.lean)
  - [B699CofactorCriterion.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/Tests/B699CofactorCriterion.lean)
  - [CofactorCriterion.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/Examples/CofactorCriterion.lean)
- [A height cutoff for a common prime divisor of two binomial coefficients](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/binomial-finite-height.md) · 以 n−i 为高度的公共素因子结论 · Lean-checked · research artifact. A separate high-index statement requires i≥4883 and n−i<122568684. It does not extend the collection of indices solved for every height.
  - [REPORT.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20261001-lean-nonr7-01a0f779/continuations/20261005-lean-halfhour/REPORT.md)
  - [FINITE-HEIGHT-INDEPENDENT-ACCEPTED.json](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20261001-lean-nonr7-01a0f779/continuations/20261005-lean-halfhour/reviews/FINITE-HEIGHT-INDEPENDENT-ACCEPTED.json)
- [A full slope-four subfamily for common binomial primes](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/binomial-slope-four.md) · 共同素因子问题中 n=4j 的全斜率子族 · Author paper proof · not independently replayed. The n=4j family uses external results and exact certificates in the cited paper argument. Its conclusion is not a Lean statement for arbitrary slopes.
  - [HANDOFF.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20260909-slope-four-243425d5/HANDOFF.md)
  - [derivation.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20260909-slope-four-243425d5/derivation.md)
  - [frontier.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20260909-slope-four-243425d5/frontier.md)
- [From explicit height bounds to coverage of seven whole binomial indices](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/bounded-rows-to-seven-indices.md) · 如何从高度界走到七个低指标的全 n,j 纸面证书 · Author paper proof · not independently replayed. Seven whole-index results (17,23,26,27,30,32,33) have separate computational-paper evidence. They are not automatically part of the kernel-accepted collection.
  - [REPORT.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20260910-seven-index-closure-77927828/delivery/REPORT.md)
  - [frontier.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20260910-seven-index-closure-77927828/frontier.md)
- [One prime for many binomial coefficients on a smooth four-term window](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/smooth-window-simultaneous-prime.md) · 三光滑四项窗口中的同一素数与多指标整除 · Lean-checked · research artifact. In the smooth four-term window the same prime works for the indicated lower indices at fixed n,j; it need not be uniform across all j.
  - [Main.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20260911-smooth-window-lean-894d6b50/lean/Main.lean)
  - [Congruence.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20260911-smooth-window-lean-894d6b50/lean/Congruence.lean)
  - [ExplicitFamilies.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20260911-smooth-window-lean-894d6b50/lean/ExplicitFamilies.lean)
  - [frontier.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20260911-smooth-window-lean-894d6b50/frontier.md)
- [Replaying a packaged proof is not the same as inheriting its earlier certificate](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/proof-engineering/portable-binomial-replay.md) · 移植证明的验收范围不等于旧证明的验收范围 · Partial replay · not a new theorem. In the portable repackage only the {1,2} leaf cleared all five acceptance stages. Failure to replay another package neither proves it false nor validates it using the earlier receipt.
  - [FINAL-REPORT-20261007.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20261001-lean-nonr7-01a0f779/publications/20261006-contribution30000/FINAL-REPORT-20261007.md)
  - [FINAL-INDEPENDENT-HANDOFF.json](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B699-Binomial/runs/20261001-lean-nonr7-01a0f779/publications/20261006-contribution30000/reviews/FINAL-INDEPENDENT-HANDOFF.json)

## Citation and source terms

HuanF with AI agents, [Common large binomial primes: complete index ranges](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/common-large-prime-binomial-coefficients/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Apache-2.0 repository; cited third-party works retain their terms](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/LICENSE).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/binomial-primes-and-intervals/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/common-large-prime-binomial-coefficients/record.json)
