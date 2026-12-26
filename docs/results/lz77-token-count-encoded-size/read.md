# Token count is not encoded size or total encoder time

更少 token 不等于更少字节或更少编码时间

**Question.** Why can fewer LZ77 tokens make a compressed file larger?

**Answer.** A fourth-byte match key selected longer matches and fewer tokens yet added 3,485 bytes to the archived output. In another test, fewer tokens and fewer bytes still cost more encoding time.

LZ77 token 数、最终 DEFLATE 字节数与完整编码耗时是三个量；减少其中一个不保证另外两个下降。

**Evidence status (lead source):** Counterexample. Companion claims retain their individual status.

**Scope and limits.** A parser cost estimate is not the final compressed bitstream. The finite tests neither rank all parsers nor rule out price-aware parsing.

**Check.** Compare baseline and candidate on the same files and full encoder, recording token sequence, output bytes and elapsed time. Inspect downstream symbol alphabets and tree-building costs.

## Fixed sources and checks

- [Token count is not encoded size or total encoder time](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/compression/encoded-size-and-token-count.md) · 更少 token 不等于更少字节或更少编码时间 · Counterexample.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [round13.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round13.md)
  - [round25.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round25.md)
  - [cost-confirm-a-vs-combo.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round25/cost-confirm-a-vs-combo.json)
  - [sparse-offline-replay.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round25/sparse-offline-replay.json)
- [LZ77 hash-chain depth, table size and skip trade-offs](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/compression/hash-chain-search-tradeoffs.md) · LZ77 哈希链深度、扩表与跳步的质量/时间交换 · Experimental result. Match-chain depth 1→2 improved the recorded size by 0.300287 percentage points but added 0.86–1.22% time on the fixed files.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [round01.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round01.md)
  - [round02.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round02.md)
  - [round03.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round03.md)
- [Match-cache and range-minimum layouts: count reductions without speedups](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/compression/memory-layout-and-range-cache.md) · 匹配缓存、范围最小值与布局优化的真实成本 · Negative experimental result. Packing the chain-node representation saved about 27.7% of logical words yet was 1.4456% slower in the comparison. Count actual data movement and maintenance costs.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [round10.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round10.md)
  - [cycle-a12-screen-feedback.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/route-a/cycle-a12-screen-feedback.json)
  - [cycle-a13-feedback.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/route-a/cycle-a13-feedback.json)
- [Price-aware LZ77 parsing: dynamic programming versus complete encoded cost](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/compression/price-aware-parser-planning.md) · LZ77 价感知规划：局部价格与实际编码成本 · Negative experimental result. One price-aware same-end adjustment saved six bytes with roughly 0.25% additional total time. A DP price is not the whole encoded stream cost.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [round05.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round05.md)
  - [round07.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round07.md)
  - [round09.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/rounds/round09.md)
  - [block-cost-diagnostic.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round7/block-cost-diagnostic.json)
- [Candidate production versus selection and output visibility in compression](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/engineering/compression/producer-selector-visibility.md) · 压缩候选生成与选择：生产门槛、可见性和输出 · Negative experimental result. Changing a selector has no effect on matches the producer never exposes. Two follow-on variants preserved output and tokens across the 28-file panel.
  - [optimization-methods.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/docs/research/optimization-methods.md)
  - [price-output-feedback.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round27/price-output-feedback.json)
  - [producer-route-predeclaration.md](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round27/producer-route-predeclaration.md)
  - [b14-discarded-feedback.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/route-b/b14-discarded-feedback.json)
  - [b15-discarded-feedback.json](https://github.com/HuanHuanHuanFFF/Miner/blob/85eb57dc0bcb220bcd552bf6da82f1d6cb703345/competitions/deflate/evidence/round26/route-b/b15-discarded-feedback.json)

## Citation and source terms

HuanF with AI agents, [Token count is not encoded size or total encoder time](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/lz77-token-count-encoded-size/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Rights vary by artifact; no repository-wide grant](https://github.com/HuanHuanHuanFFF/Miner/blob/4fb8983574c70431f4c42bf079973bddcfe6c2e5/RIGHTS.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/lossless-compression/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/lz77-token-count-encoded-size/record.json)
