"""Direction B build: python3 source/build.py  ->  ../index.html (one self-contained file, no network).
Visible text is rendered from shared/content.json by key, so it is the approved copy word for word."""
import os, sys, json, html, re
SRC = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SRC, '..', '..', 'shared'))
from lib import *

E = lambda s: html.escape(s, quote=False)
H, A = C['home'], C['accord']
ARROW = '<svg class="arr" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# Art-direction data for every image slot. Commissioned photography replaces a procedural plate by setting src (see README).
SLOTS = {
  'hero-a': dict(scene='city', o=dict(split=True), fd=[.55, .5], fm=[.5, .5], tone='dusk', alt='A city skyline at dusk, reflected in a wet plaza, with a tower crane against the evening sky'),
  'hero-b': dict(scene='facade', o=dict(seed=3), fd=[.45, .5], fm=[.45, .5], tone='morning', alt='Looking up the glass and concrete facade of an office tower in morning light'),
  'people': dict(scene='office', o=dict(), fd=[.5, .5], fm=[.5, .5], tone='morning', alt='A bright office with a wall of windows and two people standing in the light'),
  'accord': dict(scene='plot', o=dict(), fd=[.5, .5], fm=[.55, .5], tone='golden hour', alt='A plot of land at golden hour marked out with string lines and flags, with a small group standing at its edge'),
  'connect': dict(scene='interchange', o=dict(), fd=[.5, .5], fm=[.5, .5], tone='dusk', alt='An elevated road interchange at dusk with long streaks of vehicle light'),
  'trade': dict(scene='hall', o=dict(), fd=[.5, .5], fm=[.5, .5], tone='daylight', alt='A long covered warehouse aisle between racking, with daylight from the roof'),
  'procurement': dict(scene='facade', o=dict(mode='green', seed=9), fd=[.5, .5], fm=[.5, .5], tone='daylight', alt='A building facade with planted terraces in daylight'),
  'about': dict(scene='city', o=dict(mode='morning', seed=12), fd=[.5, .62], fm=[.5, .4], tone='morning mist', alt='A city skyline in morning mist with a tower crane'),
  'accord-hero': dict(scene='plot', o=dict(), fd=[.5, .5], fm=[.55, .5], tone='golden hour', alt='A plot of land at golden hour marked out with string lines and flags, with a small group standing at its edge', same='accord'),
  'accord-branch': dict(scene='office', o=dict(mode='dusk', seed=8), fd=[.5, .5], fm=[.5, .5], tone='dusk', alt='An office at dusk with the lamps on'),
}

def slot(sid, cls=''):
    return f'<figure class="slot {cls}" data-slot="{sid}" role="img" aria-label="{E(SLOTS[sid]["alt"])}"><div class="slot__media"></div></figure>'

def words(text, dot=False):
    out, ws = [], text.split(' ')
    for i, w in enumerate(ws):
        body = E(w)
        if dot and w.endswith('.'): body = E(w[:-1]) + '<span class="dot">.</span>'
        out.append(f'<span class="w" style="--i:{i}"><span>{body}</span></span>')
    return ' '.join(out)

def wreveal(text):
    return ' '.join(f'<span class="rw">{E(w)}</span>' for w in text.split(' '))

def logo(variant, cls):
    return wordmark(variant, cls)

def header():
    nav = ''.join(f'<a href="#/{n.lower()}">{E(n)}</a>' for n in C['nav'])
    return f'''<header class="hdr" id="hdr"><a class="brand" href="#/" aria-label="Cardinal">{logo('reversed','wm wm--dark')}{logo('full-colour','wm wm--light')}</a><nav aria-label="Primary">{nav}</nav></header>'''

def home():
    tiles = ''.join(f'<a class="tile tile--{p["key"]}" href="#" data-jump="{i}" aria-label="{E(p["name"])}">{icon(p["key"])}</a>' for i, p in enumerate(H['products']))
    cards = ''
    for i, p in enumerate(H['products']):
        name = f'<a href="#/accord" data-go="accord">{E(p["name"])}</a>{ARROW}' if p['key'] == 'accord' else E(p['name'])
        cards += f'''<article class="pcard pcard--{p["key"]}" data-i="{i}" data-key="{p["key"]}"><div class="pcard__in"><div class="pcard__tile">{icon(p["key"])}</div><h3 class="pname">{name}</h3><p class="pkind">{E(p["kind"])}</p><p class="ptext">{E(p["text"])}</p></div></article>'''
    plates = ''.join(slot(p['key'], 'slot--stage') for p in H['products'])
    abt = H['about']
    return f'''<div class="view" id="view-home" data-view="home">
<section class="hero" data-theme="dark" id="top">
  <div class="hero__plates">{slot('hero-a','slot--hero is-on')}{slot('hero-b','slot--hero')}</div>
  <div class="hero__leak" aria-hidden="true"></div><div class="hero__scrim" aria-hidden="true"></div>
  <div class="hero__inner"><h1 class="hero__title">{words(H['tagline'], True)}</h1><p class="hero__lead">{E(H['intro'])}</p><a class="btn btn--light" href="#/products">{E(H['cta'])}{ARROW}</a></div>
  <div class="cue" aria-hidden="true"><i></i></div>
</section>
<section class="pintro" data-theme="light" id="products"><div class="wrap pintro__in"><h2 class="display" data-reveal>{E(H['productsHeading'])}</h2><div class="tiles" data-reveal>{tiles}</div></div></section>
<section class="stage" data-theme="dark" id="stage" data-active="0"><div class="stage__plates" aria-hidden="false">{plates}<div class="stage__leak" aria-hidden="true"></div><div class="stage__glow" aria-hidden="true"></div><div class="stage__shade" aria-hidden="true"></div><div class="ticks" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div></div><div class="stage__cards">{cards}</div></section>
<section class="about" data-theme="light" id="company"><div class="wrap"><h2 class="display about__h" data-reveal>{E(H['aboutHeading'])}</h2><p class="pull" id="pull">{wreveal(abt[0])}</p></div>
  <div class="band" data-mask>{slot('about','slot--band')}</div>
  <div class="wrap about__foot"><p class="second" data-reveal>{E(abt[1])}</p><a class="btn btn--dark" href="#/contact" data-reveal>{E(H['aboutCta'])}{ARROW}</a></div></section>
</div>'''

def accord():
    ch, cu = A['groups'][0], A['groups'][1]
    items = ''.join(f'<li data-reveal><strong>{E(it["b"])}</strong> {E(it["t"])}</li>' for it in ch['items'])
    return f'''<div class="view" id="view-accord" data-view="accord" hidden>
<section class="hero hero--accord" data-theme="dark"><div class="hero__plates">{slot('accord-hero','slot--hero is-on')}</div><div class="hero__leak" aria-hidden="true"></div><div class="hero__scrim" aria-hidden="true"></div>
  <div class="hero__inner hero__inner--p"><div class="eyebrow"><span class="pcard__tile">{icon('accord')}</span><div><p class="ename">{E(A['name'])}</p><p class="ekind">{E(A['kind'])}</p></div></div>
  <h1 class="hero__title hero__title--p">{words(A['headline'])}</h1><p class="hero__lead">{E(A['lead'])}</p><a class="btn btn--light" href="#">{E(A['cta'])}{ARROW}</a></div><div class="cue" aria-hidden="true"><i></i></div></section>
<section class="groups" data-theme="light"><div class="wrap groups__in"><h2 class="display display--m" data-reveal>{E(ch['heading'])}</h2><ul class="lead-list">{items}</ul></div></section>
<section class="cu" data-theme="dark"><div class="cu__img" data-mask>{slot('accord-branch','slot--cu')}</div><div class="cu__txt"><h2 class="display display--m" data-reveal>{E(cu['heading'])}</h2><p class="cu__p" data-reveal>{E(cu['paragraph'])}</p></div></section>
<section class="closing" data-theme="light"><div class="wrap closing__in"><p class="pull pull--s" data-reveal>{E(A['closing'])}</p><a class="btn btn--dark" href="#" data-reveal>{E(A['cta'])}{ARROW}</a></div></section>
</div>'''

def footer():
    links = ''.join(f'<a href="{"#/" + n.lower() if n != "Privacy" else "#"}">{E(n)}</a>' for n in C['footer'])
    return f'''<footer class="ftr" id="contact" data-theme="dark"><div class="wrap ftr__in"><a class="brand" href="#/" aria-label="Cardinal">{logo('reversed','wm')}</a><nav aria-label="Footer">{links}</nav></div><div class="ftr__a" aria-hidden="true">{symbol('cardinal-a-bare-crimson')}</div></footer>'''

def read(p): return open(os.path.join(SRC, p)).read()

def build():
    imgjs = '\n'.join(read('img/' + f) for f in sorted(os.listdir(os.path.join(SRC, 'img'))) if f.endswith('.js'))
    t = read('page.html')
    rep = {
      '{{FONT_CSS}}': fontcss(('Sora', 'Inter')), '{{TOKENS}}': TOKENS, '{{CSS}}': read('styles.css'),
      '{{HEADER}}': header(), '{{HOME}}': home(), '{{ACCORD}}': accord(), '{{FOOTER}}': footer(),
      '{{SLOTS_JSON}}': json.dumps(SLOTS, separators=(',', ':')),
      '{{IMG_JS}}': imgjs, '{{APP_JS}}': read('app.js'),
    }
    for k, v in rep.items(): t = t.replace(k, v)
    assert '{{' not in t, re.findall(r'\{\{[^}]+\}\}', t)
    out = os.path.abspath(os.path.join(SRC, '..', 'index.html')); write(out, t)
    css, js = len(read('styles.css')), len(imgjs) + len(read('app.js'))
    print('css', css, 'B  js', js, 'B  (excl. fonts)')

if __name__ == '__main__': build()
