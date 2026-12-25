"""Build the public research snapshot locally. Only Python and Pandoc are required."""
import json
import re
import subprocess
from pathlib import Path
from itertools import groupby
from html import escape as esc
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs"
cfg = json.loads((ROOT/"snapshots.json").read_text(encoding="utf8"))
rows = [json.loads(line) for line in (ROOT/"catalog.jsonl").read_text(encoding="utf8").splitlines()]
assert len({x['id'] for x in rows}) == len(rows)
for x in rows:
    assert re.fullmatch('[0-9a-f]{40}', x['revision'])
    assert x['url'].startswith(cfg['root']+x['repo']+'/blob/'+x['revision']+'/')
    assert not x.get('slug') or re.fullmatch('[a-z0-9-]+', x['slug'])
notes = {x['slug']:x for x in rows if x.get('slug')}
site = cfg['site']
base = cfg['root']+'An-Afternoon-of-Compute'
raw = base+'/blob/main/'
short = {'Miner':'Miner', 'lean-math-lab':'Lean', 'combinatorics-and-discrete-optimization':'C & DO'}
label = {k:k.replace('-', ' ').title() for k in short}
label['combinatorics-and-discrete-optimization'] = 'Combinatorics and Discrete Optimization'
subtitle = {
 'poset-facet-gap':('Four chains miss the antichain','An eight-element graded poset has facet gap 2. The upper bound in Theorem 10 of Bhandari et al. (2025) gives 1.'),
 'local-projections':('What 63 bits cannot tell you','Every 63-bit pattern occurs, but a path between the two endpoints needs a jump of 125 bits.'),
 'synchronized-moves':('From local choices to a path','A sharp bound on Hamming jumps for a concave score over additive coordinates.'),
 'analog-category-c120':('Three thresholds for C₁₂₀','Why the source space matters for equivariant maps. A proposed calculation of acat(C₁₂₀) for independent review.'),
 'scalarization':('The limits of weighted sums','A model-specific optimum is missed even if every tied linear winner is retained.'),
 'invariant-planes':('Which planes lift?','Of 803 invariant planes over the binary field, seven lift to modulus 4 and five to modulus 8 for one matrix pair.'),
 'binary64':('Different values, identical bits','An exact rational witness for a binary64 rounding collision.'),
 'monotone-calibration':('Can a leaderboard be calibrated?','One pair among 21 implementations rules out every common monotone ranking rule on six local scores.'),
 'review':('What the evidence covers','A guide to the literature, reproducible checks, assumptions and questions that remain open.')}
brand='An Afternoon of Compute'
logo='<svg aria-hidden="true" viewBox="0 0 38 32"><path fill="#b84f20" d="M3 19a16 16 0 0 1 32 0"/><path d="M0 23h38M5 27h28M12 31h14" stroke="#153332" stroke-width="2"/></svg>'
sky="""<svg class="sky" viewBox="0 0 440 310" role="img" aria-label="An amber sun over a family of mathematical curves">
<defs><clipPath id="sky-window"><rect x="8" y="5" width="424" height="293" rx="7"/></clipPath></defs>
<g clip-path="url(#sky-window)"><g stroke="#dbd9cd" stroke-width=".8">"""
for i in range(15):
    sky += f'<path d="M{10+30*i} 5v295M8 {7+i*30}h424"/>'
sky+='</g><circle cx="286" cy="123" r="95" fill="#f3ac4e"/><circle cx="286" cy="123" r="110" stroke="#b75620" stroke-dasharray="2 6" fill="none"/>'
for i in range(19):
    sky+=f'<path d="M-2 {180+5*i} C126 {4+i*12} 186 {257-i*4} 299 {153+5*i} S445 {123+7*i} 460 {109+8*i} V315H-2Z" fill="#f8f6ef" stroke="#146358" stroke-width="1.45"/>'
sky+='</g></svg>'

def save(p,s):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(s.strip()+'\n',encoding='utf8')

def page(title,desc,body,path='',extra=''):
    pre='../../' if path else ''
    home=pre+'index.html'
    data=json.dumps({'@context':'https://schema.org','@type':'Article' if path else 'CollectionPage',
        'name':title,'url':site+path,'description':desc,'inLanguage':['en','zh'],
        'author':{'@type':'Person','name':'HuanF','url':cfg['root'].rstrip('/')}},
        ensure_ascii=False).replace('</','<\\/')
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · HuanF</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{site+path}"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{site+path}">
<script type="application/ld+json">{data}</script>
<link rel="stylesheet" href="{pre}archive.css">{extra}</head><body>
<header><a class="brand" href="{home}">{logo}HuanF / 幻風</a>
<nav aria-label="Main"><a href="{home}#notes">Notes</a><a href="{home}#catalog">Index · 检索</a>
<a href="{raw}references.md">References</a><a href="{base}">GitHub ↗</a></nav></header>
<main>{body}</main>
<footer><span>HuanF &amp; AI agents · 26 Dec 2026</span><nav><a href="{raw}ARCHIVING.md">Sources &amp; reuse</a>
<a href="{raw}catalog.jsonl">JSONL ↗</a><a href="{home}#catalog">All records ↑</a></nav></footer>
</body></html>"""

def result(slug):
    return 'results/'+slug+'/'

for slug,r in notes.items():
    note=(ROOT/'notes'/(slug+'.md')).read_text(encoding='utf8')
    note=note.replace('../docs/poset.svg','../../poset.svg')
    html=subprocess.run(['pandoc','-f','gfm','-t','html5','--wrap=none'],input=note,encoding='utf8',capture_output=True,check=True).stdout
    html=html.replace('<table>','<div class="table"><table>').replace('</table>','</table></div>')
    rev=r['revision']
    pdf=''
    meta=''
    if slug=='poset-facet-gap':
        pdfurl=r['url'].removesuffix('.md')+'.pdf'
        pdf=f' · <a href="{pdfurl}">Two-page PDF</a>'
        meta=f'<meta name="citation_title" content="{esc(r["title"])}"><meta name="citation_author" content="HuanF"><meta name="citation_publication_date" content="2026/12/24"><meta name="citation_pdf_url" content="{pdfurl.replace("github.com/","raw.githubusercontent.com/").replace("/blob/","/")}">'
    body=f"""<article class="article">
<div class="kicker">{esc(r['field'])} &nbsp; / &nbsp; {esc(r['kind'])}</div>
{html}
<aside class="cite"><strong>Source &amp; citation · 引用</strong>
<p>HuanF with AI agents, <em>{esc(r['title'])}</em>. {brand}, 24 December 2026.
Adapted from <a href="{r['url']}">{esc(r['path'])}</a> at {rev[:12]}{pdf}. Original research text by HuanHuanHuanFFF and credited contributors, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p></aside>
<p><a href="../../index.html#catalog">← Browse the research index</a></p></article>"""
    path=result(slug)
    save(DOC/path/'index.html',page(r['title'],subtitle[slug][1]+' '+r['zh'],body,path,meta))
ordered=sorted(rows,key=lambda r:(r['field'],r['title']))
cards=[]
for slug in subtitle:
    if slug=='poset-facet-gap':
        continue
    r=notes[slug]
    t,d=subtitle[slug]
    cards.append(f"""<a class="card" href="{result(slug)}"><span class="kicker">{esc(r['kind'])} ↗</span>
<h3>{esc(t)}</h3><p>{esc(d)}</p><p class="zh" lang="zh">{esc(r['zh'])}</p></a>""")
options=''.join('<option>'+esc(f)+'</option>' for f in sorted({r['field'] for r in rows}))
lis=[]
for r in sorted(rows,key=lambda r:(not r.get('slug'),r['field'],r['title'])):
    target=result(r['slug']) if r.get('slug') else r['url']
    terms=' '.join([r['repo'],r['kind'],r['path'],r['terms'],*[u for u in r['evidence'] if not u.startswith(cfg['root'])]])
    lis.append(f"""<li data-field="{esc(r['field'])}" data-search="{esc(terms)}"><small>{esc(r['field'])}</small>
<a href="{esc(target)}">{esc(r['title'])}<span class="sub" lang="zh">{esc(r['zh'])}</span></a>
<span class="num">{esc(short.get(r['repo'],r['repo']))}</span></li>""")
feature=result('poset-facet-gap')
body=f"""<section class="hero"><div><div class="kicker">Open research archive &nbsp; / &nbsp; 03</div>
<h1>An Afternoon<br>of Compute</h1>
<p>May these findings save you an afternoon of computation before finding them costs more than proving them again.</p>
<p class="zh" lang="zh">希望这些成果能在你检索到的成本超过重新证明它的成本之前，为你节省一个下午的算力。</p></div>{sky}</section>
<section class="spot"><div><div class="kicker">Counterexample &nbsp; / &nbsp; Poset polytopes</div>
<h2><a href="{feature}">Eight elements. Four missed chains.</a></h2>
<p>In Theorem 10 of Bhandari et al. (2025), the proposed upper bound gives 1. The actual facet gap is 2.</p>
<a href="{feature}">Read the proof · 查看反例 →</a></div>
<a href="{feature}"><img src="poset.svg" width="660" height="300" style="height:auto" alt="Hasse diagram with a maximum antichain in teal and a missed chain dashed in orange"></a></section>
<div class="bar" id="notes"><h2>Research notes</h2><span class="quiet">精选研究 · 24 December 2026</span></div>
<section class="cards" aria-label="Selected notes">{''.join(cards)}</section>
<section id="catalog"><div class="bar"><h2>Research index</h2><a href="{raw}catalog.jsonl">Machine-readable index ↗</a></div>
<p class="zh" lang="zh">按数学对象、论文、验证程序或实验问题查找。每篇短文附带原始版本和证据。</p>
<div class="filters"><input id="q" type="search" aria-label="Search records" placeholder="Try Bhandari, 2405.17646, Lean 4, 浮点数…">
<select id="field" aria-label="Filter by topic"><option value="">All topics · 全部领域</option>{options}</select></div>
<div class="quiet" id="count" role="status">{len(rows)} records · 条目</div>
<noscript>All records are listed below. Use your browser’s Find command.</noscript>
<ul class="records">{''.join(lis)}</ul></section>"""
save(DOC/'index.html',page(brand,'Open mathematical and engineering research by HuanF and AI agents. Counterexamples, proofs, Lean 4 formalizations and reproducible experiments. 幻風的开放研究档案。',body,extra='<script defer src="search.js"></script>'))
save(DOC/'sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(f'<url><loc>{site+p}</loc></url>' for p in ['']+[result(s) for s in notes])+'\n</urlset>')
out=['# Topic index · 跨仓库主题目录','',f'{len(rows)} revision-pinned entries. [Search on the site]({site}#catalog) · [Evidence and citations](references.md) · [JSONL](catalog.jsonl)']
for field,items in groupby(ordered,key=lambda x:x['field']):
    out+=['','## '+field,'']
    for r in items:
        out.append(f"- [{r['title']}]({r['url']}) · {r['zh']} · {r['kind']}")
save(ROOT/'topics.md','\n'.join(out))
refs={}
for r in ordered:
    for u in r['evidence']:
        if u.startswith('https://') and not u.startswith((cfg['root'],'https://codeforces.com/')):
            refs.setdefault(u,{})[r['title']]=r['url']
lines=['# References · 从论文反查研究条目','',
       '## Key references','',
       '- [Bhandari, Cunningham, Morrell, Oh & Smith, Gap Between the Number of Facets of the Two Poset Polytopes (2025), Theorem 10](https://doi.org/10.1007/s00026-025-00776-9) · [arXiv:2405.17646](https://arxiv.org/abs/2405.17646) · [Counterexample to the upper bound](notes/poset-facet-gap.md)',
       '- [Stanley, Two poset polytopes (1986)](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf) · [Counting facets](notes/poset-facet-gap.md)',
       '- [Fourier, On facet gaps of order and chain polytopes (2026)](https://arxiv.org/abs/2608.19989) · [Relationship to the counterexample](notes/review.md)',
       '- [Knudsen & Weinberger, On the analog category of finite groups (2026)](https://doi.org/10.2140/agt.2026.26.1585) · [arXiv:2411.14958](https://arxiv.org/abs/2411.14958) · [C120 thresholds](notes/analog-category-c120.md)',
       '', '## External references found in the indexed notes','',
       'Links preserve the cited versions and page anchors. A mention indicates a reference in the linked note. It does not imply a correction or endorsement. DOIs belong to the cited authors.','']
for url,items in sorted(refs.items()):
    lines.append('- ['+unquote(url).removeprefix('https://')+']('+url+') → '+' · '.join(f'[{s}]({u})' for s,u in items.items()))
save(ROOT/'references.md','\n'.join(lines))
print(len(rows),'entries,',len(notes),'notes,',len(refs),'external reference links')
