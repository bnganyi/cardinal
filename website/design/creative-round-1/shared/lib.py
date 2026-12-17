"""Shared helpers for the three creative directions (Cardinal website, creative round 1).
Everything is inlined so each direction ships as ONE self-contained index.html (no network).

    from lib import *
    C        approved copy (content.json)            -> dict
    fontcss()                                         -> @font-face rules, Sora + Inter, base64 woff2
    wordmark(variant)                                 -> inline <svg> ('full-colour' | 'reversed' | 'white' | 'midnight')
    symbol(name)                                      -> inline <svg> of a compact-a file (e.g. 'cardinal-a-bare-crimson')
    icon(key, glyph=False)                            -> product icon svg (people|accord|connect|trade|procurement)
    TOKENS                                            -> identity tokens as css text (:root{...})
    write(path, html)                                 -> writes file, prints size
"""
import os, re, io, json, base64
from fontTools import subset
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
LIB = os.path.join(ROOT, 'brand', 'cardinal-identity', 'v1.0')
FONTS = os.path.join(ROOT, 'brand', 'cardinal-identity', 'source', 'fonts')
C = json.load(open(os.path.join(HERE, 'content.json')))
UNI = list(range(0x20, 0x7F)) + list(range(0xA0, 0x100)) + [0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x2192, 0x2197, 0x203A]


def _woff2(path):
    o = subset.Options(); o.flavor = 'woff2'; o.layout_features = ['kern', 'liga', 'calt', 'ccmp', 'locl', 'mark', 'mkmk', 'tnum', 'ss01']; o.notdef_outline = True
    f = TTFont(path); s = subset.Subsetter(o); s.populate(unicodes=UNI); s.subset(f)
    b = io.BytesIO(); f.flavor = 'woff2'; f.save(b); return base64.b64encode(b.getvalue()).decode()


def fontcss(families=('Sora', 'Inter')):
    spec = {'Sora': ('Sora.ttf', '100 800'), 'Inter': ('Inter.ttf', '100 900'), 'Fraunces': ('Fraunces.ttf', '100 900'),
            'Manrope': ('Manrope.ttf', '200 800'), 'IBM Plex Mono': ('IBMPlexMono-Regular.ttf', '400')}
    out = ''
    for fam in families:
        fn, w = spec[fam]
        out += f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{_woff2(os.path.join(FONTS, fn))}) format('woff2')}}\n"
    return out


def _svg(path, cls=None):
    s = open(path).read()
    s = re.sub(r'\s(role|aria-label|class)="[^"]*"', '', s)
    head, rest = s.split('>', 1)
    return head + ' aria-hidden="true" focusable="false"' + (f' class="{cls}"' if cls else '') + '>' + rest


def wordmark(variant='full-colour', cls=None):
    return _svg(os.path.join(LIB, 'wordmark', 'svg', f'cardinal-wordmark-{variant}.svg'), cls)


def symbol(name='cardinal-a-bare-crimson', cls=None):
    return _svg(os.path.join(LIB, 'compact-a', 'svg', name + '.svg'), cls)


def icon(key, glyph=False, cls=None):
    return _svg(os.path.join(LIB, 'products', 'icons', 'svg', f'cardinal-{key}-{"glyph-white" if glyph else "icon"}.svg'), cls)


TOKENS = open(os.path.join(LIB, 'palette', 'cardinal-tokens.css')).read()


def write(path, html):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(html)
    print(round(os.path.getsize(path) / 1024), 'KB', path)
