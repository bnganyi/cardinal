"""Builds ../index.html (Direction C, Connected intelligence): one self-contained file.
Copy comes ONLY from ../../shared/content.json (CRD-WEB-002 v0.5). Needs fontTools + brotli.   python3 build.py"""
import os, sys, html
SRC = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SRC, '..', '..', 'shared'))
from lib import *
e = lambda s: html.escape(s, quote=False)
ARROW = '<svg viewBox="0 0 18 18" aria-hidden="true" focusable="false"><path d="M1 9h15M10 2.5L16.5 9 10 15.5" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
ARROW_UR = '<svg viewBox="0 0 18 18" aria-hidden="true" focusable="false"><path d="M3 15L15 3M5 3h10v10" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
H, A = C['home'], C['accord']
nav = ''.join(f'<a href="#/{x.lower()}">{e(x)}</a>' for x in C['nav'])
foot = ''.join(f'<a href="#/{x.lower()}">{e(x)}</a>' if x != 'Privacy' else f'<a href="#">{e(x)}</a>' for x in C['footer'])

def words(s, n0=0):
    out, n = [], n0
    for w in s.split(' '):
        out.append(f'<span class="w" style="--n:{n}"><span>{e(w)}</span></span>'); n += 1
    return ' '.join(out)
EDGE = '<svg class="edge" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" focusable="false"><line x1="0" y1="100" x2="100" y2="0"/></svg>'

rows = ''
for i, p in enumerate(H['products']):
    name = f'<a href="#/accord">{e(p["name"])}{ARROW_UR}</a>' if p['key'] == 'accord' else e(p['name'])
    rows += f'''<article class="prow" data-k="{p['key']}" data-i="{i}">
  <div class="ptext"><h3 class="pname rv" data-d="0">{name}</h3><p class="pkind rv" style="--d:1">{e(p['kind'])}</p><p class="pdesc rv" style="--d:2">{e(p['text'])}</p></div>
  <canvas class="pobj" data-scene="{p['key']}" aria-hidden="true"></canvas>
</article>
'''
l1, l2 = 'Run with', 'confidence.'
home = f'''<main class="route" id="home" tabindex="-1">
<section class="hero" aria-labelledby="h1"><div class="wrap hero-in">
  <div class="hero-copy"><h1 class="tag" id="h1"><span class="ln">{words('Run with')}</span> <span class="ln">{words('confidence.', 2)}</span></h1>
  <p class="lede rv" style="--d:3">{e(H['intro'])}</p>
  <a class="btn rv" style="--d:4" href="#/products">{e(H['cta'])}{ARROW}</a></div>
  <canvas class="art" data-scene="hero" aria-hidden="true"></canvas></div>
  <div class="cue" aria-hidden="true"><i></i></div>
</section>
<section class="products" id="products" aria-labelledby="ph"><div class="wrap"><h2 class="plabel rv" id="ph">{e(H['productsHeading'])}</h2>
{rows}</div></section>
<div class="sheetwrap" id="company">{EDGE}<section class="sheet about" data-tone="light" aria-labelledby="ah"><div class="wrap agrid">
  <div class="acopy"><h2 class="alabel rv" id="ah">{e(H['aboutHeading'])}</h2><p class="a1 rv" style="--d:1">{e(H['about'][0])}</p><p class="a2 rv" style="--d:2">{e(H['about'][1])}</p><a class="btn rv" style="--d:3" href="#">{e(H['aboutCta'])}{ARROW}</a></div>
  <canvas class="aobj" data-scene="about" aria-hidden="true"></canvas></div></section></div>
</main>'''

g1, g2 = A['groups']
trio = ''.join(f'<li class="rv" style="--d:{i}"><canvas data-scene="{s}" aria-hidden="true"></canvas><p><b>{e(it["b"])}</b> {e(it["t"])}</p></li>' for i, (it, s) in enumerate(zip(g1['items'], ['gGovern', 'gAccount', 'gInvest'])))
accord = f'''<main class="route" id="accord" tabindex="-1" hidden>
<section class="ahero"><div class="wrap ahero-in">
  <div class="ac"><p class="aname rv">{e(A['name'])}</p><p class="akind rv" style="--d:1">{e(A['kind'])}</p><h1 class="ahead rv" style="--d:2">{e(A['headline'])}</h1><p class="alead rv" style="--d:3">{e(A['lead'])}</p><a class="btn rv" style="--d:4" href="#">{e(A['cta'])}{ARROW}</a></div>
  <canvas class="aheroobj" data-scene="accordHero" aria-hidden="true"></canvas></div></section>
<section class="groups" aria-labelledby="gh"><div class="wrap"><h2 class="gh rv" id="gh">{e(g1['heading'])}</h2><ul class="trio">{trio}</ul></div></section>
<div class="sheetwrap">{EDGE}<section class="sheet cu" data-tone="light" aria-labelledby="ch"><div class="wrap cu-grid"><h2 id="ch" class="rv">{e(g2['heading'])}</h2><p class="rv" style="--d:1">{e(g2['paragraph'])}</p></div>
  <div class="wrap"><p class="closing rv">{e(A['closing'])}</p><a class="btn rv" style="--d:1" href="#">{e(A['cta'])}{ARROW}</a></div></section></div>
</main>'''

def build():
    t = open(os.path.join(SRC, 'page.html')).read()
    js = ''.join(open(os.path.join(SRC, f)).read() + '\n' for f in ('engine.js', 'scenes.js', 'env.js', 'app.js'))
    css = open(os.path.join(SRC, 'style.css')).read()
    rep = {'{{FONT_CSS}}': fontcss(('Sora', 'Inter')), '{{TOKENS}}': TOKENS, '{{CSS}}': css, '{{JS}}': js, '{{NAV}}': nav, '{{FOOT}}': foot,
           '{{WM_D}}': wordmark('reversed'), '{{WM_L}}': wordmark('full-colour'), '{{HOME}}': home, '{{ACCORD}}': accord}
    for k, v in rep.items(): t = t.replace(k, v)
    assert '{{' not in t
    out = os.path.join(SRC, '..', 'index.html'); write(os.path.abspath(out), t)
    print('js+css (no fonts):', (len(js) + len(css)) // 1024, 'KB')
if __name__ == '__main__': build()
