# Sharp length limits for a two-register 32/32-bit split accumulator

32/32 位分割两寄存器累加的精确长度上界

**Question.** Sharp length limits for a two-register 32/32-bit split accumulator

**Answer.** For signed 64-bit summands split as q·2^32+r, a signed Q limb and unsigned R limb hold up to 2^32 terms; a length-2^32+1 counterexample overflows this representation.

32/32 拆分累加器最多统一保证 2^32 项；单边无符号偏移、15 位配对乘法另有各自的界。

**Evidence status (lead source):** Mathematical derivation (not fully formalized). Companion claims retain their individual status.

**Scope and limits.** This is sharp for these limb widths and signedness, not a universal accumulation limit. Reconstruction requires wider arithmetic.

**Check.** For sharpness repeat −2^63+1 exactly 2^32+1 times symbolically, compare the exact high limb with its signed range, and inspect the offset and packed-product examples separately.

## Fixed sources and checks

- [Sharp length limits for a two-register 32/32-bit split accumulator](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/exact-integer-arithmetic/overlap-32-accumulator.md) · 32/32 位分割两寄存器累加的精确长度上界 · Mathematical derivation (not fully formalized).
  - [SHARP-LENGTH.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r28-3h-20261030T171558Z/research/overlap-accumulator/SHARP-LENGTH.md)
  - [OVERLAP32.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r28-3h-20261030T171558Z/research/overlap-accumulator/OVERLAP32.md)
- [Exact nonnegative-input dot product with one-sided unsigned offset](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/exact-integer-arithmetic/one-sided-offset-dot.md) · 非负输入点积的单边整数偏移与 unsigned64 乘积 · Mathematical derivation (not fully formalized). A one-sided unsigned offset recovers an exact dot by subtracting the offset times the shared row sum. The low product can exceed signed-64 range even when it fits unsigned.
  - [ONE-SIDED-POSITIVE-DOT.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r28-3h-20261030T171558Z/research/sparse-input/ONE-SIDED-POSITIVE-DOT.md)
  - [MATHEMATICS-RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r28-3h-20261030T171558Z/research/MATHEMATICS-RESULTS.md)
- [Two signed 15-bit products from one low UInt64 multiplication](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/exact-integer-arithmetic/paired-15-bit-dot-low-multiply.md) · 一次 UInt64 低乘提取两项 15 位有符号点积 · Mathematical derivation (not fully formalized). Two 15-bit signed products can be packed into one low 64-bit multiplication using separate coefficient lanes; the no-cross-digit-carry bounds justify the extraction.
  - [PAIR15.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r27-5h-20261029T194443Z/research/follow-on/paired15/PAIR15.md)
  - [MATHEMATICS-RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r27-5h-20261029T194443Z/research/MATHEMATICS-RESULTS.md)

## Citation and source terms

HuanF with AI agents, [Sharp length limits for a two-register 32/32-bit split accumulator](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/split-accumulator-overflow/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Rights vary by artifact; no repository-wide grant](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/RIGHTS.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/exact-integer-arithmetic/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/split-accumulator-overflow/record.json)
