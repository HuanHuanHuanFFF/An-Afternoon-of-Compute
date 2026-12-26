"""Navigation, questions and illustrative plates for the static archive."""
from math import pi, cos, sin


def masthead(root, path, repo):
    items = [('catalog/', 'Index'), ('topics/', 'Topics'), ('papers/', 'Papers'), ('llms.txt', 'For agents')]
    if path:
        items.insert(0, ('', 'Home'))
    links = ''
    for target, label in items:
        current = ' aria-current="page"' if path == target else ''
        links += f'<a href="{root}{target}"{current}>{label}</a>'
    search = '#q' if path == 'catalog/' else root+'catalog/#q'
    return f'''<header><div class="rail">
<a class="brand" href="{repo}" aria-label="HuanF / 幻風 · GitHub repository" title="An Afternoon of Compute on GitHub">HuanF <span>/</span> 幻風</a>
<nav aria-label="Main">{links}</nav>
<a class="search" href="{search}" aria-label="Search the archive · 检索" aria-keyshortcuts="Control+k Meta+k"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10" cy="10" r="7.5"/><path d="M16 16l6 6"/></svg></a>
<details class="menu"><summary aria-label="Menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M1 5h22M1 12h22M1 19h22"/></svg></summary><nav aria-label="Mobile">{links}</nav></details>
</div></header>'''


hero = '''<section class="hero">
<canvas aria-hidden="true"></canvas>
<div class="intro"><h1>An Afternoon<br><i>of</i> Compute</h1>
<p>May these findings save you<br>an afternoon of computation.</p></div></section>'''


def dot(x, y, color='ivory', r=4):
    return f'<circle class="{color}" cx="{x:.2f}" cy="{y:.2f}" r="{r}"/>'


def poset():
    # Exactly the nine covers in docs/poset.svg. Gold bypasses the teal antichain.
    points = {110:(48,12),11:(150,12),86:(252,12),
              3:(48,90),1:(150,90),7:(252,90),144:(76,168),8:(224,168)}
    paths = [[144,3,110],[8,7,86],[8,1,86],[1,11],[144,1,110]]
    svg = ''
    for chain in paths:
        coords = 'L'.join('%d %d' % points[n] for n in chain)
        style = 'gold' if chain == paths[-1] else 'wire'
        svg += f'<path class="{style}" d="M{coords}"/>'
    return svg + ''.join(dot(x,y,'teal' if n in (3,11,7) else 'ivory',6)
                         for n,(x,y) in points.items())


def compression():
    # A schematic token stream. Fewer tokens, wider variable-length codes.
    svg = ''
    for y,xs in [(33,[21,47,59,76,105,122,145,168,185,201,224,252,279]),
                 (129,[9,44,69,117,146,185,227,251,291])]:
        svg += f'<rect class="cells" x="{xs[0]}" y="{y}" width="{xs[-1]-xs[0]}" height="19"/>'
        svg += ''.join(f'<path class="cells" d="M{x} {y}v19"/>' for x in xs[1:-1])
    for i,(x,z) in enumerate([(21,69),(47,117),(76,146),(105,185),(145,227),(185,251),(252,146),(279,117)]):
        svg += f'<path class="arc" d="M{x} 52Q{x} {104+i*3} {z} 129"/>'
    return svg + '''<path class="gold" d="M168 52Q168 114 146 129"/>
<path class="tile" d="M145 33h23v19h-23zM146 129h39v19h-39z"/>'''


def sidon():
    # Equal angular spacing represents rank, not magnitude. Trace a seven-step star.
    values = [7,77,107,124,153,157,173,230,236,295,314,350,381,419,442,463,506]
    angles = [2*pi*(i-values.index(314))/len(values) for i in range(len(values))]
    points = [(150+81*sin(a),90-81*cos(a)) for a in angles]
    path = 'L'.join('%.2f %.2f' % points[i*7 % len(values)] for i in range(len(values)))
    dots = ''.join(dot(x,y,'amber' if n==314 else 'ivory',4.2)
                   for n,(x,y) in zip(values,points))
    return f'<g class="ring"><circle class="wire" cx="150" cy="90" r="81"/><path class="cells" d="M{path}Z"/>{dots}</g>'


def optimization():
    # An unsupported point below a supporting chord, with one axis reversed.
    return '''<path class="cells" d="M13 161Q43 107 72 86L129 60L209 33L277 26"/>
<path class="guide" d="M72 86L209 33"/>
<path class="gold support" d="M23 105L253 16"/>
<path class="drop" d="M129 64v17"/>''' + ''.join(
        dot(x,y,'ivory',4.5) for x,y in [(31,133),(72,86),(209,33),(277,26)]) + dot(129,81,'amber',5.5)


def findings():
    picks = [
        ('poset-facet-gap','Poset polytopes','Can a maximal antichain <i>miss</i> a maximal chain?',
         '极大反链会错过一条极大链吗？',poset),
        ('lz77-token-count-encoded-size','Compression','Can fewer tokens make a compressed file larger?',
         '符号更少，压缩后的文件反而更大？',compression),
        ('maximal-strong-sidon-set-513','Sidon sets','Can 17 numbers leave no room for an 18th?',
         '从 1 到 513，选了 17 个数就再也加不进一个？',sidon),
        ('scalarization','Optimization','How much can a weighted sum overlook?',
         '加权求和会遗漏多少价值？',optimization)
    ]
    rows = ''.join(f'''<a class="pick" href="results/{slug}/">
<div><em>{topic}</em><h2>{question}</h2><p lang="zh">{zh}</p></div>
<svg class="plate {art.__name__}" viewBox="0 0 300 180" aria-hidden="true">{art()}</svg></a>'''
                   for slug,topic,question,zh,art in picks)
    return f'''<section id="notes" aria-label="Research questions">{rows}
<div class="explore"><a href="catalog/">Explore all findings <span aria-hidden="true">→</span></a></div></section>'''


dusk = '''<div class="dusk"><a href="#top" aria-label="I hope this saved you an afternoon. Back to top">I hope this saved you an afternoon.<span aria-hidden="true">↑</span></a></div>'''

# Old bookmarks have a destination even for a reader without JavaScript.
legacy = '''<div class="legacy"><a id="catalog" href="catalog/">Research index →</a>
<a id="topics" href="topics/">Topics →</a><a id="q" href="catalog/#q">Search →</a></div>'''
