"""Zero-network edition and HTML integrity checks; --sources CF MINER LEAN adds Git evidence checks."""
import argparse,collections,hashlib,json,re,subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin,urlsplit,unquote
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parents[1]; doc=root/'docs'
read=lambda p:json.loads(p.read_text(encoding='utf8'))
jl=lambda p:[json.loads(s) for s in p.read_text(encoding='utf8').splitlines() if s.strip()]
cfg=read(root/'snapshots.json');site=cfg['site']; pages={}
class HTML(HTMLParser):
 def __init__(self):super().__init__();self.hrefs=[];self.ids=[];self.canonical=[];self.ld=[];self.parsing=False;self.desc=[];self.h1=0;self.citation=collections.defaultdict(list)
 def handle_starttag(self,t,a):
  a=dict(a)
  if t=='h1':self.h1+=1
  if t=='meta' and a.get('name','').startswith('citation_'):self.citation[a['name']].append(a['content'])
  if a.get('id'):self.ids.append(a['id'])
  if t in ('a','link') and 'href'in a:self.hrefs.append(a['href'])
  if t in ('script','img') and 'src'in a:self.hrefs.append(a['src'])
  if t=='link' and a.get('rel')=='canonical':self.canonical.append(a['href'])
  if t=='meta' and a.get('name')=='description':self.desc.append(a.get('content'))
  if t=='script' and a.get('type')=='application/ld+json':self.parsing=True
 def handle_endtag(self,t):
  if t=='script':self.parsing=False
 def handle_data(self,s):
  if self.parsing:self.ld.append(json.loads(s))
for p in sorted(doc.rglob('index.html')):
 u=site+(p.parent.relative_to(doc).as_posix()+'/').removeprefix('./');h=HTML();h.feed(p.read_text());pages[u]=(p,h)
 assert h.canonical==[u] and h.h1==1 and len(h.ld)==len(h.desc)==1 and all(h.desc),(p,h.h1)
 assert h.ld[0]['url']==u and len(h.ids)==len(set(h.ids)),p
smap={n.text for n in ET.parse(doc/'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
assert smap==set(pages)
edges=collections.defaultdict(set); ex=set()
for u,(p,h) in pages.items():
 for href in h.hrefs:
  full=urljoin(u,href);path,_,frag=full.partition('#'); path=path.split('?')[0]
  if not path.startswith(site):ex.add(path);continue
  target=doc/unquote(path[len(site):]); resolved=path
  if target.is_dir():target=target/'index.html';resolved=path.rstrip('/')+'/'
  if target.name=='index.html' and resolved.endswith('/index.html'):resolved=resolved[:-len('index.html')]
  assert target.is_file(),(p,href)
  if resolved in pages:
   edges[u].add(resolved);assert not frag or unquote(frag) in pages[resolved][1].ids,(p,href)
seen={site};todo=[site]
while todo:
 for v in edges[todo.pop()]-seen:seen.add(v);todo.append(v)
assert seen==smap
records=jl(root/'catalog.jsonl'); coverage=jl(doc/'coverage.jsonl'); compact=jl(doc/'index.jsonl')
guide=(doc/'llms.txt').read_text()
raw_base=cfg['root'].replace('github.com','raw.githubusercontent.com')+'An-Afternoon-of-Compute/main/docs/'
assert raw_base+'index.jsonl' in guide and site+'index.jsonl' in guide
assert (root/'catalog.jsonl').read_bytes()==(doc/'catalog.jsonl').read_bytes()
assert {r['id'] for r in coverage}=={r['id'] for r in records} and len(coverage)==len(records)==len({r['id'] for r in coverage})
for c in coverage:
 page,anchor=c['entry'].split('#');assert anchor in pages[page][1].ids
for r in compact:
 j=read(doc/r['json']);md=(doc/r['md']).read_text();page,h=pages[j['representations']['html']]
 assert j['id']==r['id'] and r['summary']==j['answer'] and j['answer'] in md and j['scope'] in md and j['verification'] in md
 assert j['status']==r['status'] and j['sources'] and j['sources'][0]['status']==j['status']
 if 'pdf' in r:
  pdf=site+r['pdf']
  assert pdf==j['representations']['pdf']==j['representations']['html']+'paper.pdf'
  assert pdf in md and pdf in h.hrefs and h.citation['citation_pdf_url']==[pdf]
  assert r['authors']==j['citation']['authors']==h.citation['citation_author']==[v['name'] for v in h.ld[0]['author']]
  assert ' & '.join(r['authors']) in md and j['citation']['source_pdf'] in md
 for s in j['sources']:assert s['url'] in md and s['url'] in h.hrefs and all(v in md and v in h.hrefs for v in s['evidence'])
 for k,v in j.get('source_annotations',{}).items():assert v in md and k in {s['id'] for s in j['sources']}
assert set(r['id'] for r in compact)==set(read(root/'edition.json')['units'])
for fn in ['googlef5b3d2f3a3d8076f.html','BingSiteAuth.xml','.nojekyll','poset.svg']:assert (doc/fn).is_file()
ap=argparse.ArgumentParser();ap.add_argument('--sources',nargs=3,metavar=('CF','MINER','LEAN'));a=ap.parse_args()
if a.sources:
 repos=dict(zip(['combinatorics-and-discrete-optimization','Miner','lean-math-lab'],a.sources))
 urls={v for r in records for v in [r['url'],*r['evidence']]}|ex
 checked=collections.Counter();other=set()
 for u in urls:
  m=re.match(r'https://github\.com/HuanHuanHuanFFF/([^/]+)/(blob|tree)/([0-9a-f]{40})/(.+)',u)
  if not m or m[1] not in repos:other.add(u);continue
  raw=unquote(m[4].split('#')[0].rstrip('/'));proc=subprocess.run(['git','-C',str(Path(repos[m[1]]).resolve()),'cat-file','-t',m[3]+':'+raw],capture_output=True,text=True)
  assert proc.returncode==0,(u,proc.stderr);checked[m[1]]+=1
 print('Verified unique pinned source object URLs (including links in long notes):',dict(checked),'Other URLs not Git objects:',len(other))
print('Integrity OK:',len(records),'source records;',len(compact),'reading units;',len(pages),'reachable canonical pages.')
