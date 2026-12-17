"""Builds ../index.html: one self-contained file (fonts, wordmark and product icons inlined, no network).
Reads the RC2 identity library at brand/cardinal-identity/v1.0/ (paths below) and fonts from brand/cardinal-identity/source/fonts/.
Needs fontTools and brotli:  python3 build.py"""
import os, re, base64, io, sys
from fontTools import subset
from fontTools.ttLib import TTFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
LIB = os.path.join(ROOT, 'brand', 'cardinal-identity', 'v1.0'); FONTS = os.path.join(ROOT, 'brand', 'cardinal-identity', 'source', 'fonts')
UNI = list(range(0x20, 0x7F)) + list(range(0xA0, 0x100)) + [0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x2192, 0x203A, 0x20AC, 0x26A0]
def woff2_b64(path, family):
    opts = subset.Options(); opts.flavor = 'woff2'; opts.layout_features = ['kern', 'liga', 'calt', 'ccmp', 'locl', 'mark', 'mkmk']; opts.notdef_outline = True
    f = TTFont(path); s = subset.Subsetter(opts); s.populate(unicodes=UNI); s.subset(f)
    buf = io.BytesIO(); f.flavor = 'woff2'; f.save(buf); return base64.b64encode(buf.getvalue()).decode()
def fontcss():
    out = ''
    for fam, fn, w in (('Sora', 'Sora.ttf', '100 800'), ('Inter', 'Inter.ttf', '100 900')):
        out += f"@font-face{{font-family:{fam};font-style:normal;font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{woff2_b64(os.path.join(FONTS, fn), fam)}) format('woff2')}}\n"
    return out
def svg(path, cls=None, label=False):
    s = open(os.path.join(LIB, path)).read()
    s = re.sub(r'\s(role|aria-label|class)="[^"]*"', '', s, count=0)
    head, rest = s.split('>', 1)
    attrs = ' aria-hidden="true" focusable="false"' + (f' class="{cls}"' if cls else '')
    return head + attrs + '>' + rest
def build():
    t = open(os.path.join(HERE, 'page.html')).read()
    t = t.replace('{{FONT_CSS}}', fontcss())
    wm = open(os.path.join(LIB, 'wordmark/svg/cardinal-wordmark-full-colour.svg')).read()
    wm = re.sub(r'\s(role|aria-label|class)="[^"]*"', '', wm).replace('<svg ', '<svg aria-hidden="true" focusable="false" ', 1)
    t = t.replace('{{WORDMARK}}', wm)
    for k in ('people', 'accord', 'connect'):
        p = f'products/icons/svg/cardinal-{k}-icon.svg'
        t = t.replace('{{ICON_%s}}' % k.upper(), svg(p, 'tile')).replace('{{ICON_%s_L}}' % k.upper(), svg(p, 'tile'))
    for k in ('people', 'accord', 'connect'):
        t = t.replace('{{LOCKUP_%s}}' % k.upper(), svg(f'products/lockups/svg/cardinal-{k}-lockup-light.svg', 'lock'))
    assert '{{' not in t, re.findall(r'\{\{[^}]+\}\}', t)
    out = os.path.join(HERE, '..', 'index.html'); open(out, 'w').write(t)
    print(os.path.getsize(out) // 1024, 'KB', os.path.abspath(out))
if __name__ == '__main__': build()
