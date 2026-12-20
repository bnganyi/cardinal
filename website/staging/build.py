"""Cardinal website: private staging build (host-independent static site; the same architecture is intended for production).

    python3 build.py                     # staging build  -> dist/
    SITE_MODE=production SITE_URL=https://www.example.com FORM_ENDPOINT=https://forms.example.com/enquiry python3 build.py --out /tmp/prod   # NOT for deployment yet

Settings (flag, or environment variable; flag wins):   --mode / SITE_MODE (staging|production, default staging)   --site-url / SITE_URL (default https://staging.example.invalid)
                                                       --form-endpoint / FORM_ENDPOINT (default unset: the form is the simulator)   --out / OUT_DIR (default ./dist)
Every page is an independent, complete HTML file (clean URLs: folder/index.html). All visible copy comes from src/content.json, generated verbatim from
docs/proposed/CRD-WEB-002_Website_Copy.md by src/parse_copy.py (asserted below, and recorded with its sha256 in dist/build-manifest.json).
Declared non-approved text is only in src/proto.json. The page pieces are the functions in src/components.py. The output is deterministic."""
import os, sys, json, io, re, hashlib, shutil, platform
if os.environ.get('PYTHONHASHSEED') != '0':   # font subsetting iterates sets: a fixed hash seed makes the output byte-for-byte repeatable
    os.environ['PYTHONHASHSEED'] = '0'; os.execv(sys.executable, [sys.executable] + sys.argv)
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.svgLib.path import parse_path
from fontTools.pens.basePen import BasePen
import fontTools, PIL
from PIL import Image, ImageDraw, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'src')
sys.path.insert(0, SRC)
import parse_copy, components as X

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
LIB = os.path.join(ROOT, 'brand', 'cardinal-identity', 'v1.0')
FONTS = os.path.join(ROOT, 'brand', 'cardinal-identity', 'source', 'fonts')
COPY_MD = os.path.join(ROOT, 'docs', 'proposed', 'CRD-WEB-002_Website_Copy.md')
CACHE = os.path.join(HERE, '.cache')
OG_V = 'og1'


def setting(flag, env, default=''):
    if flag in sys.argv:
        i = sys.argv.index(flag)
        if i + 1 < len(sys.argv): return sys.argv[i + 1]
    return os.environ.get(env, default)


MODE = setting('--mode', 'SITE_MODE', 'staging').strip().lower()
SITE_URL = setting('--site-url', 'SITE_URL', 'https://staging.example.invalid').strip().rstrip('/')
ENDPOINT = setting('--form-endpoint', 'FORM_ENDPOINT', '').strip()
OUT = os.path.abspath(setting('--out', 'OUT_DIR', os.path.join(HERE, 'dist')))
assert MODE in ('staging', 'production'), 'SITE_MODE must be staging or production'
if MODE == 'production':
    assert ENDPOINT, 'production mode needs FORM_ENDPOINT (the form must not be a simulator in production)'
    assert 'example.invalid' not in SITE_URL, 'production mode needs a real SITE_URL'
UNI = list(range(0x20, 0x7F)) + list(range(0xA0, 0x100)) + [0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x2192, 0x2197, 0x203A]
DW, MW = [960, 1440, 1920], [420, 640, 840]   # plate widths: the desktop plate is 1920x1200, the phone plate is 840x1050 (art-directed, not interchangeable)


# ---------------------------------------------------------------- the single copy source
C = json.load(open(os.path.join(SRC, 'content.json'), encoding='utf-8'))
assert C == parse_copy.build(), 'src/content.json is stale: run python3 src/parse_copy.py'
PROTO = json.load(open(os.path.join(SRC, 'proto.json'), encoding='utf-8'))
SLOTS = json.load(open(os.path.join(SRC, 'slots.json'), encoding='utf-8'))
H, P, K = C['home'], C['products'], C['contact']
KEYS = [p['key'] for p in H['products']]
NAME = {p['key']: p['name'] for p in H['products']}
TOPIC = {'people': 'People', 'accord': 'Accord', 'connect': 'Connect', 'trade': 'Trade', 'procurement': 'Procurement'}


def sha(b): return hashlib.sha256(b).hexdigest()
def read(p): return open(os.path.join(SRC, p), encoding='utf-8').read()


# ---------------------------------------------------------------- brand assets (inline SVG)
def _svg(path, cls=None):
    s = open(path).read()
    s = re.sub(r'\s(role|aria-label|class)="[^"]*"', '', s)
    head, rest = s.split('>', 1)
    return head + ' aria-hidden="true" focusable="false"' + (f' class="{cls}"' if cls else '') + '>' + rest


class Ctx: pass


ctx = Ctx()
ctx.C, ctx.H, ctx.P, ctx.K, ctx.KEYS, ctx.TOPIC, ctx.proto, ctx.slots = C, H, P, K, KEYS, TOPIC, PROTO, SLOTS
ctx.mode, ctx.endpoint, ctx.n_icon = MODE, ENDPOINT, 0
ctx.wordmark = lambda v='full-colour', cls=None: _svg(os.path.join(LIB, 'wordmark', 'svg', f'cardinal-wordmark-{v}.svg'), cls)
ctx.symbol = lambda n='cardinal-a-bare-crimson', cls=None: _svg(os.path.join(LIB, 'compact-a', 'svg', n + '.svg'), cls)
ctx.icon = lambda key, cls=None: _svg(os.path.join(LIB, 'products', 'icons', 'svg', f'cardinal-{key}-icon.svg'), cls)
TOKENS = open(os.path.join(LIB, 'palette', 'cardinal-tokens.css')).read()


# ---------------------------------------------------------------- output helpers
FILES = {}   # relative path -> bytes, everything that goes into dist/


def put(rel, data):
    if isinstance(data, str): data = data.encode('utf-8')
    FILES[rel] = data


def emit(rel, data):
    """A file with a content hash in its name (immutable caching). Returns its absolute URL path."""
    if isinstance(data, str): data = data.encode('utf-8')
    base, ext = os.path.splitext(rel); name = f'{base}.{sha(data)[:10]}{ext}'; FILES[name] = data; return '/' + name


def cached(key, fn):
    os.makedirs(CACHE, exist_ok=True); p = os.path.join(CACHE, sha(key.encode())[:32])
    if os.path.exists(p): return open(p, 'rb').read()
    d = fn(); open(p, 'wb').write(d); return d


# ---------------------------------------------------------------- fonts: variable fonts limited to the weights used, subset to the glyphs needed, WOFF2
# weights in use (grep of src/styles.css): Sora 300-600 (700 only in the review panel), Inter 400-500. Axis ranges keep a margin.
FONT_SPEC = {'Sora': ('Sora.ttf', {'wght': (300, 700)}, '300 700'), 'Inter': ('Inter.ttf', {'wght': (400, 700)}, '400 700')}
# Arial (Liberation Sans is metric-compatible): average advance of the lowercase letters, ascent and descent, in em. Used to size the fallback so text does not jump when the web font arrives.
ARIAL_AVG = 0.4895


def font_file(fam):
    fn, axes, _ = FONT_SPEC[fam]; path = os.path.join(FONTS, fn)
    def make():
        f = TTFont(path, recalcTimestamp=False)   # without this the saved font carries the build time and the bytes change on every run
        o = subset.Options(); o.flavor = 'woff2'; o.layout_features = ['kern', 'liga', 'calt', 'ccmp', 'locl', 'mark', 'mkmk', 'tnum', 'ss01']; o.notdef_outline = True
        s = subset.Subsetter(o); s.populate(unicodes=UNI); s.subset(f)
        f = instancer.instantiateVariableFont(f, axes)
        b = io.BytesIO(); f.flavor = 'woff2'; f.save(b); return b.getvalue()
    return cached('font|' + fam + '|' + sha(open(path, 'rb').read()) + str(axes) + str(UNI) + fontTools.version, make)


def fallback_css(fam):
    f = TTFont(os.path.join(FONTS, FONT_SPEC[fam][0])); upm = f['head'].unitsPerEm; cmap = f.getBestCmap(); hm = f['hmtx']
    avg = sum(hm[cmap[ord(c)]][0] for c in 'abcdefghijklmnopqrstuvwxyz') / 26 / upm; adj = ARIAL_AVG / avg
    asc, desc = f['hhea'].ascent / upm, -f['hhea'].descent / upm
    return (f"@font-face{{font-family:'{fam} Fallback';src:local('Arial'),local('Helvetica Neue'),local('Liberation Sans');size-adjust:{adj * 100:.2f}%;"
            f"ascent-override:{asc / adj * 100:.2f}%;descent-override:{desc / adj * 100:.2f}%;line-gap-override:0%}}\n")


# ---------------------------------------------------------------- plates: AVIF and WebP at several widths, from the baked originals (extracted unchanged from the reference)
def plates():
    out = {}
    for sid, v in SLOTS.items():
        if v.get('same'): continue
        out[sid] = {}
        for kind, widths in (('d', DW), ('m', MW)):
            orig = open(os.path.join(SRC, 'plates', f'{sid}-{kind}.webp'), 'rb').read(); im = Image.open(io.BytesIO(orig)).convert('RGB'); W, Hh = im.size; assert W == widths[-1], (sid, W)
            out[sid][kind] = {'webp': [], 'avif': []}
            for w in widths:
                h = round(Hh * w / W); rs = im if w == W else im.resize((w, h), Image.LANCZOS)
                if w == W: wd = orig
                else:
                    def mk(rs=rs):
                        b = io.BytesIO(); rs.save(b, 'WEBP', quality=78, method=6); return b.getvalue()
                    wd = cached(f'webp|{sid}|{kind}|{w}|{sha(orig)}|{PIL.__version__}', mk)
                def mka(rs=rs):
                    b = io.BytesIO(); rs.save(b, 'AVIF', quality=52, speed=7); return b.getvalue()
                ad = cached(f'avif|{sid}|{kind}|{w}|{sha(orig)}|{PIL.__version__}', mka)
                out[sid][kind]['webp'].append([w, emit(f'assets/img/{sid}-{kind}-{w}.webp', wd)]); out[sid][kind]['avif'].append([w, emit(f'assets/img/{sid}-{kind}-{w}.avif', ad)])
    return out


# ---------------------------------------------------------------- social preview images: 1200x630 from an existing plate and the wordmark, no new words
class Flat(BasePen):
    def __init__(s): super().__init__(None); s.contours = []; s.cur = None; s.p = (0, 0)
    def _moveTo(s, p): s.cur = [p]; s.contours.append(s.cur); s.p = p
    def _lineTo(s, p): s.cur.append(p); s.p = p
    def _qCurveToOne(s, a, b):
        p0 = s.p
        for i in range(1, 9): t = i / 8; s.cur.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * a[0] + t * t * b[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * a[1] + t * t * b[1]))
        s.p = b
    def _curveToOne(s, a, b, c):
        p0 = s.p
        for i in range(1, 11): t = i / 10; m = 1 - t; s.cur.append((m ** 3 * p0[0] + 3 * m * m * t * a[0] + 3 * m * t * t * b[0] + t ** 3 * c[0], m ** 3 * p0[1] + 3 * m * m * t * a[1] + 3 * m * t * t * b[1] + t ** 3 * c[1]))
        s.p = c
    def _closePath(s): pass
    def _endPath(s): pass


def wordmark_mask(width):
    svg = open(os.path.join(LIB, 'wordmark', 'svg', 'cardinal-wordmark-white.svg')).read()
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]; d = re.search(r' d="([^"]+)"', svg).group(1)
    pen = Flat(); parse_path(d, pen); ss = 4; k = width * ss / vb[2]; w, h = round(width * ss), round(vb[3] * k)
    acc = Image.new('L', (w, h), 0)
    for c in pen.contours:
        m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon([((x - vb[0]) * k, (y - vb[1]) * k) for x, y in c], fill=255); acc = ImageChops.difference(acc, m)   # even-odd: counters stay open
    return acc.resize((round(width), round(h / ss)), Image.LANCZOS)


def og_image(sid):
    base = SLOTS[sid].get('same') or sid; srcp = os.path.join(SRC, 'plates', f'{base}-d.webp')
    def make():
        S = SLOTS[sid]; im = Image.open(srcp).convert('RGB'); W, Hh = im.size
        ch = round(W * 630 / 1200); fy = S['fd'][1]; top = max(0, min(Hh - ch, round(fy * Hh - ch / 2))); im = im.crop((0, top, W, top + ch)).resize((1200, 630), Image.LANCZOS)
        g = Image.new('L', (1, 630)); g.putdata([int(max(0, (y - 250) / 380) ** 1.4 * 205) for y in range(630)]); shade = Image.new('RGB', (1200, 630), (11, 22, 40))
        im = Image.composite(shade, im, g.resize((1200, 630))); wm = wordmark_mask(300); im.paste((255, 255, 255), (64, 630 - 64 - wm.size[1]), wm)
        b = io.BytesIO(); im.save(b, 'JPEG', quality=84, optimize=True); return b.getvalue()
    return emit(f'assets/og/{sid}.jpg', cached(f'{OG_V}|{sid}|{sha(open(srcp, "rb").read())}|{PIL.__version__}|{fontTools.version}', make))


# ---------------------------------------------------------------- routes and metadata (titles and descriptions exactly as the reference builds them from the approved copy)
ROUTES = {'home': {'path': '/', 'title': 'Cardinal · ' + H['tagline'], 'description': H['intro'], 'og': 'hero-a'}}
for k in KEYS: ROUTES['product:' + k] = {'path': f'/products/{k}/', 'title': f'{NAME[k]} · {P[k]["kind"]}', 'description': P[k]['lead'], 'og': k + '-hero'}
ROUTES['contact'] = {'path': '/contact/', 'title': K['heading'] + ' · Cardinal', 'description': K['question'], 'og': 'hero-b'}
ROUTES['privacy'] = {'path': '/privacy/', 'title': K['noticeLink'] + ' · Cardinal', 'description': K['noticeLink'] + '.', 'og': 'about'}
ROUTES['notfound'] = {'path': '/404.html', 'title': PROTO['notFound']['heading'] + ' · Cardinal', 'description': '', 'og': None}
FILEOF = {'home': 'index.html', 'contact': 'contact/index.html', 'privacy': 'privacy/index.html', 'notfound': '404.html', **{'product:' + k: f'products/{k}/index.html' for k in KEYS}}
FIRST = {'home': 'hero-a', **{'product:' + k: k + '-hero' for k in KEYS}}   # the first plate of a route: eager, preloaded
LIGHT_FIRST = {'contact', 'privacy', 'notfound'}   # these pages open on a light section: their static header is the light one
E, EA = X.E, X.EA


def head(route, A):
    R = ROUTES[route]; url = SITE_URL + (R['path'] if route != 'notfound' else '/')
    index = MODE == 'production' and route != 'notfound'
    t = ['<meta charset="utf-8">', '<meta name="viewport" content="width=device-width, initial-scale=1">',
         f'<meta name="robots" content="{"index, follow" if index else "noindex, nofollow"}">', '<meta name="color-scheme" content="dark light">',
         f'<title>{E(R["title"])}</title>', f'<meta name="description" content="{EA(R["description"])}">', f'<link rel="canonical" href="{EA(url)}">']
    if R['og']:
        img = SITE_URL + A['og'][R['og']]; alt = SLOTS[R['og']]['alt']; sn = PROTO['siteName']
        for prop, val in (('og:type', 'website'), ('og:site_name', sn), ('og:title', R['title']), ('og:description', R['description']), ('og:url', url), ('og:image', img), ('og:image:width', '1200'), ('og:image:height', '630'), ('og:image:alt', alt)):
            t.append(f'<meta property="{prop}" content="{EA(val)}">')
        for name, val in (('twitter:card', 'summary_large_image'), ('twitter:title', R['title']), ('twitter:description', R['description']), ('twitter:image', img), ('twitter:image:alt', alt)):
            t.append(f'<meta name="{name}" content="{EA(val)}">')
    t.append('<link rel="icon" href="data:,">')
    t += [f'<link rel="preload" href="{u}" as="font" type="font/woff2" crossorigin>' for u in A['fonts'].values()]
    sid = FIRST.get(route)
    if sid:
        pl = A['plates'][SLOTS[sid].get('same') or sid]; sz = '108vw'
        t.append(f'<link rel="preload" as="image" type="image/avif" media="(max-width:760px)" imagesrcset="{EA(X.srcset(pl["m"]["avif"]))}" imagesizes="{sz}" fetchpriority="high">')
        t.append(f'<link rel="preload" as="image" type="image/avif" media="(min-width:761px)" imagesrcset="{EA(X.srcset(pl["d"]["avif"]))}" imagesizes="{sz}" fetchpriority="high">')
    # the static page is the reduced-motion layout (class rm); this script, the only one that runs before first paint, switches to the enhanced layout
    t.append("<script>!function(r){var c='js';if(matchMedia('(prefers-reduced-motion: reduce)').matches||/[?&]rm=1/.test(location.search))c+=' rm';r.className=c}(document.documentElement)</script>")
    t.append(f'<style>{A["css_critical"]}</style>'); t.append(f'<link rel="stylesheet" href="{A["css_url"]}">')
    return '\n'.join(t)


def page(route, A, view):
    skip = f'<a class="skip" href="#main" data-proposed>{E(PROTO["skip"])}</a>'
    Kc = K if MODE == 'staging' else {**K, 'states': {k: v for k, v in K['states'].items() if k != 'prototype'}}   # production carries no demonstration text at all
    conf = {'keys': KEYS, 'names': NAME, 'topics': TOPIC, 'contact': Kc, 'proto': PROTO, 'mode': MODE, 'site': SITE_URL, 'endpoint': ENDPOINT, 'grain': A['grain'],
            'routes': {r: {'title': v['title'], 'description': v['description'], 'path': v['path']} for r, v in ROUTES.items()}}
    cj = json.dumps(conf, separators=(',', ':'), ensure_ascii=False).replace('</', '<\\/')
    body = (f'<body data-route="{route}">\n{skip}\n{X.header(ctx, route in LIGHT_FIRST)}\n<main id="main" tabindex="-1">\n{view}\n</main>\n{X.footer(ctx)}\n<div class="grain" aria-hidden="true"></div>\n<div class="vt" aria-hidden="true"></div>\n'
            f'<script type="application/json" id="conf">{cj}</script>\n<script src="{A["js_url"]}" defer></script>\n</body>')
    return f'<!DOCTYPE html>\n<html lang="en" class="rm">\n<head>\n{head(route, A)}\n</head>\n{body}\n</html>\n'


def build():
    ctx.n_icon = 0
    A = {}
    A['plates'] = plates(); ctx.plates = A['plates']
    A['og'] = {sid: og_image(sid) for sid in sorted({v['og'] for v in ROUTES.values() if v['og']})}
    A['fonts'] = {fam: emit(f'assets/fonts/{fam.lower()}.woff2', font_file(fam)) for fam in FONT_SPEC}
    ff = ''.join(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{FONT_SPEC[fam][2]};font-display:swap;src:url({A['fonts'][fam]}) format('woff2')}}\n" + fallback_css(fam) for fam in FONT_SPEC)
    css = read('styles.css')
    css = re.sub(r'\bSora,', 'Sora,"Sora Fallback",', css); css = re.sub(r'\bInter,', 'Inter,"Inter Fallback",', css)
    lines = css.split('\n'); cut = next(i for i, l in enumerate(lines) if l.startswith('/* ---------- the portfolio entrance'))   # critical: tokens, base, header, buttons, slots, hero
    A['css_critical'] = ff + TOKENS + '\n' + '\n'.join(lines[:cut]); A['css_url'] = emit('assets/app.css', '\n'.join(lines[cut:]))
    A['js_url'] = emit('assets/app.js', read('app.js'))
    A['grain'] = emit('assets/grain.png', open(os.path.join(SRC, 'plates', 'grain.png'), 'rb').read())
    views = {'home': X.home_view(ctx), 'contact': X.contact_view(ctx), 'privacy': X.privacy_view(ctx), 'notfound': X.notfound_view(ctx), **{'product:' + k: X.product_view(ctx, k) for k in KEYS}}
    for route, view in views.items(): put(FILEOF[route], page(route, A, view))
    # robots, sitemap, headers
    paths = [v['path'] for r, v in ROUTES.items() if r != 'notfound']
    put('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE_URL}{p}</loc></url>\n' for p in paths) + '</urlset>\n')
    put('robots.txt', 'User-agent: *\nDisallow: /\n' if MODE == 'staging' else f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n')
    hdr = ['# Netlify / Cloudflare Pages format. Other hosts: see DEPLOY.md.', '/*', '  X-Content-Type-Options: nosniff', '  Referrer-Policy: strict-origin-when-cross-origin']
    if MODE == 'staging': hdr.append('  X-Robots-Tag: noindex, nofollow')
    for p in ['/', '/products/*', '/contact/', '/privacy/', '/404.html', '/robots.txt', '/sitemap.xml']: hdr += [p, '  Cache-Control: no-cache']
    hdr += ['/assets/*', '  Cache-Control: public, max-age=31536000, immutable']
    put('_headers', '\n'.join(hdr) + '\n')
    # manifest: provenance of the copy, tool versions, and a hash of every file
    md = open(COPY_MD, 'rb').read(); ver = re.search(rb'\*\*(v[\d.]+ \xc2\xb7 [^*]+)\*\*', md).group(1).decode()
    files = {k: {'sha256': sha(v), 'bytes': len(v)} for k, v in sorted(FILES.items())}
    man = {'copySource': {'file': 'docs/proposed/CRD-WEB-002_Website_Copy.md', 'version': ver, 'sha256': sha(md), 'contentJsonSha256': sha(open(os.path.join(SRC, 'content.json'), 'rb').read()),
                          'protoJsonSha256': sha(open(os.path.join(SRC, 'proto.json'), 'rb').read())},
           'settings': {'mode': MODE, 'siteUrl': SITE_URL, 'formEndpoint': ENDPOINT or None},
           'tools': {'python': platform.python_version(), 'pillow': PIL.__version__, 'fonttools': fontTools.version, 'node': 'not used by the build (tests only)'},
           'files': files}
    put('build-manifest.json', json.dumps(man, indent=1, sort_keys=True) + '\n')
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    for rel, data in FILES.items():
        p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(data)
    tot = sum(len(v) for v in FILES.values())
    print(f'built {len(FILES)} files, {tot // 1024} KB -> {OUT}  [mode={MODE} site={SITE_URL} endpoint={ENDPOINT or "(unset: simulator)"}]')


if __name__ == '__main__': build()
