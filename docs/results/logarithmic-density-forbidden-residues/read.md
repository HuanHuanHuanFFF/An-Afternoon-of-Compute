# Logarithmic density for forbidden residues with finitely many centers

有限个整数中心保证剩余集的对数密度存在

**Question.** Logarithmic density for forbidden residues with finitely many centers

**Answer.** For rows with distinct increasing moduli, one forbidden residue active from its modulus onward, a fixed finite set of integer centers suffices for logarithmic density of the survivors to exist.

有限个整数中心时剩余集的对数密度存在；去掉这一前提的全称问题仍未解。

**Evidence status (lead source):** Paper proof · AI-reviewed. Companion claims retain their individual status.

**Scope and limits.** A finite harmonic counterexample to zero-centering need not disprove the proposed finite majorant, much less construct an infinite oscillating system.

**Check.** At cutoff 24 compare classes (2,0),(3,0),(5,2) with their zero-centered version: the difference is 1/7+1/17−1/5=1/595 despite equal periodic density. Then inspect the distinct finite-center theorem.

## Fixed sources and checks

- [Logarithmic density for forbidden residues with finitely many centers](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/logarithmic-density/finite-integer-centers.md) · 有限个整数中心保证剩余集的对数密度存在 · Paper proof · AI-reviewed.
  - [finite-integer-centers.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/results/proofs/finite-integer-centers.md)
  - [REVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b25-delivery/REVIEW.md)
- [Does periodic density dominate the activated finite harmonic mass?](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/logarithmic-density/finite-harmonic-majorant.md) · 周期密度能否控制激活后有限调和质量？ · Open direction · not proved. The proposed uniform finite-harmonic inequality would suffice for the infinite question, but has not been proved. A related modulus-budget inequality has a different left side.
  - [universal-modulus-budget.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/results/proofs/universal-modulus-budget.md)
  - [OVERVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/OVERVIEW.md)
  - [REVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b25-delivery/REVIEW.md)
- [A harmonic budget for the density of a finite union of residue classes](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/logarithmic-density/finite-modulus-budget.md) · 有限单剩余类系统的调和预算不等式 · Paper proof · AI-reviewed. For distinct finite moduli ≤M with one residue per modulus, the sum of reciprocals is at most the periodic union density times H_M. This does not bound every activated truncation directly.
  - [universal-modulus-budget.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/results/proofs/universal-modulus-budget.md)
  - [finite-integer-centers.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/results/proofs/finite-integer-centers.md)
  - [REVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b25-delivery/REVIEW.md)
- [A tower obstructing density-only first-hit charging](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/logarithmic-density/first-kill-tower.md) · 塔族反驳只按密度给首次删除点收费 · Counterexample · restricted claim. A tower obstructs charging first deletions by final density alone; it is not an infinite counterexample to existence of logarithmic density.
  - [first-kill-obstruction.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/results/proofs/first-kill-obstruction.md)
  - [REVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b25-delivery/REVIEW.md)
- [Extracting an oscillating subsystem from excess over all finite heads](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/logarithmic-density/head-excess-extraction.md) · 从超过有限头极限的超额抽出振荡子系统 · Conditional · paper argument. Strict limsup excess over the limit for finite heads would permit extraction of an oscillating subsystem; the antecedent has not been exhibited.
  - [subsequence-extraction.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/results/proofs/subsequence-extraction.md)
  - [REVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b25-delivery/REVIEW.md)
  - [OVERVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/OVERVIEW.md)
- [Zero-centering does not maximize finite activated harmonic mass](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/logarithmic-density/zero-centering-harmonic-counterexample.md) · 零中心不一定最大化有限截断下的调和质量 · Counterexample · restricted claim. Equal periodic densities (11/15) coexist with a difference of 1/595 at the finite cutoff 24. What fails is local maximization by zero-centering.
  - [universal-modulus-budget.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/results/proofs/universal-modulus-budget.md)
  - [REVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b25-delivery/REVIEW.md)
  - [finite_lemma_audit.json](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B25-LogDensity/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b25-delivery/logs/finite_lemma_audit.json)

## Citation and source terms

HuanF with AI agents, [Logarithmic density for forbidden residues with finitely many centers](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/logarithmic-density-forbidden-residues/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Apache-2.0 repository; cited third-party works retain their terms](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/LICENSE).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/series-and-density/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/logarithmic-density-forbidden-residues/record.json)
