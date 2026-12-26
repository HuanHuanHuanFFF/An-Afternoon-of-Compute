# A fixed excess gap leaves finitely many ratio-four product triples

连续乘积比为四时，固定额外间隙只剩有限三元组

**Question.** A fixed excess gap leaves finitely many ratio-four product triples

**Answer.** Write Pₖ(n)=(n+1)…(n+k). With k≥2, n+k≤m and Pₖ(m)=4Pₖ(n), a fixed excess gap h=m−n−k gives only finitely many solutions and h must be at least 8.

两个连续乘积相差四倍时，固定超额间隔仅有有限解；不是统一排除所有间隔。

**Evidence status (lead source):** Lean-checked · research artifact. Companion claims retain their individual status.

**Scope and limits.** The reflected-sum obstruction and two-prime cofactor theorem have different hypotheses and different evidence status; the latter is a paper argument not independently replayed.

**Check.** Fix h before using the finiteness argument. For the prime-power exclusion check the shape of S=m+n+k+1 in the archived Lean artifact.

## Fixed sources and checks

- [A fixed excess gap leaves finitely many ratio-four product triples](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/fixed-gap-consecutive-products.md) · 连续乘积比为四时，固定额外间隙只剩有限三元组 · Lean-checked · research artifact.
  - [FixedGap.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B686-Four/runs/20260908-formalization-92c221/lean/shortgap/FixedGap.lean)
  - [Consumer.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B686-Four/runs/20260908-formalization-92c221/lean/shortgap/Consumer.lean)
  - [report.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B686-Four/runs/20260908-formalization-92c221/report.md)
  - [acceptance.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B686-Four/runs/20260908-formalization-92c221/notes/shortgap/acceptance.md)
- [The reflected sum cannot be twice a prime power](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/reflected-sum-twice-prime-power.md) · 连续乘积比为四的反射和不能是素数幂的两倍 · Lean-checked · research artifact. For the stated ratio-four equation, the reflected sum m+n+k+1 cannot have the shape 2pᵃ. This does not eliminate other shapes of the sum.
  - [TwicePrimePower.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B686-Four/runs/20260908-formalization-92c221/lean/reflected/TwicePrimePower.lean)
  - [report.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B686-Four/runs/20260908-formalization-92c221/report.md)
  - [ledger.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B686-Four/runs/20260908-formalization-92c221/ledger.md)
- [Two-prime concentration gives subfamily finiteness for ratio-four products](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/arithmetic-combinatorics/two-prime-cofactor-finiteness.md) · 反射和集中于两个素数时的子族有限性 · Author paper proof · not independently replayed. With the two selected primes fixed and a remaining cofactor controlled polynomially in k, the cited paper gives subfamily finiteness. No unrestricted finiteness or independent replay is asserted.
  - [PROOF.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B686-Four/runs/20260910-two-prime-finiteness-bc8d653b/delivery/PROOF.md)
  - [DEPENDENCIES.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B686-Four/runs/20260910-two-prime-finiteness-bc8d653b/delivery/DEPENDENCIES.md)
  - [frontier.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B686-Four/runs/20260910-two-prime-finiteness-bc8d653b/frontier.md)

## Citation and source terms

HuanF with AI agents, [A fixed excess gap leaves finitely many ratio-four product triples](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/consecutive-products-in-ratio-four/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Apache-2.0 repository; cited third-party works retain their terms](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/LICENSE).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/binomial-primes-and-intervals/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/consecutive-products-in-ratio-four/record.json)
