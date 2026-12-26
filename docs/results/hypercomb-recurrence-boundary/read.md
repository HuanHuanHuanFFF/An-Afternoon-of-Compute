# A boundary correction for the hypercomb continuant

超梳递推的边界修正与连续子式闭式

**Question.** A boundary correction for the hypercomb continuant

**Answer.** A continuant identity accounts for the initial terms of the hypercomb recurrence. An older proposed factorization differs by b²z₀; this invalidates that algebraic step, not the conjectured unimodality.

超梳递推的边界项可精确核对；整个根扇区与单峰性证明链仍有未形式化部分。

**Evidence status (lead source):** Lean-checked · research artifact. Companion claims retain their individual status.

**Scope and limits.** Separate the exact ring identities from the proposed root-sector argument. The Galvin–Sharpe v5 recurrence is distinct from earlier withdrawn reasoning.

**Check.** Expand both expressions symbolically, check the two base terms, then test their recurrence. For unimodality, follow the candidate dependencies independently.

## Literature

- [Independent set sequence of some linear hypertrees](https://academicweb.nd.edu/~dgalvin1/pdf/journal/linear-hyperpaths_J.pdf) · Section 2.5 gives the hypercomb recurrence context. The archive records an algebraic boundary check, not a published proof of the full sector conjecture.

## Fixed sources and checks

- [A boundary correction for the hypercomb continuant](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/enumerative-combinatorics/continuant-boundary-correction.md) · 超梳递推的边界修正与连续子式闭式 · Lean-checked · research artifact.
  - [Continuant.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/M1-Hypercomb/lean/Continuant.lean)
  - [verification.json](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/M1-Hypercomb/independent/verification.json)
  - [README.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/M1-Hypercomb/README.md)
- [A missing term in a second-order recurrence factorization](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/enumerative-combinatorics/recurrence-factorization-error.md) · 旧递推分解式遗漏的边界项 · Counterexample · restricted claim. Expanding the two proposed expressions gives a difference b²z₀. This counterexample to an identity is not a counterexample to hypercomb unimodality.
  - [AlgebraAudit.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/M1-Hypercomb/independent/AlgebraAudit.lean)
  - [verification.json](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/M1-Hypercomb/independent/verification.json)
  - [README.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/M1-Hypercomb/README.md)
- [From a root sector to hypercomb unimodality: candidate route](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/results/enumerative-combinatorics/sector-route-to-unimodality.md) · 由复根扇区到超梳单峰性的候选论证 · Candidate paper proof · partial Lean. Local algebra and positivity have checks; the hypergraph interpretation, root continuity and convolution are not an end-to-end Lean proof. Preserve the candidate status.
  - [proof-draft.md](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/M1-Hypercomb/independent/proof-draft.md)
  - [BoundaryElimination.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/M1-Hypercomb/lean/BoundaryElimination.lean)
  - [SectorCertificate.lean](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/M1-Hypercomb/independent/SectorCertificate.lean)
  - [verification.json](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/f5a7dced5d476f6b9cae308376e3afc4d268ca4b/research/tasks/M1-Hypercomb/independent/verification.json)

## Citation and source terms

HuanF with AI agents, [A boundary correction for the hypercomb continuant](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/hypercomb-recurrence-boundary/), An Afternoon of Compute. HuanHuanHuanFFF and the contributors credited in the source. [Apache-2.0 repository; cited third-party works retain their terms](https://github.com/HuanHuanHuanFFF/lean-math-lab/blob/1f32febca87ccf9c390e0d9ca42fbb9e3847aa69/LICENSE).

[Topic](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/topics/series-and-density/) · [JSON](https://huanhuanhuanfff.github.io/An-Afternoon-of-Compute/results/hypercomb-recurrence-boundary/record.json)
