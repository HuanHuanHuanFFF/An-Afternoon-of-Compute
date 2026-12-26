# Count-binned absolute error improves a uniform power-of-two radius

按 binade 分组的绝对误差锐化及 2720 单位反例

**Question.** Count-binned absolute error improves a uniform power-of-two radius

**Answer.** Grouping prefix errors by binade sharpens the archived uniform radius to less than one third for the stated exact-product model. A 512-term witness rules out a blanket one-quarter bound.

按累加位置的 binade 分组可缩紧误差界，但不能擅自缩到四分之一。

**Evidence status (lead source):** Mathematical derivation (not fully formalized). Companion claims retain their individual status.

**Scope and limits.** The sharpened estimate is for n≤2^L, L≤30 and strict power-of-two bounds on the terms; exact representability and the rounding order matter.

**Check.** Sum absolute half-ULP bounds over the dyadic groups and check the exact 512-term witness. Read the baseline enclosure before applying the sharper model.

## Fixed sources and checks

- [Count-binned absolute error improves a uniform power-of-two radius](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/certified-numerics/binade-binned-error-bound.md) · 按 binade 分组的绝对误差锐化及 2720 单位反例 · Mathematical derivation (not fully formalized).
  - [BINADE-ONE-THIRD-BOUND.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r27-5h-20261029T194443Z/research/fp-proof/follow-on/BINADE-ONE-THIRD-BOUND.md)
  - [WRONG-ACCEPT-718.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r27-5h-20261029T194443Z/research/fp-proof/follow-on/WRONG-ACCEPT-718.md)
  - [POWER-ENDPOINT-PRODUCER.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r27-5h-20261029T194443Z/research/fp-cost/POWER-ENDPOINT-PRODUCER.md)
  - [MATHEMATICS-RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r27-5h-20261029T194443Z/research/MATHEMATICS-RESULTS.md)
- [Deterministic binary64 fold enclosure for exact binary32 products](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/certified-numerics/strict-dyadic-binary64-enclosure.md) · binary32 精确乘积的 binary64 有序累加误差界 · Mathematical derivation (not fully formalized). The binary64 enclosure uses exact products of finite binary32 inputs and bounds every prefix in the specified order. It does not assume arbitrary real products are representable.
  - [F64-ENCLOSURE-REVIEW.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round7h-20261028T203856Z/research/rounding-review/notes/F64-ENCLOSURE-REVIEW.md)

## Citation and source terms

HuanF with AI agents, [Count-binned absolute error improves a uniform power-of-two radius](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/binned-roundoff-in-ordered-dot-products/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Rights vary by artifact; no repository-wide grant](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/RIGHTS.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/floating-point-and-kernels/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/binned-roundoff-in-ordered-dot-products/record.json)
