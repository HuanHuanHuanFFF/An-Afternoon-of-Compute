# Two distinct real numbers, one IEEE 754 binary64 word

**一个可复算的舍入碰撞**　两个分数的精确值不同，却会舍入成完全相同的双精度数。增加打印的小数位数无法把它们分开。

Let B = 250000000000001. Compare 100 exp(−x) for two inputs.

| Word | Input x |
| --- | --- |
| AB | 500060001 / B |
| BA | 60001 / B + 1 / 500000 |

Subtract the inputs over a common denominator. The log ratio of the two exact scores is **1 / (500000 B)**, strictly positive. Yet both rounded results have the hexadecimal bit pattern **4058fffcb90a146c**.

## How to certify a collision

For 0 < x < 1 the alternating cubic and quartic Taylor polynomials enclose exp(−x). Compute the endpoints as rational numbers, multiply by 100 and propose a binary64 candidate. Form the two exact midpoints between the candidate and its immediate neighbours. In both cases the entire enclosure lies strictly inside the same rounding cell. Tie handling never enters the proof.

This checks the two nearest binary64 values independently of the platform implementation of exp. It makes no promise about how a particular library evaluates the expression.

Run the following in the combinatorics repository. The witness has no external dependencies.

```sh
python3 engineering/numerical-reliability/fixed-binary64-witness.py
```

[Independent verifier](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/engineering/numerical-reliability/fixed-binary64-witness.py) · [Related benchmark counterexample](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/engineering/benchmarking/monotone-calibration-counterexample.md)
