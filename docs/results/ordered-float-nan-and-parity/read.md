# A two-state composition law for ordered nearest-even sums inside a binade

固定 binade 的 RN-even 两状态组合律与前缀证书

**Question.** A two-state composition law for ordered nearest-even sums inside a binade

**Answer.** Within one fixed rounding grid, an ordered ties-to-even step depends on the parity of the accumulator index; two parity cases compose. A raw FloatLib sum containing signaling NaNs instead has payload-order obligations.

固定 binade 中可按奇偶两态复合；跨格或出现特殊值时不能照搬。

**Evidence status (lead source):** Mathematical derivation (not fully formalized). Companion claims retain their individual status.

**Scope and limits.** The grid must stay fixed for the whole block. Value equality up to NaN, payload equality and equality after reassociation are different contracts.

**Check.** Compare the updates starting at an even and an odd grid point. Test boundary crossings and a late signaling NaN using the reference word semantics.

## Fixed sources and checks

- [A two-state composition law for ordered nearest-even sums inside a binade](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/floating-point/fixed-binade-parity-composition.md) · 固定 binade 的 RN-even 两状态组合律与前缀证书 · Mathematical derivation (not fully formalized).
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [math_findings.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/materials/20261022/R2-W01/appendices/math_findings.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L109)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L110)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L111)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L112)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L113)
- [NaN payload selection, signaling priority and exact fallback replay](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/floating-point/nan-payload-signaling-and-replay.md) · NaN payload、signaling 优先级与精确重放 · Historical formal proof and scoped partial results. A dot of quiesced multiplication results has different signaling-NaN provenance from a raw-word sum. Compare payload bits rather than treating every NaN as one value.
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [math-reserve-index.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/math-reserve-index.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L67)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L77)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L119)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L125)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L126)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L128)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L129)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L130)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L131)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L162)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r7-nan-replay-fullpath/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r10-bmm-singleton-native/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d10-bmm-singleton-tuned/Kernel.lean)
  - [checkpoint-09-web-complete.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/astra-collab-20261022-r6/checkpoint-09-web-complete.md)
  - [astra-r12-conclusions.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round6h-20261024T051445Z/astra-r12-conclusions.json)
- [Native arithmetic with exact result guards and ordered fallback](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/floating-point/native-arithmetic-result-guards.md) · 原生加乘结果守卫与有序回退 · Historical formal proof and scoped partial results. A terminal result guard is tied to the exact ordered arithmetic and fallback. It does not permit reassociation or discarding the NaN payload.
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L36)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L37)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L41)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L42)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L66)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L118)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L132)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L133)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r7-nonnan-runtime/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d6-notnan-probe/Kernel.lean)

## Citation and source terms

HuanF with AI agents, [A two-state composition law for ordered nearest-even sums inside a binade](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/ordered-float-nan-and-parity/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Rights vary by artifact; no repository-wide grant](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/RIGHTS.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/floating-point-and-kernels/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/ordered-float-nan-and-parity/record.json)
