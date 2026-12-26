# A faster point can lose reward in a moving-neighbor Pareto score

移动邻居的非单调分数：更快或更小不保证奖励增加

**Question.** A faster point can lose reward in a moving-neighbor Pareto score

**Answer.** On fixed snapshot 30183, improving the time coordinate from 0.45 to 0.42 at fixed size reduced the neighbor-based reward from about 8.49% to 0.887%. The former neighbor no longer made the same contribution.

真实坐标更优，随前沿邻居变化的评分反而可降；先平均坐标再打分也不等于平均分。

**Evidence status (lead source):** Counterexample. Companion claims retain their individual status.

**Scope and limits.** This refutes monotonicity of that scoring rule on its frozen comparison set, not Pareto dominance itself. Timing noise and cross-family calibration are separate effects.

**Check.** Recompute each coordinate against the same frozen frontier; score the actual blocks separately before aggregating.

## Fixed sources and checks

- [A faster point can lose reward in a moving-neighbor Pareto score](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/multiobjective/nonmonotone-pareto-reward.md) · 移动邻居的非单调分数：更快或更小不保证奖励增加 · Counterexample.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [opportunity-scan.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round27/opportunity-scan.json)
  - [dna-variance-diagnosis.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round17/dna-variance-diagnosis.json)
  - [score-algebra-29650.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round24/score-algebra-29650.json)
- [Why scoring a mean coordinate is not averaging nonlinear scores](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/benchmarking/nonlinear-score-aggregate.md) · 为什么非线性评分不能先平均坐标再评价 · Counterexample. For a nonlinear frontier scorer, scoring the average coordinate may invent a favorable window that no individual block reached. Score the blocks before summarizing them.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [dna-variance-diagnosis.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round17/dna-variance-diagnosis.json)
  - [final-geometry-29647.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round24/final-geometry-29647.json)
  - [summary.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round24/confirmation-29647/summary.json)
- [Paired ratio calibration and failure of cross-family coefficient transfer](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/benchmarking/paired-ratio-domain-transfer.md) · 配对比值校准：跨算法族系数失效反例 · Counterexample. Ratios calibrated on one algorithm family overpredicted another. Same-runner matched reference ratios reduce one confound, without proving transfer.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [calibration.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round6/formal-474/calibration.json)
  - [public361-calibration.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round7/public361-calibration.json)
  - [round03.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round03.md)

## Citation and source terms

HuanF with AI agents, [A faster point can lose reward in a moving-neighbor Pareto score](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/pareto-score-nonmonotonicity/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Rights vary by artifact; no repository-wide grant](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/RIGHTS.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/benchmark-evidence/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/pareto-score-nonmonotonicity/record.json)
