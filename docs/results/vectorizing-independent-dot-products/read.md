# Independent lane projections for exact tiled dot products

独立 lane 投影与保持舍入顺序的分块点积

**Question.** Independent lane projections for exact tiled dot products

**Answer.** Tiling distinct output lanes can preserve each scalar dot’s operation order. The archived complete-model implementation matched 1,800 paired checksums, but shape changed performance: recorded time ratios range from 0.4646 on ResNet to 1.1902 on MLP.

跨独立输出并行允许保留点积顺序；局部提速、有限校验与全输入逐位等价不能混称。

**Evidence status (lead source):** Historical formal proof and scoped partial results. Companion claims retain their individual status.

**Scope and limits.** The checksum and performance panel is finite and specific to the reported prototype. Lane-level proofs must also establish addresses, tails, fallback and output order.

**Check.** Trace a single valid lane through each scalar step; compare all actually written words, including edge shapes, before measuring the unchanged whole workload.

## Fixed sources and checks

- [Independent lane projections for exact tiled dot products](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/matrix-semantics/independent-lanes-and-ordered-dot.md) · 独立 lane 投影与保持舍入顺序的分块点积 · Historical formal proof and scoped partial results.
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L45)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L48)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L68)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L69)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L78)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L93)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L94)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r4-tile2x4/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r4-tile2x8/Kernel.lean)
  - [checkpoint-04-final.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/astra-collab-20261022-r4/checkpoint-04-final.md)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-direct-small/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-direct-nonnan/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d10-bmm-small-unroll/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r11-crossrow-p2-pack12-proof2/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r11-wide4-inline-proof3/Kernel.lean)
- [Native FP64 exact-dot prototypes: model-level cost and shape heterogeneity](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/numeric-kernels/exact-model-native-dot-cost.md) · FP64 原生精确点积原型的完整模型成本与形状差异 · Experimental result. Whole-model and per-shape ratios answer different questions. Matching all 1,800 paired checksums is finite evidence, not an all-input equivalence proof.
  - [README.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r26-1h-20261029T085515Z/README.md)
  - [native-summary.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r26-1h-20261029T085515Z/native-summary.json)
  - [analysis-40852769757-final-root.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r26-1h-20261029T085515Z/verification/analysis-40852769757-final-root.json)
  - [README.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r27-5h-20261029T194443Z/README.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r28-3h-20261030T171558Z/README.md)
- [Verified floating-point helpers versus whole-kernel performance](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/numeric-kernels/float32-helper-vs-whole-program.md) · 逐位正确的 Float32 组件不等于整包提速 · Negative experimental result. In one packing variant the BMM submeasurement dropped 22.9% yet the overall package slowed about 2%. Optimizing a subroutine and improving the program are different outcomes.
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round3h-20261024T112622Z/README.md)
  - [development-round-results.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round11h-20261025T173831Z/development-round-results.json)
- [Shared sparse-input support: exact work count and amortization](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/numeric-kernels/sparse-support-shared-gather.md) · 共享稀疏输入支撑：gather 节省与摊销判据 · Mathematical derivation (not fully formalized). For supports of sizes a,b and overlap t, sharing permits at most t fewer weight gathers per column but still uses a+b arithmetic steps. Preprocessing must pay for itself.
  - [SHARED-SUPPORT-AMORTIZATION.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r28-3h-20261030T171558Z/research/sparse-input/SHARED-SUPPORT-AMORTIZATION.md)
  - [ONE-SIDED-POSITIVE-DOT.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/torchlean/candidates/r28-3h-20261030T171558Z/research/sparse-input/ONE-SIDED-POSITIVE-DOT.md)
- [Machine-word indexing of natural-number matrix loops](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/matrix-semantics/machine-word-array-addressing.md) · 自然数矩阵循环的机字索引与不回卷地址证明 · Historical formal proof and scoped partial results. Replacing natural tensor indices by fixed machine words requires non-wrapping addresses and getter equality. Odd final rows, inactive lanes and empty shapes need independent checks.
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L43)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L44)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L46)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L80)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L116)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d4-global8/Kernel.lean)
  - [summary.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d4-global8/window2h-20261022/summary.json)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r10-bmm-longthin-usize/Kernel.lean)
  - [FloatLib_R4-W01_Report_zh.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/materials/20261022/R4-W01/FloatLib_R4-W01/FloatLib_R4-W01_Report_zh.md)
- [Singleton dot products, row reuse and guarded input preparation](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/matrix-semantics/singleton-reuse-and-preparation.md) · 单项点积与行级共享准备 · Historical formal proof and scoped partial results. At a singleton dot the decoded row may be reused only if the stored words and exception behavior match the original. A test with a single row may not exercise B reuse at all.
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L77)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L81)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L164)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L115)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L49)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r10-bmm-singleton-native/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d10-bmm-singleton-tuned/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d10-bmm-singleton-row-cache/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d10-bmm-singleton-double-cache/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r13-n1-prepared-row-output/Kernel.lean)
  - [result-1324009-f01-r13-n1-prepared-row-output-vs-f01-d12-scalar-combined.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round3h-20261024T112622Z/result-1324009-f01-r13-n1-prepared-row-output-vs-f01-d12-scalar-combined.json)
  - [R2-W04.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/materials/20261022/R2-W04/R2-W04/R2-W04.md)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d2-checked-floatarray/Kernel.lean)
  - [manifest.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d2-checked-floatarray/manifest.json)
- [Streaming matrix output with prefix correctness invariants](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/matrix-semantics/streamed-matrix-output.md) · 连续矩阵输出：前缀不变量和展平等价 · Historical formal proof and scoped partial results. A streaming output invariant concerns both prefix length and the value at every already written position; merely comparing final tensor shapes is too weak.
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L47)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L79)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L91)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L95)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L163)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L164)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L14)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d10-bmm-direct-rows/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d11-bmm-fused-output-proof3/Kernel.lean)
  - [review-output-final-math-handoff.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round7h-20261023T193125Z/review-output-final-math-handoff.md)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d11-bmm-direct-batch-rows-proof2/Kernel.lean)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r13-cross-fused-output/Kernel.lean)
  - [result-1324007-f01-r13-cross-fused-output-vs-f01-d12-scalar-combined.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round3h-20261024T112622Z/result-1324007-f01-r13-cross-fused-output-vs-f01-d12-scalar-combined.json)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-r13-n1-prepared-row-output/Kernel.lean)
  - [result-1324009-f01-r13-n1-prepared-row-output-vs-f01-d12-scalar-combined.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round3h-20261024T112622Z/result-1324009-f01-r13-n1-prepared-row-output-vs-f01-d12-scalar-combined.json)
  - [development-matrix-proof-status.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d7-research/round40m-20261028T142626Z/development-matrix-proof-status.json)
- [An exact zero certificate for tiny binary32 matrix products](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/mathematics/matrix-semantics/underflow-zero-certificate.md) · 极小 binary32 矩阵乘积的下溢零证书 · Historical formal proof and scoped partial results. A zero shortcut must certify the exponent and mantissa bound throughout the required input, not infer it from a few sampled products; output sign and fallback semantics still apply.
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md)
  - [RESULTS.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/research/RESULTS.md#L92)
  - [Kernel.lean](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/floatlib/candidates/f01-d11-bmm-underflow-zero-proof2/Kernel.lean)

## Citation and source terms

HuanF with AI agents, [Independent lane projections for exact tiled dot products](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/vectorizing-independent-dot-products/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Rights vary by artifact; no repository-wide grant](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/RIGHTS.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/floating-point-and-kernels/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/vectorizing-independent-dot-products/record.json)
