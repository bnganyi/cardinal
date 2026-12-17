"""Builds the vector artwork, PNG exports, palette and manifest for the v1.0 release candidate.
Run: python3 build_release.py   (see README in this folder). Everything is drawn from the Round 3 modules, so the artwork is the approved A1 drawing."""
import csv, hashlib, io, struct, datetime
from rel_common import *
from r2lib import dE

R = RELEASE_DIR
MANIFEST = []          # one dict per delivered file
JOBS = []              # PNG / PDF render jobs
PROV_TRADE = 'Trade accent colour is provisional (olive #68760F) pending the founder\u2019s selection; see trade-colour-comparison/.'
PROV_PROC = 'The name Procurement is provisional (working identity: CARDINAL PROCUREMENT). Strategy is assessing KenTender recognition.'

def reg(path, purpose, background, size, status='Approved', source='', note='', group=''):
    MANIFEST.append(dict(file=path.replace('\\', '/'), group=group or path.split('/')[0], purpose=purpose, background=background, size=size, version=VERSION, status=status, source=source, note=note))

def put(path, text, **kw):
    write(os.path.join(R, path), text); reg(path, **kw)

def svg_sized(svg, w, h):
    """Return svg with explicit pixel width and height on the root element."""
    import re
    head, rest = svg.split('>', 1)
    head = re.sub(r'\s(width|height)="[^"]*"', '', head)
    return f'{head} width="{w}" height="{h}">{rest}'

def png(svg_text, out, w, h, purpose, background, status='Approved', source='', note='', group='', opaque=False):
    JOBS.append(dict(type='png', svg=svg_sized(svg_text, w, h), out=os.path.join(R, out), w=w, h=h))
    reg(out, purpose, background, f'{w}\u00d7{h} px' + (' (opaque)' if opaque else ' (transparent)'), status, source, note, group)

# ------------------------------------------------------------------ colour
def hex2rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def hsl(h):
    import colorsys
    r, g, b = [v / 255 for v in hex2rgb(h)]; hh, l, s = colorsys.rgb_to_hls(r, g, b); return [round(hh * 360), round(s * 100), round(l * 100)]
def naive_cmyk(h):
    r, g, b = [v / 255 for v in hex2rgb(h)]; k = 1 - max(r, g, b)
    if k >= 1: return [0, 0, 0, 100]
    return [round((1 - r - k) / (1 - k) * 100), round((1 - g - k) / (1 - k) * 100), round((1 - b - k) / (1 - k) * 100), round(k * 100)]
def spec(h, **extra):
    d = dict(hex=h.upper(), rgb=list(hex2rgb(h)), hsl=hsl(h), cmyk_starting_point=naive_cmyk(h)); d.update(extra); return d

def palette():
    prod = {}
    for k, label, cat, c in PRODUCTS:
        dk = pcol_dark(k)
        prod[k] = dict(name=label.title(), descriptor=label, category_line=cat,
            on_light=spec(c, contrast_on_white=round(contrast(c, WHITE), 2), contrast_on_mist=round(contrast(c, MIST), 2)),
            on_midnight=spec(dk, contrast_on_midnight=round(contrast(dk, MID), 2)),
            status='provisional' if k in ('trade', 'procurement') else 'approved',
            provisional_reason={'trade': 'Hue open: olive retained as reference; ochre #8B6A00 recommended (see trade-colour-comparison).', 'procurement': 'Name provisional; the colour is approved.'}.get(k))
    status = {k: dict(icon=spec(v['c']), background=spec(v['bg']), text=spec(v['tx']), sample_label=v['label'],
                      rule='Always paired with an icon and text. Operational red is for errors and destructive actions only.') for k, v in STATUS.items()}
    return dict(
        _meta=dict(name='Cardinal palette', version=VERSION, release='Release candidate, pending review', generated=str(datetime.date(2026, 12, 17)),
                   note='Three separate groups: corporate identity, product accents, operational status. Do not mix them. CMYK values are naive conversions to be replaced by the printer\u2019s proof; no physical proof has been checked.'),
        corporate_identity=dict(
            midnight_navy=spec(MID, role='Primary. Wordmark letters, compact A tile, ordinary actions, selection and chart emphasis.'),
            signature_crimson=spec(CRIM, role='Sparse. The first A of the wordmark and the crimson A on white. Never a website panel, hero or button, and never an error colour.', contrast_on_white=round(contrast(CRIM, WHITE), 2)),
            crimson_on_midnight=spec(DK, role='Reversed wordmark and compact A on Midnight (3:1 against Midnight).', contrast_on_midnight=round(contrast(DK, MID), 2)),
            crimson_on_midnight_small=spec(LIFT45, role='Use instead of crimson_on_midnight when the wordmark cap height is under 20 px (4.5:1).', contrast_on_midnight=round(contrast(LIFT45, MID), 2)),
            mist=spec(MIST, role='Light panel background.'), white=spec(WHITE, role='Light background; the A on Midnight.')),
        product_accents=prod, operational_status=status,
        supporting_neutrals=dict(_note='Provisional working neutrals used by the templates and proofs. The application design system will define the final neutral scale.', muted_text=spec('#475467', role='Secondary text'), hairline=spec('#D0D5DD', role='Rules and borders')))

def tokens_css(p):
    L = ['/* Cardinal identity tokens ' + VERSION + ' (release candidate). Generated from palette/cardinal-palette.json. */', ':root {', '  /* corporate identity */']
    c = p['corporate_identity']
    for k, v in c.items(): L.append(f'  --cardinal-{k.replace("_", "-")}: {v["hex"]};')
    L.append('  /* product accents: on light surfaces, then lifted for Midnight */')
    for k, v in p['product_accents'].items():
        L.append(f'  --cardinal-{k}: {v["on_light"]["hex"]};'); L.append(f'  --cardinal-{k}-on-midnight: {v["on_midnight"]["hex"]};')
    L.append('  /* operational status: icon, background, text */')
    for k, v in p['operational_status'].items():
        L += [f'  --status-{k}: {v["icon"]["hex"]};', f'  --status-{k}-bg: {v["background"]["hex"]};', f'  --status-{k}-text: {v["text"]["hex"]};']
    L.append('  /* supporting neutrals (provisional) */'); L += [f'  --cardinal-muted-text: {p["supporting_neutrals"]["muted_text"]["hex"]};', f'  --cardinal-hairline: {p["supporting_neutrals"]["hairline"]["hex"]};']
    L.append('}'); return '\n'.join(L) + '\n'

# ------------------------------------------------------------------ artwork builders
def wm(treat='a1', fg=MID, acc=CRIM, pad=0, title='Cardinal'): return wordmark_svg(treat, fg=fg, acc=acc, pad=pad, title=title)
def aspect(svg):
    import re
    m = re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', svg); return float(m.group(1)) / float(m.group(2))

def tile_svg(inner, bg, rx=22.4, title='Cardinal'): return tile(inner, bg, None, rx=rx, title=title)
def scaled(inner, k):   # scale about the tile centre (safe-zone use)
    return f'<g transform="translate(50 50) scale({k}) translate(-50 -50)">{inner}</g>'
def tile_bg(bg): return f'<rect width="100" height="100" fill="{bg}"/>'

def product_inner(key):
    i = {g[2]: n for n, g in enumerate(GLYPHS) if g[2]}[key]; return glyph_svg(GLYPHS[i][1](), WHITE)
def corp_inner(fg=WHITE, acc=None, treat='mono'): return corp_a_svg(fg, acc, treat)
def small_a_inner(fg=WHITE): return small_a_svg(fg)
ICONS = {'corporate': dict(bg=MID, inner=lambda: corp_inner(WHITE), name='Cardinal')}
for k, label, _, c in PRODUCTS: ICONS[k] = dict(bg=c, inner=(lambda k=k: product_inner(k)), name='Cardinal ' + label.title())
def icon_svg(key, rx=22.4, k=1.0, bleed=False, fg=None):
    d = ICONS[key]; inner = d['inner']() if fg is None else fg
    inner = scaled(inner, k) if k != 1 else inner
    base = tile_bg(d['bg']) if bleed else f'<rect width="100" height="100" rx="{rx}" fill="{d["bg"]}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{d["name"]}">{base}{inner}</svg>'
def glyph_only(key, fg=WHITE):
    inner = glyph_svg(GLYPHS[{g[2]: n for n, g in enumerate(GLYPHS) if g[2]}[key]][1](), fg) if key != 'corporate' else corp_a_svg(fg)
    return inner
def icon_foreground(key, k=0.8, mono=False):
    inner = glyph_only(key, WHITE if mono or True else WHITE)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{ICONS[key]["name"]}">{scaled(inner, k)}</svg>'
def lockup(key, mode='light', small=False, neutral=False, mono=None, lifted=False):
    """mode 'light'|'dark'. small: Sora Regular descriptor (cap height under 12 px). neutral: one-colour wordmark (Midnight, or white on dark) with the
    accent descriptor. lifted: full-colour reversed with the 4.5:1 crimson #CD5E74 and the Light descriptor (cap height 12 to 19 px)."""
    face = SORA_R if small else None
    if mono: return lockup_svg(key, 'mono', fg=mono, acc=mono, dcol=mono, face=face)
    if mode == 'light': return lockup_svg(key, 'a1', fg=MID, acc=CRIM, dcol=PCOL[key], face=face, wm_neutral=neutral)
    return lockup_svg(key, 'a1', fg=WHITE, acc=(LIFT45 if (small or lifted) else DK), dcol=pcol_dark(key), face=face, wm_neutral=neutral)

def ico(entries):
    """entries: list of (size, png_bytes). PNG-encoded ICO."""
    n = len(entries); out = struct.pack('<HHH', 0, 1, n); off = 6 + 16 * n; body = b''
    for s, data in entries:
        out += struct.pack('<BBBBHHII', s % 256, s % 256, 0, 0, 1, 32, len(data), off + len(body)); body += data
    return out + body
