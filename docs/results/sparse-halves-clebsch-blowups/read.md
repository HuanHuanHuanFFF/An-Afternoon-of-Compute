# An integer Gram certificate for the sparsest Clebsch half

Clebsch 图最稀疏半集的整数 Gram 证书

**Question.** An integer Gram certificate for the sparsest Clebsch half

**Answer.** The sparsest eight vertices of the 16-vertex Clebsch graph induce four edges. In its uniform independent t-blowup the optimum is exactly 4t²; forcing a whole neighborhood costs at least 6t².

Clebsch 图的稀疏半集可由整数 Gram 证书定值；强行保留整邻域则损失。

**Evidence status (lead source):** Paper proof · AI-reviewed. Companion claims retain their individual status.

**Scope and limits.** A theorem on this graph family does not settle the 1/50 conjecture for all triangle-free graphs. The general bound in the companion paper remains above 1/50.

**Check.** Check the integer identity MᵀM=8M with M=2A+6I−J and a half attaining equality. In the blowup use cluster occupancies, not an extrapolation from enumerated t.

## Fixed sources and checks

- [An integer Gram certificate for the sparsest Clebsch half](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/extremal-graph-theory/clebsch-half-gram.md) · Clebsch 图最稀疏半集的整数 Gram 证书 · Paper proof · AI-reviewed.
  - [CLEBSCH_CERTIFICATE.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B128-SparseHalf/runs/20261005-web-pro-hour-01a10b87/results/proofs/CLEBSCH_CERTIFICATE.md)
  - [REVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B128-SparseHalf/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b128-delivery/REVIEW.md)
  - [clebsch.json](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B128-SparseHalf/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b128-delivery/clebsch.json)
- [An explicit sparse-half bound for triangle-free graphs](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/extremal-graph-theory/triangle-free-half-density.md) · 无三角图稀疏半集的显式边数上界 · Paper proof · AI-reviewed. The explicit general triangle-free bound is about 0.0263662 N², above N²/50. Do not extrapolate the Clebsch half optimum to arbitrary graphs.
  - [GENERAL_BOUND_REFINED.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B128-SparseHalf/runs/20261005-web-pro-hour-01a10b87/results/proofs/GENERAL_BOUND_REFINED.md)
  - [GENERAL_BOUND.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B128-SparseHalf/runs/20261005-web-pro-hour-01a10b87/results/proofs/GENERAL_BOUND.md)
  - [REVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B128-SparseHalf/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b128-delivery/REVIEW.md)
- [Keeping an entire neighborhood obstructs a sparse-half template](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/extremal-graph-theory/whole-neighborhood-barrier.md) · 保留整邻域的模板为何达不到稀疏半集阈值 · Counterexample · restricted claim. In the same blowups, every full-neighborhood template already incurs at least 6t² edges. This refutes the restriction on the template, not the sparse-half target.
  - [CLEBSCH_CERTIFICATE.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B128-SparseHalf/runs/20261005-web-pro-hour-01a10b87/results/proofs/CLEBSCH_CERTIFICATE.md)
  - [FAILURE_BOUNDARIES.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B128-SparseHalf/runs/20261005-web-pro-hour-01a10b87/results/FAILURE_BOUNDARIES.md)
  - [REVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B128-SparseHalf/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b128-delivery/REVIEW.md)

## Citation and source terms

HuanF with AI agents, [An integer Gram certificate for the sparsest Clebsch half](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/sparse-halves-clebsch-blowups/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Apache-2.0 repository; cited third-party works retain their terms](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/LICENSE).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/additive-and-extremal-combinatorics/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/sparse-halves-clebsch-blowups/record.json)
