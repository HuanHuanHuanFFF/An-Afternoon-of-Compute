# An Afternoon of Compute

**An open research archive by HuanF & AI agents** · 幻風的开放研究档案

> May these findings save you an afternoon of computation before finding them costs more than proving them again.
>
> 希望这些成果能在你检索到的成本超过重新证明它的成本之前，为你节省一个下午的算力。

[**Explore by question · 从问题出发**](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/#topics) · [Search · 检索](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/#catalog) · [Papers](references.md) · [Agent entry](docs/llms.txt) · [Small JSONL](docs/index.jsonl) · [All source records](catalog.jsonl)

## Start with a question

**How small is a counterexample to a facet-gap bound for order and chain polytopes?** Eight elements and seven covers are minimal, by a structural proof. The original eight-element pure example has gap 2, but the upper bound in Bhandari et al. (2025), Theorem 10 gives 1. [Read the counterexample](notes/poset-facet-gap.md) · [New mathematical note (PDF)](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/ebe0ac67a893894af05dc5d6fc520036037fb298/mathematics/poset-polytopes/facet-gap/paper.pdf) · [Original two-page PDF](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/poset-facet-gap.pdf) · [Run the verifier](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/tools/verify-poset.py)

*Gap Between the Number of Facets of the Two Poset Polytopes* · [10.1007/s00026-025-00776-9](https://doi.org/10.1007/s00026-025-00776-9) · [arXiv:2405.17646](https://arxiv.org/abs/2405.17646)

| Research note | What to look for |
| --- | --- |
| [Local projections](notes/local-projections.md) | 任意 63 位模式都能出现，为何还要同时翻转 125 位？ |
| [Projection width and Hamming connectivity](notes/synchronized-moves.md) | 从局部可扩展性到全局连通性，附 Lean 证明范围。 |
| [Analog category of C₁₂₀](notes/analog-category-c120.md) | 三种可缩源的不同阈值，附待独立复核的证明链。 |
| [Weighted-sum scalarization](notes/scalarization.md) | 保留所有正权重的并列赢家仍会漏掉多少分？ |
| [Lifting invariant planes](notes/invariant-planes.md) | 803 个模二平面中，有多少能继续提升？ |
| [Monotone benchmark calibration](notes/monotone-calibration.md) | 一对样本就足以否定一类校准方法。 |
| [IEEE 754 binary64](notes/binary64.md) | 两个真值不同的表达式为何舍入到同一组比特？ |
| [Evidence and literature review](notes/review.md) | 哪些结果有见证、哪些有形式化证明、哪些还需要复核？ |

## Source collections · 原始档案

| Revision | Coverage in this edition |
| --- | --- |
| [Combinatorics and Discrete Optimization](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/tree/ebe0ac67a893894af05dc5d6fc520036037fb298) | 86 entries (85 historical + new research note) · mathematical and engineering notes originating in ICPC 2026 Online Challenge 2 powered by Huawei, CF2291A |
| [Lean Math Lab](https://github.com/HuanHuanHuanFFF/lean-math-lab/tree/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69) | 36 entries · eight mathematical problems, including exact arithmetic, additive combinatorics, prime distribution, logarithmic density, extremal graph theory and Lean formalization; evidence levels distinguished |
| [Miner](https://github.com/HuanHuanHuanFFF/Miner/tree/4fb8983574c70431f4c42bf079973bddcfe6c2e5) | 45 entries · floating-point arithmetic, exact integer arithmetic, lossless compression, verified numerical kernels and benchmark methodology; competition history preserved separately |

## How to reuse this archive

Follow a topic or paper to the linked argument. Check the object, assumptions, evidence and revision before reusing it. A result may be a theorem about a fixed family, a single counterexample, a failed attempt, or a partial investigation. Each source record has an explicit [coverage assignment](docs/coverage.jsonl). Each independent reading unit has a stable URL, a lightweight Markdown and a JSON representation with the scoped finding, methods for checking it and revision-pinned evidence. Inclusion implies no claim of priority.

这份档案为遇到相似问题的人和智能体保留结论、证明、反例、失败路径与未解决的部分。可以从问题出发，不必先知道它源于哪一场比赛。每个来源独立保存，只有收录新研究时才需要再生成目录。

[Archiving and credits](ARCHIVING.md) · Edition 05 · 26 December 2026
