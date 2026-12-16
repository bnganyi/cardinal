"""Round 2 monochrome identity studies. Every symbol is drawn in a 100x100 box, one colour, real negative space (masks)."""
import math, itertools, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "build"))
from geom import f
from capword import Cap
from typeset import Face

_n = itertools.count(1)
def uid(p='m'): return f"{p}{next(_n)}"

SORA = Face("Sora.ttf", {"wght": 500})

def masked(fg, white_shapes, black_shapes, box=(0, 0, 100, 100)):
    """white_shapes drawn solid, then black_shapes knocked out. Shapes are svg element strings using fill placeholders."""
    i = uid('k')
    x, y, w, h = box
    m = (f'<mask id="{i}" maskUnits="userSpaceOnUse" x="{x}" y="{y}" width="{w}" height="{h}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#000"/>'
         + white_shapes.replace('FILL', '#fff') + black_shapes.replace('FILL', '#000') + '</mask>')
    return m + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fg}" mask="url(#{i})"/>'

def poly(pts, fill='FILL', extra=''):
    return f'<polygon points="{" ".join(f"{f(a)},{f(b)}" for a, b in pts)}" fill="{fill}" {extra}/>'

# ============================================================================ symbols (fg colour only)
def ringC(cx, cy, Ro, w, capang=40, cut='radial'):
    Ri = Ro - w; th = math.radians(capang)
    if cut == 'radial':
        o_t = (cx + Ro*math.cos(th), cy - Ro*math.sin(th)); o_b = (o_t[0], 2*cy - o_t[1])
        i_t = (cx + Ri*math.cos(th), cy - Ri*math.sin(th)); i_b = (i_t[0], 2*cy - i_t[1])
    else:  # vertical
        x = cx + Ro*math.cos(th); yo = math.sqrt(Ro**2 - (x-cx)**2); yi = math.sqrt(max(Ri**2 - (x-cx)**2, 0))
        o_t, o_b, i_t, i_b = (x, cy-yo), (x, cy+yo), (x, cy-yi), (x, cy+yi)
    return (f"M{f(o_t[0])} {f(o_t[1])} A{f(Ro)} {f(Ro)} 0 1 0 {f(o_b[0])} {f(o_b[1])} L{f(i_b[0])} {f(i_b[1])} "
            f"A{f(Ri)} {f(Ri)} 0 1 1 {f(i_t[0])} {f(i_t[1])} Z")

def M1(fg):   # C cut out of a tile
    s = '<rect x="4" y="4" width="92" height="92" rx="22" fill="FILL"/>'
    return masked(fg, s, f'<path d="{ringC(47, 50, 32, 15, 36)}" fill="FILL"/>')

def M2(fg):   # slab C: half-disc with a slot counter
    d = "M84 6 H54 A44 44 0 0 0 54 94 H84 V72 H56 A22 22 0 0 1 56 28 H84 Z"
    return f'<path d="{d}" fill="{fg}"/>'

def M3(fg):   # ring C with a pin in its opening
    return (f'<path d="{ringC(44, 50, 42, 14, 40)}" fill="{fg}"/>'
            f'<circle cx="86" cy="50" r="8" fill="{fg}"/>')

def R1(fg):   # folded bird: three facets
    return (f'<polygon points="5,58 50,32 50,86" fill="{fg}"/>'
            f'<polygon points="56,27 95,5 74,60 56,60" fill="{fg}"/>'
            f'<polygon points="56,67 74,67 56,92" fill="{fg}"/>')

def R2(fg):   # faceted head: beak, crest, one eye
    pts = "4,63 29,49 51,37 91,4 73,55 91,95 33,95 29,76"
    return (f'<polygon points="{pts}" fill="{fg}"/>')

def R3(fg):   # crest in negative: a disc and one long cut
    s = '<circle cx="50" cy="50" r="46" fill="FILL"/>'
    cut = '<path d="M30 70 C48 62 74 40 98 4 L104 10 C84 52 60 82 40 90 Z" fill="FILL"/>'
    return masked(fg, s, cut)

def O1(fg):   # two summits: one apex, one step
    return (f'<polygon points="6,94 47,94 47,6" fill="{fg}"/>'
            f'<polygon points="53,94 94,94 53,34" fill="{fg}"/>')

def O2(fg):   # needle: one kite, half solid, half line
    s = '<polygon points="50,3 70,58 50,97 30,58" fill="FILL"/>'
    cut = '<polygon points="53,17 63,57 53,83" fill="FILL"/>'
    return masked(fg, s, cut)

def O3(fg):   # the open A: one chevron
    w = 17
    d = f"M6 94 L{6+w} 94 L50 30 L{94-w} 94 L94 94 L50 8 Z"
    return f'<path d="{d}" fill="{fg}"/>'

def I1(fg):   # hinge: the open A with its pin
    w = 17
    d = f"M6 94 L{6+w+1} 94 L50 36 L{94-w-1} 94 L94 94 L50 8 Z"
    return f'<path d="{d}" fill="{fg}"/><circle cx="50" cy="74" r="11" fill="{fg}"/>'

def I2(fg):   # two leaves on a pin: a lower leaf, an upper leaf turned 30 degrees about the pin
    leaf = lambda a: (f'<g transform="rotate({a} 50 78)"><rect x="43" y="10" width="14" height="68" fill="{fg}"/></g>')
    return leaf(-34) + leaf(34) + f'<circle cx="50" cy="78" r="11" fill="{fg}"/>'

def I3(fg):   # arch with its keystone
    d = "M12 94 V50 A38 38 0 0 1 88 50 V94 H70 V50 A20 20 0 0 0 30 50 V94 Z"
    return f'<path d="{d}" fill="{fg}"/><circle cx="50" cy="52" r="9" fill="{fg}"/>'

def sora_word(fg, tracking=0.2, S=100):
    r = SORA.run("CARDINAL", S, tracking=tracking); b = r['bbox']
    w = b[2] - b[0]; h = b[3] - b[1]
    return f'<path d="{r["d"]}" fill="{fg}" transform="translate({f(-b[0])} {f(-b[1])})"/>', w, h

WORDS = {
    'W1': ('Constructed caps', dict(w=11.5, track=.17)),
    'W2': ('Open A', dict(w=11.5, track=.17, abar=False)),
    'W3': ('Dense caps', dict(w=14.5, track=.075, wc=.9, wa=.9, wd=.92, wn=.92, wr=.92)),
    'W4': ('Light caps', dict(w=7.2, track=.24)),
}
def cap_word(wid, fg):
    c = Cap(**WORDS[wid][1]); return c.build(fg)

def cap_C(wid, fg):
    """The word's own C, for the compact icon."""
    c = Cap(**WORDS[wid][1]); parts, wid_, *_ = c.C()
    return ''.join(f'<path d="{d}" fill="{fg}" fill-rule="{r}"/>' for d, r in parts), wid_, c.H


# ============================================================================ Sora-based bespoke wordmarks

SYMS = {  # id: (family, short name, fn)
    'M1': ('2', 'Tile C', M1), 'M2': ('2', 'Slab C', M2), 'M3': ('2', 'C and pin', M3),
    'R1': ('3', 'Folded bird', R1), 'R2': ('3', 'Faceted head', R2), 'R3': ('3', 'Crest in negative', R3),
    'O1': ('4', 'Two summits', O1), 'O2': ('4', 'Needle', O2), 'O3': ('4', 'Open A', O3),
    'I1': ('5', 'Hinge pin', I1), 'I2': ('5', 'Two leaves', I2), 'I3': ('5', 'Arch and keystone', I3),
}

# ============================================================================ Sora-based bespoke wordmarks
def _circle(cx, cy, r): return f"M{f(cx-r)} {f(cy)} a{f(r)} {f(r)} 0 1 0 {f(2*r)} 0 a{f(r)} {f(r)} 0 1 0 {f(-2*r)} 0 Z"

def sora_custom(fg, a='plain', i='plain', tracking=0.2, S=100, acc=None):
    """Sora Medium CARDINAL with bespoke A and/or I. a: plain|open|pin   i: plain|dot.  acc = colour of the pin / dot."""
    r = SORA.run("CARDINAL", S, tracking=tracking)
    H = SORA.cap * S; wI = 12.0 * S / 100
    parts = []; accs = []; bb = [1e9, 1e9, -1e9, -1e9]
    for name, x, adv in r['glyphs']:
        if name == 'A' and a != 'plain':
            gb = SORA.glyph_bounds('A', S); x0 = x + gb[0]; Wa = gb[2] - gb[0]; cx = x0 + Wa / 2; t = wI * 0.46
            slant = math.atan2(Wa / 2 - t, H); wl = wI / math.cos(slant)
            parts.append(f"M{f(x0)} {f(H)} L{f(x0+wl)} {f(H)} L{f(cx+t)} 0 L{f(cx-t)} 0 Z")
            parts.append(f"M{f(x0+Wa-wl)} {f(H)} L{f(x0+Wa)} {f(H)} L{f(cx+t)} 0 L{f(cx-t)} 0 Z")
            if a == 'pin': accs.append(_circle(cx, H * 0.70, wI * 0.70))
            bb[0] = min(bb[0], x0); bb[2] = max(bb[2], x0 + Wa)
        elif name == 'I' and i == 'dot':
            gb = SORA.glyph_bounds('I', S); xs = x + gb[0]
            parts.append(SORA.glyph_path('I', S, x, H))
            rr = wI * 0.64; cy = -(wI * 0.5 + rr)
            accs.append(_circle(xs + wI / 2, cy, rr)); bb[1] = min(bb[1], cy - rr)
            bb[0] = min(bb[0], xs); bb[2] = max(bb[2], xs + wI)
        else:
            parts.append(SORA.glyph_path(name, S, x, H))
            gb = SORA.glyph_bounds(name, S); bb[0] = min(bb[0], x + gb[0]); bb[2] = max(bb[2], x + gb[2])
    top = min(0, bb[1]) if bb[1] < 1e8 else 0
    w = bb[2] - bb[0]
    tr = f'translate({f(-bb[0])} {f(-top)})'
    out = f'<path d="{" ".join(parts)}" fill="{fg}" transform="{tr}"/>'
    if accs: out += f'<path d="{" ".join(accs)}" fill="{acc or fg}" transform="{tr}"/>'
    return out, w, H - top

def lam(fg, acc=None, bar=True):
    """The compact mark: the open A and its pin, in a 100 box."""
    w = 17
    d = f"M6 94 L{6+w+1} 94 L50 36 L{94-w-1} 94 L94 94 L50 8 Z"
    return f'<path d="{d}" fill="{fg}"/><circle cx="50" cy="74" r="11" fill="{acc or fg}"/>'


HANKEN = Face("HankenGrotesk.ttf", {"wght": 600})
def lower_word(fg, acc=None, S=100):
    """W5: lowercase cardinal, tight, with a square tittle."""
    r = HANKEN.run("cardınal", S, tracking=-0.012)
    xh = HANKEN.xh * S
    d = r['d']; b = r['bbox']
    # find the dotless i glyph (5th) for tittle placement
    name, x, adv = r['glyphs'][4]
    gb = HANKEN.glyph_bounds(name, S); xs = x + gb[0]; sw = gb[2] - gb[0]
    base = 0.0
    top_i = -(gb[3])        # y of top of the stem (svg coords: baseline y0 = 0)
    side = sw * 1.02
    tit = f'M{f(xs)} {f(top_i - side*0.55 - side)} h{f(side)} v{f(side)} h{f(-side)} Z'
    top = min(b[1], top_i - side * 1.55)
    inner = f'<g transform="translate({f(-b[0])} {f(-top)})"><path d="{d}" fill="{fg}"/><path d="{tit}" fill="{acc or fg}"/></g>'
    return inner, b[2] - b[0], b[3] - top
