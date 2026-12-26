# Replay clocks versus wall-clock execution

时钟回放、固定工作量和自然运行

**Question.** Replay clocks versus wall-clock execution

**Answer.** Two programs can agree under replayed external clock readings and stop at different states in an ordinary timed run. The replay tests decisions conditioned on a clock, not live runtime.

重放时钟下等价，不等于自然计时下相同。核对最终产物、基线、缓存有效期与资源实际读数。

**Evidence status (lead source):** Engineering study. Companion claims retain their individual status.

**Scope and limits.** The controls apply to the specified binaries and protocol. A matching hash, lower BSS or a repaired candidate does not alone demonstrate the claimed end-to-end behavior.

**Check.** Compare the paths under the same clock inputs, then run each unchanged binary under natural timing; retain final-output validity and independent repeats.

## Fixed sources and checks

- [Replay clocks versus wall-clock execution](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/engineering/performance-engineering/replay-clock-versus-wall-clock.md) · 时钟回放、固定工作量和自然运行 · Engineering study.
  - [CaravanPacketQuota-evidence.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/measured-resources/CaravanPacketQuota-evidence.tar.gz)
  - [same-elf-control-drift.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/measured-resources/same-elf-control-drift.tar.gz)
- [Baseline drift in ablation studies](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/engineering/benchmarking/ablation-baseline-drift.md) · 消融里的零并非总是基线 · Benchmark evidence. A nominally disabled treatment also disabled length selection, contaminating the control. A re-test fixes that particular confound, not every source of measurement error.
  - [engineering-lineage.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/engineering-lineage.md#%E6%9C%80%E5%90%8E%E5%86%B2%E5%88%BA%E7%9A%84%E8%B7%AF%E5%BE%84%E9%80%89%E6%8B%A9%E4%B8%8E%E9%A2%84%E7%AE%97%E4%BF%AE%E5%A4%8D)
  - [path-selection.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/search-dynamics/path-selection.tar.gz)
- [Replay, discovery and equal-budget endpoints](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/engineering/benchmarking/discovery-versus-endpoint.md) · 可以事后重建，不等于可以在线发现 · Benchmark evidence. A representation that reconstructs an answer after seeing it need not discover it from a blind input, and the overhead of discovering it can erase the eventual gain.
  - [slot-barriers.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/slot-barriers.md)
  - [engineering-lineage.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/engineering-lineage.md#%E6%9C%80%E5%90%8E%E5%86%B2%E5%88%BA%E7%9A%84%E8%B7%AF%E5%BE%84%E9%80%89%E6%8B%A9%E4%B8%8E%E9%A2%84%E7%AE%97%E4%BF%AE%E5%A4%8D)
  - [search-history.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/search-history.md)
- [Whole-process feasibility under hard budgets](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/engineering/correctness/whole-process-budget-validation.md) · 局部合法不等于整稿合法 · Engineering study. An internal repaired state is not the output contract: independently verify the actual emitted permutation, windows and DAG, and recompute the full integer cost.
  - [current-60311-process-audit.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/cold-fallback/current-60311-process-audit.tar.gz)
  - [score-audit.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/score-audit.md)
  - [engineering-lineage.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/engineering-lineage.md)
- [Snapshot validity and cache scope](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/engineering/implementation-contracts/snapshot-validity-and-scope.md) · 缓存究竟保存了什么？ · Engineering study. Equal endpoint outputs can mask a stale cache. The reuse argument has to cover the entire interval over which all inputs to the cached quantity stay fixed.
  - [boundrows-stale-snapshot-counterexample.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/measured-resources/boundrows-stale-snapshot-counterexample.tar.gz)
  - [c441-anchor-price-equivalence.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/measured-resources/c441-anchor-price-equivalence.tar.gz)
  - [c441-live-bounds-equivalence.tar.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/measured-resources/c441-live-bounds-equivalence.tar.gz)
  - [C441-LiveBounds-AnchorBounds-joint-audit.zh.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/validation/measured-resources/C441-LiveBounds-AnchorBounds-joint-audit.zh.md)
- [Identity is not reproducibility](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/engineering/reproducibility/identity-and-replay.md) · 身份核对、确定性重算与重建 · Engineering study. A hash identifies bytes. It does not establish the original compiler configuration, the branch executed or the cause of a score difference.
  - [recovery-fixed-structure-and-consensus.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/recovery-fixed-structure-and-consensus.md)

## Citation and source terms

HuanF with AI agents, [Replay clocks versus wall-clock execution](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/replay-clock-and-causal-ablation/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Original research writing: CC BY 4.0; covered code: MIT; external works excluded](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/benchmark-evidence/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/replay-clock-and-causal-ablation/record.json)
