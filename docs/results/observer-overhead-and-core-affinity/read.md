# Performance observation changes the measured workload

性能观察器效应：插桩比例不等于可回收时间

**Question.** Performance observation changes the measured workload

**Answer.** Element-by-element instrumentation inflated two FloatLib workloads by about 8× and 4.69×. A requested CPU pin was also not the affinity of the measured child: the driver and the worker were different processes.

插桩会改变整项成本；驱动器的 CPU 亲和性也不能证明被测进程绑核成功。

**Evidence status (lead source):** Counterexample. Companion claims retain their individual status.

**Scope and limits.** Observed perturbations are workload-specific. Report uninstrumented whole-run time, identify the measured process, input and reachable branch; do not read the added overhead as an optimization opportunity.

**Check.** Compare instrumented versus untouched binaries; use the worker PID and executable identity rather than the launcher. Look up the frozen source and block-level measurements.

## Fixed sources and checks

- [Performance observation changes the measured workload](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/benchmarking/measurement-observer-effect.md) · 性能观察器效应：插桩比例不等于可回收时间 · Counterexample.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [profile-whole-multi-analysis-summary.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round3h-20261024T112622Z/profile-whole-multi-analysis-summary.md)
  - [closing-profile-analysis.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round24/closing-profile-analysis.json)
- [Compiler lowering and actual callsite scope before performance claims](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/benchmarking/compile-real-caller-before-attribution.md) · 先查真实调用与编译 lowering，再判定优化机会 · Experimental result. Inspect release assembly at the actual caller: a vectorized reduction was already present and removing two checked increments changed only a panic-position symbol.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [b26-checked-lowering-feedback.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/route-b/b26-checked-lowering-feedback.json)
  - [a14-a20-route-summary.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/route-a/a14-a20-route-summary.md)
- [Path coverage, fixed candidates and independent confirmations](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/benchmarking/coverage-and-frozen-confirmation.md) · 实际路径覆盖、冻结候选与独立确认 · Experimental result. All 3,600 singleton outputs in one test had m=1 and missed the intended B-cache path. Nonempty tests need not cover the edited branch.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [heldout-quality-feedback.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round25/sol/heldout-quality-feedback.md)
  - [round20.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round20.md)
- [Actual CPU affinity versus outer driver telemetry](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/benchmarking/isolating-runner-affinity.md) · CPU 绑核请求、驱动器与真实执行进程的遥测区分 · Counterexample. A CPU0 request left the actual engine allowed on CPUs 0–3. Binding a measurement to the launcher PID cannot certify worker placement.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [receipt.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/measurement-diagnosis/affinity-scope/receipt.json)
  - [a20-placement-feedback.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/route-a/a20-placement-feedback.json)
  - [v1-analysis.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/extension4h/v1-analysis.json)
- [Evidence-driven research: minimal discriminators and negative results](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/research-methods/evidence-driven-search.md) · 证据驱动的研究：最小判别实验与可复用负结果 · Experimental result. Separate a plausible mechanism from its actual code path, output and complete cost. A minimal discriminating experiment is methodological evidence, not a proof of an optimal research policy.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [round18.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round18.md)
  - [round19.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round19.md)
- [Pinning exact artifacts and layered verification boundaries](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/research-methods/pinned-artifacts-and-verification-boundaries.md) · 绑定精确制品：提取、证明、计时与可复核性 · Experimental result. A successful package label does not bind an extracted executable to a theorem or to measured timings. Compare exact source, proof and run receipts.
  - [snapshot-dependency-repair-check.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round25/snapshot-dependency-repair-check.json)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r28-3h-20261030T171558Z/README.md)

## Citation and source terms

HuanF with AI agents, [Performance observation changes the measured workload](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/observer-overhead-and-core-affinity/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Rights vary by artifact; no repository-wide grant](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/RIGHTS.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/benchmark-evidence/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/observer-overhead-and-core-affinity/record.json)
