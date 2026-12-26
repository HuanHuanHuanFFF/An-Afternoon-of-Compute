"""Presentation fragments for the static reading edition."""
from math import pi, cos, sin

def masthead(root):
    links = ''.join(f'<a href="{root}{path}">{text}</a>' for path, text in (
        ('#catalog','Index'), ('#topics','Topics'), ('papers/','Papers'), ('llms.txt','For agents')))
    return f'''<header><div class="rail">
<a class="brand" href="{root}" aria-label="HuanF · An Afternoon of Compute">HuanF <span>│</span> 幻風</a>
<nav aria-label="Main">{links}</nav>
<a class="search" href="{root}#q" aria-label="Search the archive · 检索"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10" cy="10" r="7.5"/><path d="M16 16l6 6"/></svg></a>
<details class="menu"><summary aria-label="Menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M1 5h22M1 12h22M1 19h22"/></svg></summary><nav aria-label="Mobile">{links}</nav></details>
</div></header>'''

hero = '''<section class="hero">
<canvas aria-hidden="true"></canvas>
<div class="intro"><div class="kicker">Open research archive</div>
<h1>An Afternoon<br><i>of</i> Compute</h1>
<p>May these findings save you<br>an afternoon of computation.</p>
<a href="#notes">Explore the archive <span>↓</span></a></div>
<button type="button" class="motion" hidden aria-label="Pause waves" title="Pause waves"><span>Fig. 01 &nbsp; / &nbsp; Fourier sunset</span><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M7 5v10M13 5v10"/></svg></button></section>'''

def diagram(edges, points):
    lines = ''.join(f'<path d="M{points[a]}L{points[b]}"/>' for a,b in edges)
    dots = ''.join(f'<circle cx="{p.split()[0]}" cy="{p.split()[1]}" r="2"/>' for p in points)
    return f'<svg class="plate" viewBox="0 0 64 54" aria-hidden="true">{lines}{dots}</svg>'

def findings(n):
    ring = [f'{32+23*sin(i*2*pi/17):.2f} {27-23*cos(i*2*pi/17):.2f}' for i in range(17)]
    picks = [
        ('poset-facet-gap','A smallest counterexample to a facet-gap bound','Poset polytopes',
         diagram([(0,2),(0,3),(1,3),(1,4),(2,5),(3,5),(3,6),(3,7),(4,7)],
                 ['15 49','49 49','7 27','32 27','57 27','7 5','32 5','57 5'])),
        ('maximal-strong-sidon-set-513','A 17-point maximal strong Sidon set','Additive combinatorics',
         diagram([(i,(i+6)%17) for i in range(17)],ring)),
        ('lz77-token-count-encoded-size','Fewer LZ77 tokens, more encoded bits','Compression',
         '<svg class="plate" viewBox="0 0 64 54" aria-hidden="true"><path d="M3 27a20 20 0 0 1 40 0M22 27a19 19 0 0 1 38 0M3 27h57v14H3zM13 27v14M22 27v14M32 27v14M43 27v14M52 27v14"/><circle cx="43" cy="27" r="2"/><circle cx="60" cy="27" r="2"/></svg>'),
        ('scalarization','What weighted sums can miss','Optimization',
         diagram([(0,1),(1,2),(2,3),(3,4),(0,4)],['5 46','17 42','28 34','38 17','57 7']))
    ]
    rows = ''.join(f'<a class="pick" href="results/{slug}/"><b>0{i}</b>{icon}<span>{title}</span><em>{topic}</em><i aria-hidden="true">↗</i></a>'
                   for i,(slug,title,topic,icon) in enumerate(picks,1))
    return f'''<section id="notes"><div class="bar"><h2>Selected findings</h2>
<a href="#catalog">All {n} entries ↗</a></div>{rows}</section>'''

dusk = '''<div class="dusk"><p>I hope this saved you an afternoon.</p>
<p lang="zh">希望这些成果能在你检索到的成本超过重新证明它的成本之前，为你节省一个下午的算力。</p>
<a href="#top">Return to the afternoon ↑</a></div>'''
