"""Publish the immutable reading edition offline. Requires Python >=3.9 and Pandoc."""
import json,re,subprocess,sys
from hashlib import sha256
from collections import Counter
from html import escape
from pathlib import Path
from urllib.parse import urlsplit,unquote
from xml.etree import ElementTree as ET
from layout import logo,sky

ROOT=Path(__file__).resolve().parents[1];D=ROOT/'docs'
def load(p):return json.loads((ROOT/p).read_text(encoding='utf-8'))
def dump(v):return json.dumps(v,ensure_ascii=False,indent=2)+'\n'
def lines(v):return ''.join(json.dumps(row,ensure_ascii=False,separators=(',',':'))+'\n' for row in v)
def save(p,s):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s.rstrip()+'\n',encoding='utf-8')
cfg=load('snapshots.json');site=cfg['site']; gh=cfg['root']; repo=gh+'An-Afternoon-of-Compute';brand='An Afternoon of Compute'
catalog=[json.loads(l) for l in (ROOT/'catalog.jsonl').read_text(encoding='utf8').splitlines()];rows={r['id']:r for r in catalog}
edition=load('edition.json'); topics=edition['topics'];units=edition['units'];index=edition['index_only']
url=lambda p:site+p
rights={'Miner':('Rights vary by artifact; no repository-wide grant','RIGHTS.md'),'lean-math-lab':('Apache-2.0 repository; cited third-party works retain their terms','LICENSE'),'combinatorics-and-discrete-optimization':('Original research writing: CC BY 4.0; covered code: MIT; external works excluded','LICENSE.md')}
short={'Miner':'Miner','lean-math-lab':'Lean Math Lab','combinatorics-and-discrete-optimization':'Combinatorics and Discrete Optimization'}
def esc(v):return escape(str(v),quote=True)
def link(u,t):return '<a href="'+esc(u)+'">'+esc(t)+'</a>'
def htmlmd(md):
 return subprocess.run(['pandoc','-f','markdown+pipe_tables+tex_math_dollars+tex_math_single_backslash-raw_html','-t','html5','--mathml','--wrap=none'],input=md,encoding='utf8',check=True,capture_output=True).stdout.replace('<table>','<div class="table"><table>').replace('</table>','</table></div>')
def pslug(sl):return 'results/'+sl+'/'
def tslug(sl):return 'topics/'+sl+'/'
for sl in [*topics,*units]:
 assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',sl),sl
def anchor(i):return "source-"+sha256(i.encode()).hexdigest()[:16]
owners={}; coverage=[]
for sl,u in units.items():
 assert u['sources'][0]==u['primary'] and u['topic'] in topics
 for i,ident in enumerate(u['sources']):
  assert ident in rows and ident not in owners,ident
  owners[ident]=(sl,u['topic'],'primary' if not i else 'merged')
for ident,x in index.items():
 assert ident in rows and ident not in owners and x['topic'] in topics
 owners[ident]=(None,x['topic'],'index-only')
assert set(owners)==set(rows) and len(rows)==len(catalog)
for r in catalog:
 sl,t,role=owners[r['id']]; allowed=[cfg['commits'][r['repo']],*cfg.get('historical_commits',{}).get(r['repo'],[])]; assert r['revision'] in allowed and re.fullmatch(r'[0-9a-f]{40}',r['revision']) and r['url']==gh+r['repo']+'/blob/'+r['revision']+'/'+r['path']
 assert not r.get('slug') or sl==r['slug']
 coverage.append(dict(id=r['id'],role=role,topic=t,result=sl,entry=url(pslug(sl))+'#'+anchor(r['id']) if sl else url(tslug(t))+'#'+anchor(r['id']),source=r['url'],**({'reason':index[r['id']]['reason']} if role=='index-only' else {})))
papers=load('reading.json'); units_by_topic={t:[k for k,u in units.items() if u['topic']==t] for t in topics}
def public_paper(p):return {k:v for k,v in p.items() if k!='units'}|{'results':[url(pslug(s)) for s in p['units']]}
def wrap(title,description,body,path='',typ='CollectionPage',extra='',schema=None):
 root='../'*path.count('/') or './'
 data={'@context':'https://schema.org','@type':typ,'name':title,'url':url(path),'description':description,'inLanguage':['en','zh'],'isPartOf':{'@type':'WebSite','name':brand,'url':site},**(schema or {})}
 ld=json.dumps(data,ensure_ascii=False).replace('<','\\u003c')
 return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" type="image/png" sizes="16x16" href="{root}favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="{root}favicon-32.png">
<link rel="icon" type="image/png" sizes="96x96" href="{root}favicon.png">
<link rel="apple-touch-icon" sizes="180x180" href="{root}apple-touch-icon.png">
<title>{esc(title)} · {brand if path else 'HuanF'}</title><meta name="description" content="{esc(description)}"><link rel="canonical" href="{url(path)}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}"><meta property="og:url" content="{url(path)}"><link rel="stylesheet" href="{root}archive.css"><script type="application/ld+json">{ld}</script>{extra}</head>
<body><header><a class="brand" href="{root}">{logo}HuanF / 幻風</a><nav aria-label="Main"><a href="{root}#topics">Questions</a><a href="{root}#catalog">Index · 检索</a><a href="{root}papers/">Papers</a><a href="{root}llms.txt">For agents</a></nav></header><main>{body}</main><footer><span>HuanF &amp; AI agents · Research archive</span><nav><a href="{repo}/blob/main/ARCHIVING.md">Sources &amp; reuse</a><a href="{root}index.jsonl">Result index</a><a href="{root}sitemap.xml">Sitemap</a><a href="{repo}">GitHub ↗</a></nav></footer></body></html>'''
def hsource(r):
 return f'<p>{link(r["url"],r["title"])} · <span lang="zh">{esc(r["zh"])}</span><br><small>{esc(r["kind"])} · {esc(short[r["repo"]])} @ {r["revision"][:12]}</small></p>'
def targets(r):
 return r.get('evidence',[])
def evidence_label(v):
 p=urlsplit(v); name=unquote(p.path.rstrip('/').split('/')[-1])
 return name if p.netloc=='github.com' else (p.netloc+' / '+name)
def detailsource(r):
 links=' · '.join(link(v,evidence_label(v)) for v in targets(r))
 return '<li>'+hsource(r)+(f'<p class="evidence">{links}</p>' if links else '')+'</li>'
def revscope(r):
 n,path=rights[r['repo']];return {'project':r['repo'],'credit':'HuanHuanHuanFFF and the contributors credited in the source','terms':n,'rights':gh+r['repo']+'/blob/'+r['revision']+'/'+path}
def source_payload(r):return {'id':r['id'],'title':r['title'],'zh':r['zh'],'status':r['kind'],'url':r['url'],'revision':r['revision'],'evidence':targets(r)}
def paper_links(sl):return [p for p in papers if sl in p['units']]
def tr(sl):return topics[units[sl]['topic']]
def related(sl):
 u=units[sl]; peers=[x for x in units_by_topic[u['topic']] if x!=sl]; return peers[:5]
allpaths=['','papers/']+[tslug(t) for t in topics]+[pslug(sl) for sl in units]
compact=[]
for sl,u in units.items():
 members=[rows[k] for k in u['sources']]; primary=members[0]; path=pslug(sl);t=u['topic']; title=u['title'];mdpath=path+'read.md';jsonpath=path+'record.json'; canon=url(path)
 reps={'html':canon,'markdown':url(mdpath),'json':url(jsonpath)}
 links=paper_links(sl); adj=related(sl); provenance=[revscope(primary)]
 source=ROOT/'notes'/(sl+'.md')
 note=source.read_text() if source.exists() else ''
 if note:
  note=re.sub(r'^# [^\n]+\n','',note,count=1).replace('../docs/poset.svg',url('poset.svg'))
 note=note.strip()
 authors=u.get('citation_authors',[])
 byline=' & '.join(authors) or 'HuanF with AI agents'
 if u.get('citation_pdf'):
  data=(D/path/'paper.pdf').read_bytes()
  if sha256(data).hexdigest()!=u['pdf_sha256']:
   raise ValueError('PDF differs from the pinned edition: '+sl)
  reps['pdf']=canon+'paper.pdf'
 unit=dict(id=sl,topic=t,topic_url=url(tslug(t)),title=title,title_zh=u['zh'],question=u['question'],answer=u['answer'],summary_zh=u['summary_zh'],status=primary['kind'],scope=u['scope'],verification=u['check'],representations=reps,citation={'site':brand,'canonical':canon,'editor':byline},attribution=provenance,sources=[source_payload(r) for r in members],related=[url(pslug(x)) for x in adj],papers=[public_paper(p) for p in links])
 if authors:unit['citation']['authors']=authors
 if 'pdf' in reps:unit['citation']['source_pdf']=u['citation_pdf']
 if note:unit['note_markdown']=note
 if 'reading_notes' in u:unit['source_annotations']=u['reading_notes']
 save(D/jsonpath,dump(unit))
 # Markdown and JSON describe the same object; all links in portable Markdown are absolute.
 md=['# '+title,'',u['zh'],'','**Question.** '+u['question'],'','**Answer.** '+u['answer'],'',u['summary_zh'],'','**Evidence status (lead source):** '+primary['kind']+'. Companion claims retain their individual status.','','**Scope and limits.** '+u['scope'],'','**Check.** '+u['check'],'']
 if 'pdf' in reps:md+=['[Full paper (PDF)]('+reps['pdf']+')','']
 if note:md+=['---','',note,'']
 if links:md+=['## Literature','']+[f'- [{p["title"]}]({p["url"]}) · {p["relation"]}' for p in links]+['']
 md+=['## Fixed sources and checks','']
 for r in members:
  md+=[f'- [{r["title"]}]({r["url"]}) · {r["zh"]} · {r["kind"]}. '+u.get('reading_notes',{}).get(r['id'],'')]
  md+=[f'  - [{evidence_label(v)}]({v})' for v in targets(r)]
 md+=['','## Citation and source terms','',f'{byline}, [{title}]({canon}), {brand}. '+provenance[0]['credit']+'. '+f'[{provenance[0]["terms"]}]({provenance[0]["rights"]}).','',f'[Topic]({url(tslug(t))}) · [JSON]({url(jsonpath)})']
 save(D/mdpath,'\n'.join(line.rstrip() for line in '\n'.join(md).splitlines()))
 # Retain full existing papers/notes, not just their summaries.
 credit=provenance[0]
 trail=''
 for r in members:
  trail+=f'<li id="{anchor(r['id'])}">{hsource(r)}'
  if r['id'] in u.get('reading_notes',{}):trail+='<p>'+esc(u['reading_notes'][r['id']])+'</p>'
  vv=targets(r)
  if vv:trail+='<details><summary>Evidence · '+str(len(vv))+'</summary><ul>'+''.join('<li>'+link(v,evidence_label(v))+'</li>' for v in vv)+'</ul></details>'
  trail+='</li>'
 lit=''
 if links:lit='<h2>Literature · 文献关系</h2><ul>'+''.join('<li>'+link(p['url'],p['title'])+' · '+esc(p['relation'])+'</li>' for p in links)+'</ul>'
 more=' · '.join(link('../../'+pslug(k),units[k]['title']) for k in adj)
 overview=f'<p class="kicker">{link("../../"+tslug(t),topics[t]["question"])} / {esc(primary["kind"])}</p><h1>{esc(title)}</h1><p class="zh" lang="zh">{esc(u["zh"])}</p><div class="lead"><p><strong>{esc(u["question"])}</strong></p><p>{esc(u["answer"])}</p><p lang="zh">{esc(u["summary_zh"])}</p></div><p><strong>Scope.</strong> {esc(u["scope"])}</p><p><strong>How to check.</strong> {esc(u["check"])}</p>'
 pdf_link=link(reps['pdf'],'Full paper (PDF)')+' · ' if 'pdf' in reps else ''
 body=f'<article class="article">{overview}<p class="formats">{pdf_link}{link("read.md","Markdown")} · {link("record.json","JSON")} · {link("#source","Pinned evidence ↓")}</p>{htmlmd(note) if note else ""}{lit}<h2 id="source">Fixed sources &amp; evidence</h2><p>Lead record first. Each companion retains its own status and assumptions.</p><ol class="sources">{trail}</ol><aside class="cite"><strong>Cite this reading unit</strong><p>{esc(byline)}, <em>{esc(title)}</em>, {brand}. {link(canon,"Canonical URL")}. Sources: {esc(credit["credit"])}. {link(credit["rights"],credit["terms"])}. This edition organizes findings; it does not independently certify every proof.</p></aside><p>{link("../../"+tslug(t),"← Explore this question")}'+(' · '+more if more else '')+'</p></article>'
 alternates=f'<link rel="alternate" type="text/markdown" href="{url(mdpath)}"><link rel="alternate" type="application/json" href="{url(jsonpath)}">'
 author_data={'author':{'@type':'Person','name':'HuanF'}}
 if authors:
  author_data={'author':[{'name':name} for name in authors],'creditText':byline}
  alternates+=f'<meta name="citation_title" content="{esc(u["citation_title"])}">'
  alternates+=''.join(f'<meta name="citation_author" content="{esc(name)}">' for name in authors)
  alternates+=f'<meta name="citation_publication_date" content="{esc(u["citation_date"])}">'
 if 'pdf' in reps:
  alternates+=f'<meta name="citation_pdf_url" content="{esc(reps["pdf"])}">'
  author_data['encoding']={'@type':'MediaObject','encodingFormat':'application/pdf','contentUrl':reps['pdf']}
 save(D/path/'index.html',wrap(title,u.get('description',u['answer']+' '+u['summary_zh']),body,path,'Article',alternates,{**author_data,'about':topics[t]['question'],'citation':[r['url'] for r in members]+[p['url'] for p in links],**({'dateModified':u['updated']} if 'updated' in u else {})}))
 compact.append(dict(id=sl,topic=t,title=title,zh=u['zh'],status=primary['kind'],summary=u['answer'],md=mdpath,json=jsonpath))
 if authors:compact[-1]['authors']=authors
 if 'pdf' in reps:compact[-1]['pdf']=path+'paper.pdf'
save(D/'index.jsonl',lines(compact));save(D/'coverage.jsonl',lines(coverage));save(D/'catalog.jsonl',(ROOT/'catalog.jsonl').read_text())
save(D/'llms.txt',f'''# {brand}

{len(compact)} reading units (including the evidence guide); {len(topics)} question hubs; {len(catalog)} pinned source records. English and Chinese. Public reading requires no JavaScript, login, API, or full repository download.

1. Fetch {url("index.jsonl")}. Each line names a question-oriented unit: stable id, topic, title, zh, lead-source status, summary, md and json. Resolve relative paths against {site}.
2. Fetch just the matching Markdown for reading or JSON for its stated scope, verification instructions, related units, literature, authorship and source records. Each linked record keeps its own proof status. Revisions name the editions inspected, not a new proof check.
3. Follow the pinned original or verifier for the actual argument. For all original record IDs, {url("coverage.jsonl")} gives each primary, merged or index-only assignment; {url("catalog.jsonl")} preserves the complete upstream index.

If your reader cannot open github.io, fetch the same small index from {repo.replace("github.com","raw.githubusercontent.com")}/main/docs/index.jsonl. Resolve each relative md or json path against {repo.replace("github.com","raw.githubusercontent.com")}/main/docs/ instead. The topic, paper and coverage files use the same names there. For a reproducible citation, replace main with the portal commit SHA you inspected; source links inside each record are already fixed to their own revisions.

Topic headings: {url("topics.json")}. Literature: {url("papers/")} and {url("papers.json")}. Readable HTML: {site}. Snapshot and reuse: {repo}/blob/main/ARCHIVING.md
''')
def unit_card(s,pre):
 u=units[s];return f'<a class="card" href="{pre+pslug(s)}"><span class="kicker">{esc(rows[u["primary"]]["kind"])} ↗</span><h3>{esc(u["title"])}</h3><p>{esc(u["answer"])}</p><p class="zh" lang="zh">{esc(u["summary_zh"])}</p></a>'
def footer_papers(pre,ps):
 return ''.join(f'<li>{link(p["url"],p["title"])} · {esc(p["authors"])}. {esc(p["relation"])} '+esc(' · '.join(p['identifiers']))+'<br>'+ ' · '.join(link(pre+pslug(s),units[s]['title']) for s in p['units'])+'</li>' for p in ps)
for t,topic in topics.items():
 us=units_by_topic[t]; only=[k for k,v in index.items() if v['topic']==t]
 b='<article class="article"><p class="kicker">Question atlas / '+link('../../#topics','All questions')+'</p><h1>'+esc(topic['question'])+'</h1><p class="zh" lang="zh">'+esc(topic['zh'])+'</p><p>'+esc(topic['orientation'])+'</p><h2>Research paths</h2>'
 for sl in us:
  u=units[sl];b+='<section class="entry"><h3>'+link('../../'+pslug(sl),u['title'])+'</h3><p>'+esc(u['answer'])+'</p><p class="zh" lang="zh">'+esc(u['summary_zh'])+'</p><small>'+esc(rows[u['primary']]['kind'])+'</small></section>'
 if only:b+='<h2>Definitions and supporting indexes</h2>'+''.join('<section id="'+anchor(k)+'">'+hsource(rows[k])+'<p>'+esc(index[k]['reason'])+'</p></section>' for k in only)
 rel=[p for p in papers if any(s in us for s in p['units'])]
 if rel:b+='<h2>Literature relationships</h2><ul>'+footer_papers('../../',rel)+'</ul>'
 b+='</article>';save(D/tslug(t)/'index.html',wrap(topic['question'],topic['orientation'],b,tslug(t)))
save(D/'topics.json',dump({t:{**v,'url':url(tslug(t)),'results':units_by_topic[t]} for t,v in topics.items()}))
save(D/'papers.json',dump([public_paper(p) for p in papers]))
refs={}
for r in catalog:
 for v in targets(r):
  if not v.startswith((gh,'https://codeforces.com/')):refs.setdefault(v,[]).append(r)
b='<article class="article"><p class="kicker">Bibliography / 论文反查</p><h1>Papers and the claims they support</h1><p>A counterexample, a dependency and a related result are not the same citation. Start with the relationship, then check the paper and the archived evidence.</p><ul>'+footer_papers('../',papers)+'</ul><h2>Other references as cited</h2><p>Inclusion records a citation, not endorsement or a claim of novelty. Links retain the edition or anchor supplied by the source.</p><ul>'
for v,rs in sorted(refs.items()):
 dest={owners[r['id']][0] for r in rs if owners[r['id']][0]};b+='<li>'+link(v,unquote(v).removeprefix('https://'))+' → '+' · '.join(link('../'+pslug(s),units[s]['title']) for s in sorted(dest))+'</li>'
b+='</ul></article>';save(D/'papers/index.html',wrap('Papers, counterexamples and dependencies','Find the theorem, paper or preprint, its relationship to the archived result, and the pinned source. 从论文反查结论。',b,'papers/'))
body=f'''<section class="hero"><div><div class="kicker">Open research archive &nbsp; / &nbsp; 05</div><h1>An Afternoon<br>of Compute</h1>
<p>May these findings save you an afternoon of computation before finding them costs more than proving them again.</p><p class="zh" lang="zh">希望这些成果能在你检索到的成本超过重新证明它的成本之前，为你节省一个下午的算力。</p></div>{sky}</section>
<section class="spot"><div><div class="kicker">Counterexample / Poset polytopes</div><h2>{link(pslug("poset-facet-gap"),"Eight elements. Four missed chains.")}</h2><p>Bhandari et al., Theorem 10: an eight-element example has facet gap 2 where the proposed upper bound gives 1. The follow-up proves eight vertices and seven covers are the smallest possible, with new bounds on the defect.</p>{link(pslug("poset-facet-gap"),"Read the research note · 查看反例与证明 →")}</div><a href="{pslug("poset-facet-gap")}"><img src="poset.svg" width="660" height="300" style="height:auto" alt="Hasse diagram of the eight-element counterexample"></a></section>
<section id="topics"><div class="bar"><h2>Start with a question</h2><span>问题地图 / {len(topics)} themes</span></div>
<div class="cards">'''+''.join(f'<a class="card" href="{tslug(t)}"><small>{esc(t.replace("-"," "))}</small><h3>{esc(x["question"])}</h3><p lang="zh">{esc(x["zh"])}</p></a>' for t,x in topics.items())+'</div></section>'
body+='<section id="notes"><div class="bar"><h2>Three ways in</h2><span>One result from each collection</span></div><div class="cards">'+''.join(unit_card(s,'') for s in ('scalarization','lz77-token-count-encoded-size','maximal-strong-sidon-set-513'))+'</div></section>'
options=''.join(f'<option value="{esc(t)}">{esc(t.replace("-"," ").title())}</option>' for t in topics)
body+=f'''<section id="catalog"><div class="bar"><h2>Research index</h2>{link("llms.txt","For agents: read the small index first →")}</div><p>Search a natural question, mathematical object, paper or measurement. Results link to scope, fixed evidence and limits. The two source-only entries are definitions or proof indexes.</p><div class="filters"><input id="q" type="search" aria-label="Search the archive" placeholder="fewer LZ77 tokens larger compressed size…"><select id="field" aria-label="Filter topic"><option value="">All topics · 全部主题</option>{options}</select></div>
<div class="quiet" id="count" role="status">{len(units)+len(index)} entries / {len(catalog)} source records</div><noscript>All entries and topic links are visible without JavaScript. Use Find in page.</noscript><ul class="records">'''
for sl,u in units.items():
 rs=[rows[k] for k in u['sources']];fields=[u['question'],u['answer'],u['scope'],u['summary_zh'],*u.get('reading_notes',{}).values()]
 for r in rs:fields += [r['title'],r['zh'],r['terms'],r['field']]
 for ppr in paper_links(sl):fields+=[ppr['title'],ppr['authors'],*ppr['identifiers']]
 body+=f'<li data-field="{u["topic"]}" data-search="{esc(" ".join(fields))}"><small>{esc(u["topic"].replace("-"," "))}</small><a href="{pslug(sl)}">{esc(u["title"])}<span class="sub" lang="zh">{esc(u["zh"])}</span></a><span class="num">{len(rs)} source'+('s' if len(rs)!=1 else '')+'</span></li>'
for k,x in index.items():
 rr=rows[k];body+=f'<li data-field="{x["topic"]}" data-search="{esc(rr["terms"])}"><small>Index only</small><a href="{esc(rr["url"])}">{esc(rr["title"])}<span class="sub">{esc(rr["zh"])}</span></a><span class="num">Source</span></li>'
body+='</ul></section>';save(D/'index.html',wrap(brand,'Questions, counterexamples and engineering evidence in combinatorics, number theory, exact arithmetic and compression. Browse by problem; verify at the pinned sources.',body,extra='<script defer src="search.js"></script>'))
ns='http://www.sitemaps.org/schemas/sitemap/0.9'
smap=ET.Element('urlset',{'xmlns':ns})
for path in allpaths:
 row=ET.SubElement(smap,'url');ET.SubElement(row,'loc').text=url(path)
 sl=path.removeprefix('results/').rstrip('/')
 if path.startswith('results/') and units[sl].get('updated'):ET.SubElement(row,'lastmod').text=units[sl]['updated']
 elif path in edition.get('updated_pages',{}):ET.SubElement(row,'lastmod').text=edition['updated_pages'][path]
ET.indent(smap,space='  ');save(D/'sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n'+ET.tostring(smap,encoding='unicode'))
save(ROOT/'topics.md','# Topics · 问题导览\n\n'+ '\n\n'.join(f'## [{x["question"]}]({url(tslug(t))})\n\n{x["zh"]}\n\n'+ '\n'.join(f'- [{units[sl]["title"]}]({url(pslug(sl))}) · {units[sl]["zh"]}' for sl in units_by_topic[t]) for t,x in topics.items()))
save(ROOT/'references.md','# Papers and evidence · 文献与证据\n\n'+f'[Complete bibliography and reverse map]({url("papers/")}) · [Structured relations]({url("papers.json")})\n\n'+'\n\n'.join(f'- [{p["title"]}]({p["url"]}), {p["authors"]}. {p["relation"]}' for p in papers))
print(f'{len(catalog)} source records; {len(units)} reading units; {len(topics)} topics; {len(allpaths)} canonical pages; roles: {dict(Counter(c["role"] for c in coverage))}')
