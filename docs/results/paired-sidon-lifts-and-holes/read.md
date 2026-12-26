# When does a two-point integer lift preserve a strong Sidon set?

成对整数提升保持强 Sidon 性的充要条件

**Question.** When does a two-point integer lift preserve a strong Sidon set?

**Answer.** Starting from distinct modular strong Sidon bases, a two-layer integer lift preserves the strong Sidon property exactly when the chosen within-fiber gaps are pairwise distinct under the stated bounds.

成对提升的间隔互异可以保证强 Sidon，但不能直接保证极大；随机种子还会留下可加点。

**Evidence status (lead source):** Paper proof · AI-reviewed. Companion claims retain their individual status.

**Scope and limits.** A completion size bound assumes few nonbase holes; a suitable seed for every large p has not been established. The random single-layer estimate uses independent uniform choices.

**Check.** Separate the same-residue and cross-residue pair sums; then inspect the random and conditional completion arguments under their own assumptions.

## Fixed sources and checks

- [When does a two-point integer lift preserve a strong Sidon set?](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/additive-combinatorics/paired-sidon-lift.md) · 成对整数提升保持强 Sidon 性的充要条件 · Paper proof · AI-reviewed. With exactly two layers per base residue, distinct gaps characterize the strong Sidon property in this construction. They do not imply that no further point can be added.
  - [PROOFS.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B156-Sidon/runs/20261005-web-pro-hour-01a10b87/results/proofs/PROOFS.md)
  - [REVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B156-Sidon/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b156-math/REVIEW.md)
- [Random single-layer Singer lifts leave many addable points](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/additive-combinatorics/random-singer-lift-holes.md) · 随机单层 Singer 提升为何留下许多可加点 · Paper proof · AI-reviewed. Independent random single-layer Singer lifts leave addable points under the stated distribution. Failure of this seed family does not exclude correlated or deliberately chosen seeds.
  - [PROOFS.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B156-Sidon/runs/20261005-web-pro-hour-01a10b87/results/proofs/PROOFS.md)
  - [REVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B156-Sidon/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b156-math/REVIEW.md)
- [Few nonbase holes suffice for a small maximal Sidon completion](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/additive-combinatorics/small-maximal-sidon-conditional.md) · 非基底漏点若线性有界即可小规模极大补全 · Conditional · paper argument. The small-completion estimate assumes at most Kp nonbase holes. Existence of suitably sparse seeds at all required scales remains open.
  - [PROOFS.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B156-Sidon/runs/20261005-web-pro-hour-01a10b87/results/proofs/PROOFS.md)
  - [REVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B156-Sidon/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b156-math/REVIEW.md)

## Citation and source terms

HuanF with AI agents, [When does a two-point integer lift preserve a strong Sidon set?](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/paired-sidon-lifts-and-holes/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Apache-2.0 repository; cited third-party works retain their terms](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/LICENSE).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/additive-and-extremal-combinatorics/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/paired-sidon-lifts-and-holes/record.json)
