"""Creative round 2 build:  python3 source/build.py  ->  ../index.html  (one self-contained file, no network).
Visible text is rendered from shared/content.json by key, so it is the approved copy (CRD-WEB-002 v0.5) word for word."""
import os, sys, html, re
SRC = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SRC, '..', '..', 'creative-round-1', 'shared'))
from lib import *

E = lambda s: html.escape(s, quote=False)
H, A = C['home'], C['accord']
KEYS = [p['key'] for p in H['products']]
# product colours: field (light-surface accent; white text holds AA on it) and the lifted tone for small details on Midnight
ACC = {'people': '#0B7285', 'accord': '#8E2B70', 'connect': '#4F3FC9', 'trade': '#8B6A00', 'procurement': '#3C7A2A'}
ONM = {'people': '#3C8E9D', 'accord': '#B26F9E', 'connect': '#8075D8', 'trade': '#997C1F', 'procurement': '#5B8F4C'}
TINT = {'people': '#2fa8bd', 'accord': '#c258a2', 'connect': '#7f73ff', 'trade': '#d1a31c', 'procurement': '#69b653'}   # diffuse tint in the material (edges, never text)
ARROW = '<svg class="arr" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'

GLYPH_DIR = os.path.join(LIB, 'products', 'icons', 'svg')


def glyph_inner(k, uid):
    s = open(os.path.join(GLYPH_DIR, f'cardinal-{k}-glyph-white.svg')).read()
    inner = s.split('>', 1)[1].rsplit('</svg>', 1)[0]
    inner = inner.replace('id="k23"', f'id="{uid}m"').replace('url(#k23)', f'url(#{uid}m)')
    return inner


_UC=[0]
def uicon(key):
    """identity glyph with a unique mask id per use (duplicate ids made the Procurement mask fail in the second place)"""
    _UC[0]+=1; n=_UC[0]
    return re.sub(r'(k\d+)', lambda m: f'{m.group(1)}u{n}', icon(key, True))


def symbol_svg(k, cls='sym', uid=None):
    """A product symbol in the same material as the A: dark polished glass, bevel from a blurred height map, edge light,
    a faint reflection. Pure SVG filter, so it scales, and the filter light can be moved (see app.js)."""
    uid = uid or f'g{k}{abs(hash(cls)) % 997}'
    g = glyph_inner(k, uid)
    t = TINT[k]
    return f'''<svg class="{cls}" viewBox="6 10 88 152" aria-hidden="true" focusable="false">
<defs>
<filter id="{uid}f" x="-25%" y="-25%" width="150%" height="150%" color-interpolation-filters="sRGB">
<feGaussianBlur in="SourceAlpha" stdDeviation="1.25" result="b"/>
<feSpecularLighting in="b" surfaceScale="5" specularConstant="1.5" specularExponent="30" lighting-color="#f2f7ff" result="sp"><feDistantLight class="lt" azimuth="232" elevation="38"/></feSpecularLighting>
<feComposite in="sp" in2="SourceAlpha" operator="in" result="spi"/>
<feDiffuseLighting in="b" surfaceScale="4" diffuseConstant="1.05" lighting-color="{t}" result="df"><feDistantLight class="lt2" azimuth="232" elevation="50"/></feDiffuseLighting>
<feComposite in="df" in2="SourceAlpha" operator="in" result="dfi"/>
<feColorMatrix in="dfi" type="matrix" values=".42 0 0 0 0  0 .42 0 0 0  0 0 .42 0 0  0 0 0 1 0" result="dfd"/>
<feFlood flood-color="#050d1a" result="fl"/><feComposite in="fl" in2="SourceAlpha" operator="in" result="base"/>
<feMerge result="body"><feMergeNode in="base"/><feMergeNode in="dfd"/></feMerge>
<feMorphology in="SourceAlpha" operator="erode" radius=".9" result="er"/>
<feComposite in="SourceAlpha" in2="er" operator="out" result="rim0"/>
<feFlood flood-color="#dbe9ff" flood-opacity=".55" result="rf"/><feComposite in="rf" in2="rim0" operator="in" result="rim"/>
<feComposite in="body" in2="spi" operator="arithmetic" k1="0" k2="1" k3="1" k4="0" result="b2"/>
<feMerge><feMergeNode in="b2"/><feMergeNode in="rim"/></feMerge>
</filter>
<linearGradient id="{uid}r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".30"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="{uid}rm" maskUnits="userSpaceOnUse" x="0" y="90" width="100" height="70"><rect x="0" y="90" width="100" height="70" fill="url(#{uid}r)"/></mask>
</defs>
<g mask="url(#{uid}rm)"><g transform="translate(0,172) scale(1,-1)" filter="url(#{uid}f)">{g.replace('id="'+uid+'m"','id="'+uid+'m2"').replace('url(#'+uid+'m)','url(#'+uid+'m2)')}</g></g>
<g filter="url(#{uid}f)">{g}</g>
</svg>'''


def words(text):
    out = []
    for i, w in enumerate(text.split(' ')):
        dot = w.endswith('.')
        body = E(w[:-1]) + '<span class="dot">.</span>' if dot else E(w)
        out.append(f'<span class="w" style="--i:{i}"><span>{body}</span></span>')
    return ' '.join(out)


def plain(label, cls='act'):
    """An action whose destination does not exist in this prototype: approved wording as plain text (review note R1)."""
    return f'<span class="{cls}">{E(label)}</span>'


def header():
    items = ''.join(f'<li><a href="#/p/{p["key"]}" data-k="{p["key"]}"><span class="mi">{uicon(p["key"])}</span><span>{E(p["name"])}</span></a></li>' for p in H['products'])
    return f'''<header class="hdr" id="hdr"><a class="brand" href="#/" aria-label="Cardinal home">{wordmark('reversed', 'wm wm--dark')}{wordmark('full-colour', 'wm wm--light')}</a>
<nav aria-label="Primary"><div class="pm"><button type="button" class="pbtn" id="pbtn" aria-expanded="false" aria-controls="pmenu">{E(C['nav'][0])}</button><ul class="pmenu" id="pmenu" hidden>{items}</ul></div><a href="#/company">{E(C['nav'][1])}</a><span class="plain">{E(C['nav'][2])}</span></nav></header>'''


def home():
    prods, idx = '', ''
    for i, p in enumerate(H['products']):
        k = p['key']
        name = f'<a href="#/accord" data-go="accord">{E(p["name"])}{ARROW}</a>' if k == 'accord' else E(p['name'])
        prods += f'''<article class="prod" id="p-{k}" data-k="{k}" data-i="{i}"><div class="prod__sym">{symbol_svg(k, 'sym', 'h' + k)}</div><div class="prod__copy"><h2 class="pname">{name}</h2><p class="pkind">{E(p['kind'])}</p><p class="ptext">{E(p['text'])}</p></div></article>'''
        idx += f'<li><a href="#/p/{k}" data-k="{k}" aria-label="{E(p["name"])}"><span class="mi">{uicon(k)}</span><span class="nm"><span class="pre">Cardinal </span>{E(p["name"].replace("Cardinal ", ""))}</span></a></li>'
    fields = ''.join(f'<div class="field" data-k="{k}" style="--c:{ACC[k]};--l:{ONM[k]}"></div>' for k in KEYS)
    ab = H['about']
    return f'''<div class="view" id="view-home">
<div class="rig" id="rig"><div class="pin" id="pin">
 <div class="bg" aria-hidden="true"></div>
 <div class="fields" aria-hidden="true">{fields}</div>
 <div class="edge" id="edge" aria-hidden="true"></div>
 <canvas class="open" id="open" aria-hidden="true"></canvas>
 <div class="hero" id="hero"><div class="comp hero__in" id="hcomp"><h1 class="hero__title">{words(H['tagline'])}</h1><p class="hero__lead">{E(H['intro'])}</p><a class="btn" href="#/p/people" id="explore">{E(H['cta'])}{ARROW}</a></div></div>
 <div class="prods" id="prods"><div class="comp prods__in">{prods}</div></div>
 <nav class="pindex" id="pindex" aria-label="Products"><ul>{idx}</ul></nav>
</div></div>
<section class="about" id="company" data-theme="light"><div class="comp"><h2 class="display" data-reveal>{E(H['aboutHeading'])}</h2><div class="about__cols"><p class="pull" data-reveal>{E(ab[0])}</p><div class="about__2"><p class="second" data-reveal>{E(ab[1])}</p>{plain(H['aboutCta'])}</div></div></div></section>
</div>'''


def accord():
    ch, cu = A['groups'][0], A['groups'][1]
    items = ''.join(f'<li data-reveal><strong>{E(it["b"])}</strong> {E(it["t"])}</li>' for it in ch['items'])
    return f'''<div class="view off" id="view-accord">
<section class="ahero" style="--c:{ACC['accord']};--l:{ONM['accord']}"><div class="ahero__bg" aria-hidden="true"></div><div class="comp ahero__in"><div class="ahero__sym" id="asym">{symbol_svg('accord', 'sym', 'aa')}</div>
<div class="ahero__copy"><p class="ename">{E(A['name'])}</p><p class="ekind">{E(A['kind'])}</p><h1 class="atitle">{E(A['headline'])}</h1><p class="alead">{E(A['lead'])}</p>{plain(A['cta'], 'act act--on')}</div></div></section>
<section class="groups" data-theme="light"><div class="comp groups__in"><h2 class="display display--m" data-reveal>{E(ch['heading'])}</h2><ul class="lead-list">{items}</ul></div></section>
<section class="cu" data-theme="dark"><div class="comp cu__in"><h2 class="display display--m" data-reveal>{E(cu['heading'])}</h2><p class="cu__p" data-reveal>{E(cu['paragraph'])}</p></div></section>
<section class="closing" data-theme="light"><div class="comp closing__in"><p class="pull pull--s" data-reveal>{E(A['closing'])}</p>{plain(A['cta'])}</div></section>
</div>'''


def footer():
    nav = f'<a href="#/">{E(C["footer"][0])}</a>'.replace('href="#/"', 'href="#/p/people"') + f'<a href="#/company">{E(C["footer"][1])}</a>' + f'<span class="plain">{E(C["footer"][2])}</span><span class="plain">{E(C["footer"][3])}</span>'
    return f'<footer class="ftr" data-theme="dark"><div class="comp ftr__in"><a class="brand" href="#/" aria-label="Cardinal home">{wordmark("reversed", "wm")}</a><nav aria-label="Footer">{nav}</nav></div><div class="ftr__a" aria-hidden="true">{symbol("cardinal-a-bare-white")}</div></footer>'


def build():
    css = open(os.path.join(SRC, 'style.css')).read()
    js = open(os.path.join(SRC, 'gl.js')).read() + '\n' + open(os.path.join(SRC, 'app.js')).read()
    page = open(os.path.join(SRC, 'page.html')).read()
    rep = {'{{FONT_CSS}}': fontcss(), '{{TOKENS}}': TOKENS, '{{CSS}}': css, '{{JS}}': js, '{{HEADER}}': header(), '{{HOME}}': home(), '{{ACCORD}}': accord(), '{{FOOTER}}': footer()}
    out = page
    for k, v in rep.items(): out = out.replace(k, v)
    assert '{{' not in out
    write(os.path.abspath(os.path.join(SRC, '..', 'index.html')), out)
    print(f'CSS+JS: {len((css + js).encode()) / 1024:.0f} KB (budget 450)  fonts: {len(rep["{{FONT_CSS}}"]) / 1024:.0f} KB')


if __name__ == '__main__': build()
