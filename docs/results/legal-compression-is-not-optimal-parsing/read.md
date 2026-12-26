# Proof interface scope: totality, legal output and semantic equivalence

证明接口边界：总性、合法性不等于语义等价或最优性

**Question.** Proof interface scope: totality, legal output and semantic equivalence

**Answer.** The inspected parser specification certifies valid LZ77 output and length bounds, not an optimal or decision-identical parse. Separately, byte-preserving pipeline variants measured roughly 1.7% and 1.0% lower whole time in their respective paired comparisons.

解析输出合法、与旧版本字节相同、以及整套编码器更快，需要分别证明或测量。

**Evidence status (lead source):** Counterexample. Companion claims retain their individual status.

**Scope and limits.** A totality postcondition can be vacuous about optimality. Historical comparisons use different numbers of runners and blocks; proof time across machines is not a speed ratio.

**Check.** Inspect the actual postconditions and implementation hashes; compare bytes before treating timing results as an equivalence-preserving speedup.

## Fixed sources and checks

- [Proof interface scope: totality, legal output and semantic equivalence](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/formal-verification/totality-is-not-optimality.md) · 证明接口边界：总性、合法性不等于语义等价或最优性 · Counterexample.
  - [b38-no-owner-proof-preaudit.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/route-b/b38-no-owner-proof-preaudit.md)
  - [e1-real-clone-preflight.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/extension90m/route-e/e1-real-clone-preflight.json)
  - [VERIFICATION.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/candidates/r26-e-658-short-same-proof3/VERIFICATION.json)
- [Byte-preserving match-finder pipeline with independent proof and timing](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/compression/proof-preserving-pipeline.md) · 压缩匹配 pipeline：同字节输出、精确证明与独立计时 · Experimental result. The pipeline preserved output on the measured panel. The first saved timing comparison used four paired blocks on two runners, not an all-machine bound.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [README.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/candidates/r10-finder-pipeline-proof/README.md)
  - [round10.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round10.md)
- [Removing unreachable proof dependencies without changing executable bytes](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/formal-verification/verification-cost-and-dead-proof-dependencies.md) · 不改变 Rust 字节的不可达证明依赖精简 · Experimental result. Removing 104 unreachable proof declarations left the executable Rust bytes unchanged. Two validation times on different machines do not constitute a speed ratio.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [VERIFICATION.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/candidates/r5-h16-small-proofopt/VERIFICATION.json)
  - [VERIFICATION.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/candidates/r5-h16-smallc-proofopt/VERIFICATION.json)

## Citation and source terms

HuanF with AI agents, [Proof interface scope: totality, legal output and semantic equivalence](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/legal-compression-is-not-optimal-parsing/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Rights vary by artifact; no repository-wide grant](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/RIGHTS.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/lossless-compression/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/legal-compression-is-not-optimal-parsing/record.json)
