"""Direction A build: python3 build.py  ->  ../index.html (one self-contained file).
All visible copy is rendered from shared/content.json by key (CRD-WEB-002 v0.5, word for word)."""
import os, sys, html
SRC = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SRC, '..', '..', 'shared'))
from lib import *

e = lambda s: html.escape(s, quote=False)
ON_MID = {'people': '#3C8E9D', 'accord': '#B26F9E', 'connect': '#8075D8', 'trade': '#997C1F', 'procurement': '#5B8F4C'}


def lum(h):
    h = h.lstrip('#'); r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)
def cr(a, b):
    la, lb = lum(a), lum(b)
    if la < lb: la, lb = lb, la
    return (la + .05) / (lb + .05)
def lift(hexc, bg='#14284A', need=6.0):
    """small text in a product colour: mix toward white until it holds `need`:1 on the lightest panel tone"""
    r, g, b = [int(hexc[i:i + 2], 16) for i in (1, 3, 5)]
    for k in range(0, 101, 2):
        m = '#%02X%02X%02X' % tuple(round(c + (255 - c) * k / 100) for c in (r, g, b))
        if cr(m, bg) >= need: return m
TXT = {k: lift(v) for k, v in ON_MID.items()}

ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
H = C['home']; A = C['accord']


def btn(label, href='#/contact', cls=''):
    return f'<a class="btn {cls} rv" href="{href}">{e(label)}{ARROW}</a>'


def product_cards():
    out = []
    for p in H['products']:
        k = p['key']; link = k == 'accord'
        nm = f'<a class="stretch" href="#/accord">{e(p["name"])}</a>' if link else e(p['name'])
        out.append(f'''<article class="pcard rv{' link' if link else ''}" data-p="{k}" style="--c:{ON_MID[k]};--t:{TXT[k]}">
<div class="art" aria-hidden="true"><canvas data-scene="{k}"></canvas></div>
<div class="copy">{icon(k, cls='tile')}<h3>{nm}</h3><p class="kd">{e(p["kind"])}</p><p class="tx">{e(p["text"])}</p></div></article>''')
    return '\n'.join(out)


def accord_items():
    g = A['groups'][0]
    return ''.join(f'<li class="rv"><b>{e(i["b"])}</b><span>{e(i["t"])}</span></li>' for i in g['items'])


def nav(): return ''.join(f'<a href="#/{x.lower()}">{e(x)}</a>' for x in C['nav'])
def fnav(): return ''.join(f'<a href="#/{x.lower()}">{e(x)}</a>' if x != 'Privacy' else f'<a href="#/contact">{e(x)}</a>' for x in C['footer'])


def build():
    css = open(os.path.join(SRC, 'style.css')).read()
    js = ''.join(open(os.path.join(SRC, f)).read() + '\n' for f in ('engine.js', 'scenes.js', 'app.js'))
    page = open(os.path.join(SRC, 'page.html')).read()
    rep = {
        '{{FONT_CSS}}': fontcss(), '{{CSS}}': css, '{{JS}}': js,
        '{{WM_REV}}': wordmark('reversed', 'wm'), '{{SYM}}': symbol('cardinal-a-bare-white', 'sym'), '{{WM_FOOT}}': wordmark('reversed', 'wm'),
        '{{NAV}}': nav(), '{{FNAV}}': fnav(),
        '{{TAGLINE}}': e(H['tagline']), '{{INTRO}}': e(H['intro']), '{{CTA_EXPLORE}}': btn(H['cta'], '#/products'),
        '{{PRODUCTS_H}}': e(H['productsHeading']), '{{CARDS}}': product_cards(),
        '{{ABOUT_H}}': e(H['aboutHeading']), '{{ABOUT_1}}': e(H['about'][0]), '{{ABOUT_2}}': e(H['about'][1]), '{{CTA_TALK}}': btn(H['aboutCta'], '#/contact', 'ghost'),
        '{{ACC_ICON}}': icon('accord', cls='tile'), '{{ACC_NAME}}': e(A['name']), '{{ACC_KIND}}': e(A['kind']), '{{ACC_HEAD}}': e(A['headline']), '{{ACC_LEAD}}': e(A['lead']),
        '{{CTA_ACC1}}': btn(A['cta'], '#/contact'), '{{CTA_ACC2}}': btn(A['cta'], '#/contact'),
        '{{G1_H}}': e(A['groups'][0]['heading']), '{{G1_ITEMS}}': accord_items(), '{{G2_H}}': e(A['groups'][1]['heading']), '{{G2_P}}': e(A['groups'][1]['paragraph']), '{{CLOSING}}': e(A['closing']),
        '{{ACC_TXT}}': TXT['accord'],
    }
    out = page
    for k, v in rep.items(): out = out.replace(k, v)
    assert '{{' not in out, [x for x in out.split('{{')[1:3]]
    dst = os.path.join(SRC, '..', 'index.html')
    write(os.path.abspath(dst), out)
    js_css = len((css + js).encode()) / 1024
    print(f'CSS+JS: {js_css:.0f} KB (budget 450)  fonts: {len(rep["{{FONT_CSS}}"]) / 1024:.0f} KB')
    print('text tints', TXT)

if __name__ == '__main__': build()
