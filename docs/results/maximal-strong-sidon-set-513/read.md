# A certified 17-point maximal strong Sidon set in [1,513]

区间 [1,513] 上 17 点极大强 Sidon 集的有限证书

**Question.** Can 17 integers block every addition to a strong Sidon set up to 513?

**Answer.** A 17-integer set in [1,513] is a maximal strong Sidon set: allowing a repeated summand, unordered pair sums are unique and no unused integer can be added.

闭区间 [1,513] 中有 17 元极大强 Sidon 集；极大指不可再加点，不是基数最大或最小。

**Evidence status (lead source):** Finite check · fixed scope. Companion claims retain their individual status.

**Scope and limits.** Two independent 40,320-case sweeps are not a joint 40,320² search. No infinite family, minimum cardinality or asymptotic constant follows.

**Check.** The pinned independent_p7.py builds the fixed witness. Test all sums including doubles and try each missing point; 314+314=455+173 explains the last exclusion.

## Fixed sources and checks

- [A certified 17-point maximal strong Sidon set in [1,513]](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/additive-combinatorics/maximal-sidon-513.md) · 区间 [1,513] 上 17 点极大强 Sidon 集的有限证书 · Finite check · fixed scope.
  - [REVIEW.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B156-Sidon/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b156-inventory/REVIEW.md)
  - [independent_p7.py](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B156-Sidon/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b156-inventory/independent_p7.py)
  - [independent-results.json](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/B156-Sidon/runs/20261005-web-pro-hour-01a10b87/reviews/20261005-b156-inventory/independent-results.json)

## Citation and source terms

HuanF with AI agents, [A certified 17-point maximal strong Sidon set in [1,513]](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/maximal-strong-sidon-set-513/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Apache-2.0 repository; cited third-party works retain their terms](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/LICENSE).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/additive-and-extremal-combinatorics/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/maximal-strong-sidon-set-513/record.json)
