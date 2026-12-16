"""Round 3: product family. Glyph DSL (one drawing -> svg and raster), product colours, lockups, app tiles."""
import math, itertools, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from r3_mark import *
from r2lib import rgb, hexc, mix, contrast, hue, hdist, lift, sink, STATUS, WHITE
import numpy as np
from PIL import Image, ImageDraw

_u = itertools.count(1)
def uid(p='g'): return f"{p}{next(_u)}"

# ============================================================ product colours (deep, >= 4.5:1 on white; hue kept clear of the status set)
PRODUCTS = [  # key, label, category line, colour
    ('people',      'PEOPLE',      'Workforce',               '#0B7285'),
    ('accord',      'ACCORD',      'Membership',              '#8E2B70'),
    ('connect',     'CONNECT',     'Payments',                '#4F3FC9'),
    ('trade',       'TRADE',       'Commerce',                '#68760F'),
    ('procurement', 'PROCUREMENT', 'Tendering',               '#3C7A2A'),
]
PCOL = {k: c for k, _, _, c in PRODUCTS}
PLABEL = {k: l for k, l, _, _ in PRODUCTS}
def pcol_dark(k, bg=MID): return lift(PCOL[k], bg, 4.5)

# ============================================================ glyph DSL: list of ('+'|'-', shape)
def disc(cx, cy, r): return ('d', cx, cy, r)
def rect(x, y, w, h): return ('r', x, y, w, h)
def poly(*pts): return ('p', pts)
def arcpoly(cx, cy, ro, ri, a0, a1, n=48):
    """annular sector (degrees, 0 = east, clockwise on screen); ri=0 gives a pie slice / half disc."""
    pts = [(cx + ro * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ro * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    if ri > 0: pts += [(cx + ri * math.cos(math.radians(a1 + (a0 - a1) * i / n)), cy + ri * math.sin(math.radians(a1 + (a0 - a1) * i / n))) for i in range(n + 1)]
    else: pts += [(cx, cy)]
    return ('p', tuple(pts))

def _svg_shape(s, fill):
    k = s[0]
    if k == 'd': return f'<circle cx="{f(s[1])}" cy="{f(s[2])}" r="{f(s[3])}" fill="{fill}"/>'
    if k == 'r': return f'<rect x="{f(s[1])}" y="{f(s[2])}" width="{f(s[3])}" height="{f(s[4])}" fill="{fill}"/>'
    return f'<polygon points="{" ".join(f"{f(a)},{f(b)}" for a, b in s[1])}" fill="{fill}"/>'

def glyph_svg(ops, fg):
    """Draw ops in a 100 box in colour fg; subtractive ops become real holes (mask)."""
    if not any(o == '-' for o, _ in ops):
        return ''.join(_svg_shape(s, fg) for o, s in ops)
    i = uid('k')
    m = f'<mask id="{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100"><rect width="100" height="100" fill="#000"/>'
    m += ''.join(_svg_shape(s, '#fff' if o == '+' else '#000') for o, s in ops) + '</mask>'
    return m + f'<rect width="100" height="100" fill="{fg}" mask="url(#{i})"/>'

def glyph_raster(ops, n=100):
    im = Image.new('L', (n, n), 0); d = ImageDraw.Draw(im); k = n / 100.0
    for o, s in ops:
        c = 255 if o == '+' else 0
        if s[0] == 'd': d.ellipse([(s[1] - s[3]) * k, (s[2] - s[3]) * k, (s[1] + s[3]) * k, (s[2] + s[3]) * k], fill=c)
        elif s[0] == 'r': d.rectangle([s[1] * k, s[2] * k, (s[1] + s[3]) * k - 1, (s[2] + s[4]) * k - 1], fill=c)
        else: d.polygon([(a * k, b * k) for a, b in s[1]], fill=c)
    return np.array(im) > 127

# the corporate A as ops (identical geometry to the wordmark's A, centred in the 100 box)
def corp_a_ops(scale=0.58):
    polys, Wa = a_polys(FINAL_A, 100)
    H = CAP; s = scale * 100 / max(Wa, H)
    ox = 50 - Wa * s / 2; oy = 50 + H * s / 2
    return [('+', ('p', tuple((ox + x * s, oy - y * s) for x, y in P))) for P in polys]

# ============================================================ glyphs on one construction: 56-unit safe zone, 14-unit minimum feature,
# flat terminals, 6-unit gaps, 90 and 45 degree angles only (the A's slant is the one exception and it is reserved for the corporate A)
def person():
    return [('+', disc(50, 34, 13)), ('+', arcpoly(50, 80, 29, 0, 180, 360))]
def split_disc():          # Accord
    return [('+', arcpoly(46, 50, 30, 0, 90, 270)), ('+', arcpoly(54, 50, 30, 0, -90, 90))]
def transfer():            # Connect
    return [('+', rect(20, 34, 38, 12)), ('+', poly((56, 24), (80, 40), (56, 56))),
            ('+', rect(42, 54, 38, 12)), ('+', poly((44, 44), (20, 60), (44, 76)))]
def steps():               # Trade
    return [('+', poly((22, 78), (22, 58), (42, 58), (42, 42), (62, 42), (62, 26), (80, 26), (80, 78)))]
def document():            # Procurement
    return [('+', poly((26, 20), (58, 20), (76, 38), (76, 80), (26, 80))),
            ('-', poly((58, 20), (58, 38), (76, 38))), ('-', rect(37, 54, 28, 6)), ('-', rect(37, 66, 18, 6))]

def ledger():  return [('+', rect(22, 24, 56, 14)), ('+', rect(22, 44, 40, 14)), ('+', rect(22, 64, 24, 14))]
def insight(): return [('+', disc(50, 50, 30)), ('-', poly((50, 50), (50, 10), (90, 10), (90, 50)))]
def grid3():   return [('+', rect(22, 22, 26, 26)), ('+', rect(52, 22, 26, 26)), ('+', rect(22, 52, 26, 26))]
def hexa():    return [('+', poly((50, 18), (78, 34), (78, 66), (50, 82), (22, 66), (22, 34))), ('-', rect(22, 47, 56, 6))]
def slash():   return [('+', poly((22, 78), (46, 22), (62, 22), (38, 78))), ('+', disc(70, 70, 10))]
def diamond(): return [('+', poly((50, 16), (84, 50), (50, 84), (16, 50))), ('-', poly((50, 36), (64, 50), (50, 64), (36, 50)))]
def shield():  return [('+', poly((50, 18), (78, 28), (76, 56), (50, 82), (24, 56), (22, 28))), ('-', rect(47, 34, 6, 30))]
def ring():    return [('+', arcpoly(50, 50, 30, 16, 0, 360, 72))]
def wheels():  return [('+', disc(36, 56, 18)), ('+', disc(68, 46, 12))]
def cross():   return [('+', rect(40, 20, 20, 60)), ('+', rect(20, 40, 60, 20))]
def hill():    return [('+', poly((20, 78), (20, 62), (44, 40), (62, 54), (80, 36), (80, 78))), ('+', disc(34, 28, 9))]
def calendar():return [('+', rect(22, 24, 56, 54)), ('-', rect(30, 42, 14, 10)), ('-', rect(56, 42, 14, 10)), ('-', rect(30, 60, 14, 10)), ('+', rect(30, 14, 8, 14)), ('+', rect(62, 14, 8, 14))]
def c_open():  return [('+', rect(20, 22, 60, 42)), ('+', poly((30, 64), (30, 84), (52, 64))), ('-', disc(36, 43, 5)), ('-', disc(50, 43, 5)), ('-', disc(64, 43, 5))]
def nested():  return [('+', arcpoly(50, 74, 32, 20, 180, 360)), ('+', arcpoly(50, 74, 14, 0, 180, 360))]
def stack():   return [('+', poly((50, 20), (80, 34), (50, 48), (20, 34))), ('+', poly((20, 46), (50, 60), (80, 46), (80, 56), (50, 70), (20, 56))), ('+', poly((20, 68), (50, 82), (80, 68), (80, 78), (50, 92), (20, 78)))]

GLYPHS = [  # name, fn, product key or None
    ('People', person, 'people'), ('Accord', split_disc, 'accord'), ('Connect', transfer, 'connect'),
    ('Trade', steps, 'trade'), ('Procurement', document, 'procurement'),
    ('Ledger', ledger, None), ('Insight', insight, None), ('Projects', grid3, None), ('Inventory', hexa, None),
    ('Logistics', slash, None), ('Learning', diamond, None), ('Compliance', shield, None), ('Assets', ring, None),
    ('Fleet', wheels, None), ('Care', cross, None), ('Land', hill, None), ('Events', calendar, None),
    ('Support', c_open, None), ('Identity', nested, None), ('Archive', stack, None),
]

# ============================================================ icons
def tile(inner, bg, size=None, rx=22.4, cls='', title=''):
    sz = f'width="{size}" height="{size}" ' if size else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="{cls}" viewBox="0 0 100 100" {sz}role="img" aria-label="{title}">'
            f'<rect width="100" height="100" rx="{rx}" fill="{bg}"/>{inner}</svg>')

def product_icon(i, size=None, bg=None, fg=WHITE):
    name, fn, key = GLYPHS[i]
    return tile(glyph_svg(fn(), fg), bg or (PCOL[key] if key else '#475467'), size, title=name)

def corp_icon(size=None, treat='mono', bg=MID, fg=WHITE, acc=None):
    """The corporate A as an app icon. One drawing, identical geometry to the wordmark's A."""
    return tile(corp_a_svg(fg, acc, treat), bg, size, title='Cardinal')

def corp_a_svg(fg, acc=None, treat='mono', scale=0.58):
    ops = corp_a_ops(scale)
    if treat == 'mono' or not acc: return glyph_svg(ops, fg)
    if treat == 'full': return glyph_svg(ops, acc)
    if treat == 'tip':    # top 27% in the accent
        polys, Wa = a_polys(FINAL_A, 100); H = CAP; s = scale * 100 / max(Wa, H); ox = 50 - Wa * s / 2; oy = 50 + H * s / 2
        base = glyph_svg(ops, fg)
        yc = H * 0.73; tip = ''
        for P in polys:
            (x0, _), (x1, _), (xt1, _), (xt0, _) = P; t = yc / H
            a = x0 + (xt0 - x0) * t; b = x1 + (xt1 - x1) * t
            tip += f'<polygon points="{f(ox + a*s)},{f(oy - yc*s)} {f(ox + b*s)},{f(oy - yc*s)} {f(ox + xt1*s)},{f(oy - H*s)} {f(ox + xt0*s)},{f(oy - H*s)}" fill="{acc}"/>'
        return base + tip
    return glyph_svg(ops, fg)

# ============================================================ lockups: CARDINAL + hairline + descriptor
SORA_L = Face("Sora.ttf", {"wght": 300})
SORA_R = Face("Sora.ttf", {"wght": 400})

def lockup_svg(key, treat='a1', fg=MID, acc=CRIM, dcol=None, face=None, h=None, w=None, divider=True, wm_neutral=False, cls=''):
    """CARDINAL | DESCRIPTOR. The wordmark geometry never changes. Descriptor: Sora Light capitals, 0.2 em tracking, 60% of the cap height."""
    wd = final_word(); H = wd.H
    dcol = dcol or PCOL[key]
    face = face or SORA_L
    inner = treated(wd, 'mono' if wm_neutral else treat, fg, acc)
    g = 0.62 * H; x = wd.W + g
    out = inner
    if divider:
        out += f'<rect x="{f(x)}" y="{f(H*0.04)}" width="1.7" height="{f(H*0.92)}" fill="{fg}" opacity=".28"/>'; x += 1.7 + g
    capH = H * 0.60; size = capH / face.cap
    r = face.run(PLABEL[key], size, tracking=0.2, x0=0, y0=0)
    out += f'<path d="{r["d"]}" fill="{dcol}" transform="translate({f(x)} {f(H/2 + capH/2)})"/>'
    W = x + r['width']
    sz = (f'height="{h}" ' if h else '') + (f'width="{w}" ' if w else '')
    return f'<svg xmlns="http://www.w3.org/2000/svg" class="{cls}" viewBox="0 0 {f(W)} {f(H)}" {sz}role="img" aria-label="Cardinal {PLABEL[key].title()}">{out}</svg>', W, H

if __name__ == '__main__':
    print('white  mid   hdist(error,warn,success,info)  dark4.5')
    for k, l, _, c in PRODUCTS:
        print(f'{l:12s} {c} white {contrast(c, WHITE):.2f} mist {contrast(c, "#F3F6FA"):.2f} hue {hue(c):.0f} ',
              {s: round(hdist(c, v["c"])) for s, v in STATUS.items()}, pcol_dark(k), f'{contrast(pcol_dark(k), MID):.2f}')
    # silhouette similarity
    R = [glyph_raster(g[1]()) for g in GLYPHS]; A = glyph_raster(corp_a_ops())
    worst = []
    for i, j in itertools.combinations(range(len(R)), 2):
        iou = (R[i] & R[j]).sum() / max(1, (R[i] | R[j]).sum()); worst.append((iou, GLYPHS[i][0], GLYPHS[j][0]))
    worst.sort(reverse=True); print('closest pairs', [(round(a, 2), b, c) for a, b, c in worst[:6]])
    print('vs corporate A', sorted([(round((R[i] & A).sum() / max(1, (R[i] | A).sum()), 2), GLYPHS[i][0]) for i in range(len(R))], reverse=True)[:5])
