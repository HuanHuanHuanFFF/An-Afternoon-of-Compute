# Exact quotient rounding cells at power-of-two boundaries

二次幂目标的精确有理舍入 cell：half / quarter 守卫

**Question.** Exact quotient rounding cells at power-of-two boundaries

**Answer.** Immediately below an ordinary normal power of two, the neighbor spacing is finer than immediately above it. In the quotient test the lower-side guard can be 4g≤D where the upper-side guard uses 2g≤D.

二次幂两侧舍入格不对称；最小正规数的边界还需单独处理。

**Evidence status (lead source):** Counterexample. Companion claims retain their individual status.

**Scope and limits.** The formulas assume the specified integer quotient representation, full-width gap and ties-to-even. Other rules, subnormal boundaries, NaNs and word overflow must not silently pass.

**Check.** Use exact ordered integers on both sides of the proposed target. Inspect the low-side and minimum-normal cases before replacing division or rounding tests.

## Fixed sources and checks

- [Exact quotient rounding cells at power-of-two boundaries](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/certified-numerics/rounding-cells-power-boundaries.md) · 二次幂目标的精确有理舍入 cell：half / quarter 守卫 · Counterexample.
  - [GAP-BOUNDARY.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round7h-20261028T203856Z/development-scalar/quotient-boundary/GAP-BOUNDARY.md)
  - [gap-boundary-model.py](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round7h-20261028T203856Z/development-scalar/quotient-boundary/gap-boundary-model.py)
  - [gap-boundary-model.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round7h-20261028T203856Z/development-scalar/quotient-boundary/gap-boundary-model.json)
- [Rounding carry as exact exponent packing addition](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/exact-integer-arithmetic/normal-mul-exponent-carry.md) · 正规数乘法舍入进位可由指数打包加法表达 · Mathematical derivation (not fully formalized). For bounded normal significands and the stated exponent range a rounding carry can be absorbed in exponent packing. This is not an identity for arbitrary bit patterns.
  - [PAPER-PROOF.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round6h-20261027T211247Z/research/wordcarry-review/PAPER-PROOF.md)
- [Bounded integer products and exact binary32 rounding shortcuts](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/floating-point/bounded-product-rounding.md) · 24×24 位乘积边界与精确舍入捷径 · Historical formal proof and scoped partial results. A pair of 24-bit significands has fewer than 48 product bits. Replacing a leading-bit search with one comparison requires the normal-product range, not just any 48-bit input.
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [NEXT-MUL-INTERFACE.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round40m-20261028T142626Z/development-math/NEXT-MUL-INTERFACE.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L38)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L54)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L56)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L13)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r6-web-lowguards/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r6-normal-mul-proof1/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r23-dev-outline-public1/Kernel.lean)
  - [development-probe2-accepted.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round40m-20261028T142626Z/development-probe2-accepted.json)
- [Exact dyadic decoding of binary32 normal words](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/floating-point/exact-dyadic-decode.md) · 正规数二进制精确解码与机字往返 · Historical formal proof and scoped partial results. The signed integer significand times a power of two represents a normal binary32 word exactly. Exponent-zero and exponent-all-ones patterns require different handling.
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [MATH_AUDIT.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/materials/20261022/R2-W03/FloatLib-R2-W03/analysis/MATH_AUDIT.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L40)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L49)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L114)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L115)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L134)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L15)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L16)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d2-checked-floatarray/Kernel.lean)
  - [manifest.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d2-checked-floatarray/manifest.json)
  - [R2-W03-report.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/materials/20261022/R2-W03/FloatLib-R2-W03/R2-W03-report.md)
  - [R2-W04.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/materials/20261022/R2-W04/R2-W04/R2-W04.md)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r17-dev-u32-roundtrip-repair2/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r17-dev-u64-roundtrip-repair1/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r17-dev-u64-lowering1/Kernel.lean)
- [When exponent separation absorbs a smaller float addend](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/floating-point/exponent-gap-absorption.md) · 正规浮点加法指数差吸收条件 · Historical formal proof and scoped partial results. A 26-exponent gap suffices in the bounded, guarded adder described. Opposite-sign subtraction at a power-of-two boundary and exceptional words require the original conditions.
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [word-add-boundary-check.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/deepseek-20261025/word-add-boundary-check.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L58)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L18)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r6-web-absorption26-proof2/Kernel.lean)
  - [SUMMARY.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/deepseek-20261025/SUMMARY.md)
- [Exact bit-field guards for finite and non-NaN binary32 values](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/floating-point/finite-and-nonnan-word-guards.md) · binary32 有限性、非 NaN 与原字守卫 · Historical formal proof and scoped partial results. In the specified unsigned predicate, subtracting one from zero wraps. It selects both signed zeros as well as a stated normal exponent range; non-NaN is not finite.
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L35)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L39)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L52)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L53)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L117)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L127)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d6-bits-proof2/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r6-normal-add-proof1/Kernel.lean)

## Citation and source terms

HuanF with AI agents, [Exact quotient rounding cells at power-of-two boundaries](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/binary32-boundaries-and-rounding-cells/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Rights vary by artifact; no repository-wide grant](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/RIGHTS.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/floating-point-and-kernels/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/binary32-boundaries-and-rounding-cells/record.json)
