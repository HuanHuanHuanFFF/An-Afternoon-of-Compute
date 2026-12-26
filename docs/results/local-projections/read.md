# All 63-coordinate patterns occur, yet one move must flip 125 bits

局部投影 · 63、64、65 位能看见多大的障碍？

**Question.** All 63-coordinate patterns occur, yet one move must flip 125 bits

**Answer.** In a 250-bit set all 63-coordinate patterns occur, but any path between the two uniform words needs a Hamming jump of 125.

任意 63 位投影完整，并不保证能用小步连接两个端点。

**Evidence status (lead source):** Verified construction. Companion claims retain their individual status.

**Scope and limits.** Pattern membership is observed, not a joint probability distribution; conclusions are worst-case.

**Check.** Count ones in the two groups and compare the distances from either endpoint to the middle layer.

---

**Local projections · Hamming barriers · A 250-switch construction**
任意 63 位的模式都能出现，但连接两个端点必须一次改变至少 125 位。把所有 64 位投影合起来，只能看出 62 位的障碍。

Split 250 bits into groups of 126 and 124. Let a and b be the numbers of ones in the two groups. Keep exactly the all-zero word, the all-one word and every word with (a, b) = (63, 62). A middle word is 125 flips from either endpoint. Any path from zero to one must start with a jump of at least 125, and a two-step path via any middle word attains it.

## What an observer can recover

For each t, retain every word whose restriction to **every** t-subset occurs in a kept word. Call this the t-local closure. Only pattern membership is observed. No probabilities or correlations across observations are provided.

| t | Words surviving all tests | Minimum largest step between endpoints |
| ---: | --- | ---: |
| 63 | The entire cube | 1 |
| 64 | Both endpoints and all words with b = 62 | 62 |
| 65 | Exactly the kept words | 125 |

A constant pattern is covered by an endpoint. A mixed pattern on at most 63 bits contains at most 62 of either value and fits the middle layer. At 64, a nonconstant word with b ≠ 62 exposes 63 equal bits from the second group and one opposite bit. At 65, the analogous test with 64 equal bits in the first group also forces a = 63. For the 64-coordinate closure, flip 62 second-group bits, change the first group one bit at a time and finish the second group.

## Realization and verification

In the [permutation construction, section 4](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/reconfiguration/local-marginals-and-synchronization.md), put u = 0.00003(62a − 63b). The score increment in log coordinates is log(1 + u) − u + (a + b) / (8.5 × 10¹¹). The rational inequality u − log(1 + u) ≥ u² / (2(1 + max(0,u))) follows by integrating the derivative. Every nonzero u therefore gives a negative increment. Coprimality leaves exactly the three count pairs above.

Run [the standalone Python check](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/tools/verify-projections.py) to check all 15,875 count pairs. Compare the [archived output](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility/belt.json) and [general bound](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/synchronized-moves.md). This example distinguishes a collection of all t-coordinate projections from one projection and from a joint probability distribution.

## Fixed sources and checks

- [All 63-coordinate patterns occur, yet one move must flip 125 bits](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/notes/local-projections.md) · 局部投影 · 63、64、65 位能看见多大的障碍？ · Verified construction.
  - [verify-projections.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/tools/verify-projections.py)
  - [belt.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility/belt.json)
- [Local observations can hide synchronized changes](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/mathematics/reconfiguration/local-marginals-and-synchronization.md) · 局部投影可以隐去必须同时发生的变化 · Mathematical note. Projection tests say only which patterns occur on each restricted support. Full two-coordinate coverage can conceal a compulsory simultaneous change involving many coordinates.
  - [verify-projections.py](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/tools/verify-projections.py)
  - [synchronous-moves.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/knowledge/synchronous-moves.md)
  - [radius.tsv](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility/radius.tsv)
  - [README.md](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/physical/README.md)
  - [star.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility/star.json)
  - [belt.in.gz](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility/belt.in.gz)
  - [belt.json](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/archive/competition/evidence/interpolation/visibility/belt.json)

## Citation and source terms

HuanF with AI agents, [All 63-coordinate patterns occur, yet one move must flip 125 bits](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/local-projections/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Original research writing: CC BY 4.0; covered code: MIT; external works excluded](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/optimization-and-reconfiguration/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/local-projections/record.json)
