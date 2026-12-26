# Sharp signed-64 block length for split spatial Winograd products

空间 Winograd 25 位分割的 14 项锐界与 15 通道反例

**Question.** Sharp signed-64 block length for split spatial Winograd products

**Answer.** Under the specified scaling and 25-bit split, the high-product bound H satisfies 14H<2^63<15H. Fourteen terms fit uniformly, while the documented sharpness construction defeats a 15-term signed-64 block.

指定 Winograd 变换的输入界与拆位规则下，统一安全的块长是 14，而不是 15。

**Evidence status (lead source):** Counterexample. Companion claims retain their individual status.

**Scope and limits.** Do not transfer the bound to other scales or signedness. Bias rescaling and final sign recovery have independent preconditions.

**Check.** Check the L1 transform bounds and the high- and low-limb products; replay the extremal aligned input at the fifteenth term.

## Fixed sources and checks

- [Sharp signed-64 block length for split spatial Winograd products](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/exact-integer-arithmetic/winograd-signed-block-bound.md) · 空间 Winograd 25 位分割的 14 项锐界与 15 通道反例 · Counterexample.
  - [BLOCK-BOUND.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r28-3h-20261030T171558Z/research/winograd-bounds/BLOCK-BOUND.md)
  - [MATHEMATICS-RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r28-3h-20261030T171558Z/research/MATHEMATICS-RESULTS.md)
- [Dyadic rescaling and terminal signed recovery for exact Winograd transforms](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/exact-integer-arithmetic/winograd-dyadic-rescaling-and-mod128.md) · Winograd 整数域四倍重标度与模 128 终点恢复 · Mathematical derivation (not fully formalized). Rescaling by two binary exponents requires multiplying the bias numerator by four as well; boundary exponents 0/1 and the sign of zero cannot be silently discarded.
  - [REBASE-NOT-DIVIDE.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r28-3h-20261030T171558Z/research/winograd-bounds/REBASE-NOT-DIVIDE.md)
  - [MODULAR-CLOSURE.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r28-3h-20261030T171558Z/research/winograd-bounds/MODULAR-CLOSURE.md)
  - [BLOCK-BOUND.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r28-3h-20261030T171558Z/research/winograd-bounds/BLOCK-BOUND.md)

## Citation and source terms

HuanF with AI agents, [Sharp signed-64 block length for split spatial Winograd products](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/signed-winograd-block-length/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Rights vary by artifact; no repository-wide grant](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/RIGHTS.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/exact-integer-arithmetic/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/signed-winograd-block-length/record.json)
