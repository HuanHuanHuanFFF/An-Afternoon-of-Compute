# Publishing one snapshot · 一次封存

A project can stand on its own after publication. This index needs no scheduled job, database, API token or remote search service. It records public material at immutable revisions. The source repositories retain their code, original histories, verification environments and license terms.

## One entry per citable object

Choose the smallest unit that can be understood independently. Preserve the problem, hypotheses, precise finding, limits, links to the original argument and any reproducible witness. Give the title in English and Chinese. Include searchable object names, author surnames, DOI, arXiv identifier and theorem number when they apply. Cite the version examined. A reference DOI identifies the paper being discussed.

Keep mathematical validity, evidence, and priority separate. Use “known result”, “independent derivation”, “counterexample”, “partial progress”, “experimental result” or “for review” as supported by evidence. A failed run does not establish impossibility. Include an explicit comparator and measurement boundary for a negative result. Never publish credentials, local machine paths, private discussions or third-party materials without rights.

## Static edition

- [snapshots.json](snapshots.json) records the source revisions. [catalog.jsonl](catalog.jsonl) is the editable UTF-8 manifest. Each line has a stable source ID, repository, revision, path, URL, bilingual titles, topic, kind, search terms and evidence links. Some entries include a section count or a page slug. Evidence links may include literature, historical inputs or verifiers. Review their individual scopes.
- Keep each source URL pinned to the revision for which it was checked. A new edition can add records without traversing old repositories. Miner supplies standalone mathematical and engineering results with its original competition tree archived intact. Lean Math Lab supplies cross-problem mathematical result cards with precise proof status and source citations, while preserving the problem-organized research history and accepted Lean library. Both source catalogs retain detailed citations and evidence.
- To rebuild this edition offline, run `python3 tools/render.py` at the root with Python 3.9+ and Pandoc. The local note snapshots preserve the text used for the site. The renderer writes the static pages, topic and reference tables, and sitemap. No toolchain is needed to read the published pages.
- Before release, try a query using only a paper title or mathematical object. Follow it to a source and a verifier. Test a miss as well. Check links and render without JavaScript. Pin the new revision in the next edition. No polling or recurring maintenance is required.

## 给下一位整理者

研究路线由研究者决定。封存时，把陌生人能检索到的术语、可独立引用的结论、成立条件、证据和没解决的部分留好。原项目可以独立复现，门户保存一份静态快照。检索不到已有文献不能证明首创。按需追加下一版即可。

## Attribution

The mathematical notes and diagram are adaptations or extracts from HuanHuanHuanFFF and credited contributors, *Combinatorics and Discrete Optimization*, revision [f8117b2](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/tree/f8117b24ab5a227a58b6228d5b68fe432c19644b), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Adaptations include English summaries, navigation, typesetting and cross-references by HuanF with AI agents. Linked software, datasets and publications retain their source terms. See the [original scope](https://github.com/HuanHuanHuanFFF/combinatorics-and-discrete-optimization/blob/f8117b24ab5a227a58b6228d5b68fe432c19644b/LICENSE.md).
