# A smaller static workspace does not guarantee lower peak resident memory

静态工作区缩小，不等于进程峰值内存下降

**Question.** Can shrinking an ELF BSS segment predict lower peak RSS?

**Answer.** Overlaying two workspaces with disjoint lifetimes removed 8,323,072 bytes of BSS. Yet the peak resident set differences had opposite signs in the ordinary run and the fixed-work diagnostic.

复用不同阶段的存储，静态 BSS 确实减少了约 8.3 MB；普通运行与固定工作量诊断的 RSS 差值方向相反。

**Evidence status (lead source):** Engineering study. Companion claims retain their individual status.

**Scope and limits.** An ELF segment and pages actually resident in a process measure different things. The static saving is established; a stable runtime saving of that size is not.

**Check.** Compare the reported 55,897,600 and 47,574,528 BSS bytes. Then compare the two process-level measurement protocols on the same input; keep their disagreement visible.

## Fixed sources and checks

- [Workspace lifetime, ELF BSS and peak RSS](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/engineering/performance-engineering/static-footprint-versus-peak-rss.md) · 工作区生命周期与峰值内存 · Engineering study. Overlaying buffers reduced ELF .bss by 8,323,072 bytes. That fact is a static footprint measurement, not a guaranteed decrease of the same size in peak resident memory.
  - [CaravanPhaseOverlay-evidence.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/measured-resources/CaravanPhaseOverlay-evidence.tar.gz)

## Citation and source terms

HuanF with AI agents, [A smaller static workspace does not guarantee lower peak resident memory](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/static-bss-versus-peak-resident-memory/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Original research writing: CC BY 4.0; covered code: MIT; external works excluded](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/benchmark-evidence/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/static-bss-versus-peak-resident-memory/record.json)
