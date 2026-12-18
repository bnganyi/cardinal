"""Refined Direction B build:  python3 source/build.py [--bake]   ->  ../index.html  (one self-contained file, no network).
Visible text is rendered from shared/content.json by key, so it is the approved copy word for word.
The procedural plates are baked to WebP at build time (source/bake.js, via Playwright) and cached in source/baked/plates.json;
pass --bake to re-render them. Nothing is rendered at runtime."""
import os, sys, json, html, re, subprocess
SRC = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SRC, '..', '..', 'creative-round-1', 'shared'))
from lib import *

E = lambda s: html.escape(s, quote=False)
H, A = C['home'], C['accord']
ARROW = '<svg class="arr" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SLOTS = json.load(open(os.path.join(SRC, 'slots.json')))
Q = '0.82'


def plates():
    path = os.path.join(SRC, 'baked', 'plates.json')
    if '--bake' in sys.argv or not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        env = dict(os.environ)
        try: root = subprocess.check_output(['npm', 'root', '-g'], text=True).strip(); env['NODE_PATH'] = root
        except Exception: pass
        subprocess.check_call(['node', os.path.join(SRC, 'bake.js'), path, Q], env=env)
    return json.load(open(path))


def slot(sid, cls=''):
    return f'<figure class="slot {cls}" data-slot="{sid}" role="img" aria-label="{E(SLOTS[sid]["alt"])}"><div class="slot__media"></div></figure>'


def words(text, dot=False):
    out = []
    for i, w in enumerate(text.split(' ')):
        body = E(w)
        if dot and w.endswith('.'): body = E(w[:-1]) + '<span class="dot">.</span>'
        out.append(f'<span class="w" style="--i:{i}"><span>{body}</span></span>')
    return ' '.join(out)


def wreveal(text):
    return ' '.join(f'<span class="rw">{E(w)}</span>' for w in text.split(' '))


def short(name):
    # "Cardinal People": the prefix is dropped visually on narrow screens only; the accessible name stays whole
    pre, rest = name.split(' ', 1)
    return f'<span class="pre">{E(pre)} </span>{E(rest)}'


def header():
    nav = (f'<a href="#/products">{E(C["nav"][0])}</a><a href="#/company">{E(C["nav"][1])}</a>'
           f'<span class="plain">{E(C["nav"][2])}</span>')
    return (f'<header class="hdr" id="hdr"><a class="brand" href="#/" aria-label="Cardinal">{wordmark("reversed", "wm wm--dark")}'
            f'{wordmark("full-colour", "wm wm--light")}</a><nav aria-label="Primary">{nav}</nav></header>')


def home():
    plist = ''.join(f'<li><a href="#/products/{p["key"]}" data-jump="{i}" aria-label="{E(p["name"])}"><i class="pdot pdot--{p["key"]}" aria-hidden="true"></i>{short(p["name"])}</a></li>' for i, p in enumerate(H['products']))
    sindex = ''.join(f'<a href="#/products/{p["key"]}" data-jump="{i}" data-key="{p["key"]}" aria-label="{E(p["name"])}">{short(p["name"])}</a>' for i, p in enumerate(H['products']))
    cards = ''
    for i, p in enumerate(H['products']):
        name = f'<a href="#/accord" data-go="accord">{E(p["name"])}</a>{ARROW}' if p['key'] == 'accord' else E(p['name'])
        cards += (f'<article class="pcard pcard--{p["key"]}" data-i="{i}" data-key="{p["key"]}"><div class="pcard__in"><div class="pcard__tile">{icon(p["key"])}</div>'
                  f'<h3 class="pname">{name}</h3><p class="pkind">{E(p["kind"])}</p><p class="ptext">{E(p["text"])}</p></div></article>')
    stage_plates = ''.join(slot(p['key'], 'slot--stage') for p in H['products'])
    abt = H['about']
    return f'''<div class="view" id="view-home" data-view="home">
<section class="hero" data-theme="dark" id="top">
  <div class="hero__plates"><div class="hero__exp">{slot('hero-a', 'slot--hero is-on')}{slot('hero-b', 'slot--hero')}</div></div>
  <div class="hero__leak" aria-hidden="true"></div><div class="hero__scrim" aria-hidden="true"></div><div class="hero__dim" aria-hidden="true"></div>
  <div class="hero__inner"><h1 class="hero__title">{words(H['tagline'], True)}</h1><p class="hero__lead">{E(H['intro'])}</p><a class="btn btn--light" href="#/products">{E(H['cta'])}{ARROW}</a></div>
  <div class="cue" aria-hidden="true"><i></i></div>
</section>
<section class="pintro" data-theme="light" id="products"><div class="wrap pintro__in"><h2 class="display" data-reveal>{E(H['productsHeading'])}</h2><ul class="plist" data-reveal>{plist}</ul></div></section>
<section class="stage" data-theme="dark" id="stage" data-active="0"><div class="stage__plates">{stage_plates}<div class="stage__glow" aria-hidden="true"></div><div class="stage__shade" aria-hidden="true"></div><nav class="sindex" aria-label="Products">{sindex}</nav></div><div class="stage__cards">{cards}</div></section>
<section class="about" data-theme="light" id="company"><div class="wrap"><h2 class="display about__h" data-reveal>{E(H['aboutHeading'])}</h2><p class="pull" id="pull">{wreveal(abt[0])}</p></div>
  <div class="band" data-mask>{slot('about', 'slot--band')}</div>
  <div class="wrap about__foot"><p class="second" data-reveal>{E(abt[1])}</p><p class="plain plain--on-light" data-reveal>{E(H['aboutCta'])}</p></div></section>
</div>'''


def accord():
    ch, cu = A['groups'][0], A['groups'][1]
    items = ''.join(f'<li data-reveal><strong>{E(it["b"])}</strong> {E(it["t"])}</li>' for it in ch['items'])
    return f'''<div class="view" id="view-accord" data-view="accord" hidden>
<section class="hero hero--accord" data-theme="dark"><div class="hero__plates"><div class="hero__exp">{slot('accord-hero', 'slot--hero is-on')}</div></div><div class="hero__leak" aria-hidden="true"></div><div class="hero__scrim" aria-hidden="true"></div><div class="hero__dim" aria-hidden="true"></div>
  <div class="hero__inner hero__inner--p"><div class="eyebrow"><span class="pcard__tile">{icon('accord')}</span><div><p class="ename">{E(A['name'])}</p><p class="ekind">{E(A['kind'])}</p></div></div>
  <h1 class="hero__title hero__title--p">{words(A['headline'])}</h1><p class="hero__lead">{E(A['lead'])}</p><p class="plain plain--on-dark">{E(A['cta'])}</p></div><div class="cue" aria-hidden="true"><i></i></div></section>
<section class="groups" data-theme="light"><div class="wrap groups__in"><h2 class="display display--m" data-reveal>{E(ch['heading'])}</h2><ul class="lead-list">{items}</ul></div></section>
<section class="cu" data-theme="dark"><div class="cu__img" data-mask>{slot('accord-branch', 'slot--cu')}</div><div class="cu__shade" aria-hidden="true"></div><div class="wrap cu__in"><div class="cu__txt"><h2 class="display display--m" data-reveal>{E(cu['heading'])}</h2><p class="cu__p" data-reveal>{E(cu['paragraph'])}</p></div></div></section>
<section class="closing" data-theme="light"><div class="wrap closing__in"><p class="pull pull--s" data-reveal>{E(A['closing'])}</p><p class="plain plain--on-light" data-reveal>{E(A['cta'])}</p></div></section>
</div>'''


def footer():
    links = ''
    for n in C['footer']:
        if n in ('Products', 'Company'): links += f'<a href="#/{n.lower()}">{E(n)}</a>'
        else: links += f'<span class="plain">{E(n)}</span>'
    return (f'<footer class="ftr" data-theme="dark"><div class="wrap ftr__in"><a class="brand" href="#/" aria-label="Cardinal">{wordmark("reversed", "wm")}</a>'
            f'<nav aria-label="Footer">{links}</nav></div><div class="ftr__a" aria-hidden="true">{symbol("cardinal-a-bare-crimson")}</div></footer>')


def read(p): return open(os.path.join(SRC, p)).read()


def build():
    pl = plates()
    holders = ''
    for sid, v in pl.items():
        if sid == 'grain': continue
        for k in ('d', 'm'):
            holders += f'<script type="text/plain" id="pl-{sid}-{k}">{v[k]}</script>'
    t = read('page.html')
    rep = {
      '{{FONT_CSS}}': fontcss(('Sora', 'Inter')), '{{TOKENS}}': TOKENS, '{{CSS}}': read('styles.css'),
      '{{GRAIN}}': pl['grain'], '{{HEADER}}': header(), '{{HOME}}': home(), '{{ACCORD}}': accord(), '{{FOOTER}}': footer(),
      '{{SLOTS_JSON}}': json.dumps(SLOTS, separators=(',', ':')), '{{PLATES}}': holders, '{{APP_JS}}': read('app.js'),
    }
    for k, v in rep.items(): t = t.replace(k, v)
    assert '{{' not in t, re.findall(r'\{\{[^}]+\}\}', t)
    out = os.path.abspath(os.path.join(SRC, '..', 'index.html')); write(out, t)
    print('css', len(read('styles.css')), 'B   js', len(read('app.js')), 'B   plates', round(len(holders) / 1024), 'KB (base64)')


if __name__ == '__main__': build()
