# Determinant of the A071999 paired-index matrix

用配对分块求 A071999 整数矩阵的行列式

**Question.** Determinant of the A071999 paired-index matrix

**Answer.** With diagonal entries one, the sparse A071999 matrix breaks into paired 2×2 blocks and singleton indices. Its determinant is the product of 1−h(n−h) over 1≤h≤floor((n−1)/2).

配对分块给出 A071999 的已知行列式恒等式；包括 n=0 的空积。

**Evidence status (lead source):** Lean-checked · library module. Companion claims retain their individual status.

**Scope and limits.** The matrix is indexed from zero and the diagonal entry takes precedence; this is an existing identity formalized in a library module, not a new universal determinant formula.

**Check.** Construct the pairs i+j+2=n, collect the nontrivial 2×2 blocks, and compare the finite product with the pinned Lean library statement.

## Fixed sources and checks

- [Determinant of the A071999 paired-index matrix](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/linear-algebra/paired-index-determinant.md) · 用配对分块求 A071999 整数矩阵的行列式 · Lean-checked · library module.
  - [A071999.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/Math/A071999.lean)
  - [A071999Audit.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/Tests/A071999Audit.lean)
  - [ReusingA071999.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/Examples/ReusingA071999.lean)
  - [README.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/F1-A071999/README.md)

## Citation and source terms

HuanF with AI agents, [Determinant of the A071999 paired-index matrix](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/paired-index-matrix-determinant/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Apache-2.0 repository; cited third-party works retain their terms](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/LICENSE).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/series-and-density/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/paired-index-matrix-determinant/record.json)
