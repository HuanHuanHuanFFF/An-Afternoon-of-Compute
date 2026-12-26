# An inherited LZ77 match is a length–distance pair, not two independent values

LZ77 继承重叠匹配的长度距离不变量及反例

**Question.** An inherited LZ77 match is a length–distance pair, not two independent values

**Answer.** Extending an LZ77 match requires the same source offset and matching added byte; a length and distance cannot be chosen independently. In the specified dynamic program a winning length can recover its owner from the first covering record.

一个匹配见证是长度和距离这一对；动态规划能否省去 owner 数组还取决于填表顺序。

**Evidence status (lead source):** Counterexample. Companion claims retain their individual status.

**Scope and limits.** The first-cover rule depends on writing only newly reached lengths. Inherited, odd, tail or fallback routes are not automatically covered.

**Check.** Check the shifted source range and preceding byte at overlap boundaries; trace the first record reaching the chosen length before changing cache representation.

## Fixed sources and checks

- [An inherited LZ77 match is a length–distance pair, not two independent values](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/lossless-compression/lz77-overlap-invariant.md) · LZ77 继承重叠匹配的长度距离不变量及反例 · Counterexample.
  - [overlap-recurrence-boundary.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/route-b/overlap-recurrence-boundary.md)
  - [overlap-invariant-model.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/route-b/overlap-invariant-model.json)
- [Recovering a dynamic-programming match owner from a covering record](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/lossless-compression/dp-owner-recovery.md) · 动态规划长度赢家的来源恢复条件 · Mathematical derivation (not fully formalized). Choose the first cached record whose stop covers the winning length, only when new records write newly reached lengths. This is an owner argument, not an optimality proof.
  - [b38-no-owner-proof-preaudit.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/route-b/b38-no-owner-proof-preaudit.md)

## Citation and source terms

HuanF with AI agents, [An inherited LZ77 match is a length–distance pair, not two independent values](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/lz77-match-witness-and-dp-owner/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Rights vary by artifact; no repository-wide grant](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/RIGHTS.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/lossless-compression/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/lz77-match-witness-and-dp-owner/record.json)
