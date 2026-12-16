"""Round 3 wordmark engine.
CARDINAL in Sora Medium with a drawn open A (no crossbar), optically spaced by a measured, depth-limited area gap.
Everything is outlined paths, so nothing depends on installed fonts."""
import math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'round2')); sys.path.insert(0, os.path.join(HERE, '..', 'build'))
import numpy as np
from PIL import Image, ImageDraw
from fontTools.pens.basePen import BasePen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from geom import f
from typeset import Face

SORA = Face("Sora.ttf", {"wght": 500})
CAP = 73.0          # cap height at S=100
STEM = 12.0         # Sora Medium vertical stem at S=100
WORD = "CARDINAL"

# ----------------------------------------------------------------- flattening (for measuring only)
class _Flat(BasePen):
    def __init__(self, gs, s, ox=0.0):
        super().__init__(gs); self.s = s; self.ox = ox; self.contours = []; self.cur = None
    def _moveTo(self, p): self.cur = [(p[0] * self.s + self.ox, p[1] * self.s)]
    def _lineTo(self, p): self.cur.append((p[0] * self.s + self.ox, p[1] * self.s))
    def _curveToOne(self, a, b, c):
        p0 = (self.cur[-1][0], self.cur[-1][1]); a = (a[0] * self.s + self.ox, a[1] * self.s); b = (b[0] * self.s + self.ox, b[1] * self.s); c = (c[0] * self.s + self.ox, c[1] * self.s)
        for i in range(1, 17):
            t = i / 16; u = 1 - t
            self.cur.append((u**3 * p0[0] + 3 * u * u * t * a[0] + 3 * u * t * t * b[0] + t**3 * c[0],
                             u**3 * p0[1] + 3 * u * u * t * a[1] + 3 * u * t * t * b[1] + t**3 * c[1]))
    def _closePath(self):
        if self.cur: self.contours.append(self.cur); self.cur = None
    _endPath = _closePath

def sora_contours(name, S=100):
    pen = _Flat(SORA.gs, S / SORA.upem); SORA.gs[name].draw(pen); return pen.contours

# ----------------------------------------------------------------- the drawn A
class AParams:
    """width: outer width as a fraction of Sora's A; leg: perpendicular leg thickness in Sora stems;
    apex: flat apex width in stems; spread: nothing yet."""
    def __init__(self, width=1.0, leg=1.0, apex=0.92, name='A'):
        self.width, self.leg, self.apex, self.name = width, leg, apex, name

R2_A = AParams(1.0, 1.0, 0.92, 'Round 2')

def a_polys(P, S=100, x0=0.0):
    """Two same-orientation leg polygons (avoids winding cancellation at the apex). Origin = ink left edge at x0."""
    k = S / 100.0
    H = CAP * k; stem = STEM * k
    Wa = (74.2 - 2.3) * k * P.width
    cx = x0 + Wa / 2; t = stem * P.apex / 2
    slant = math.atan2(Wa / 2 - t, H); wl = stem * P.leg / math.cos(slant)
    L = [(x0, 0), (x0 + wl, 0), (cx + t, H), (cx - t, H)]          # y up
    Rg = [(x0 + Wa - wl, 0), (x0 + Wa, 0), (cx + t, H), (cx - t, H)]
    # same orientation: make the right leg run (x0+Wa-wl,0)->(x0+Wa,0)->(cx+t,H)->(cx-t,H): CCW like the left leg
    return [L, Rg], Wa

# ----------------------------------------------------------------- glyph records with ink extents
class G:
    def __init__(self, ch, contours, xmin, xmax, kind, a_params=None):
        self.ch, self.contours, self.xmin, self.xmax, self.kind, self.a = ch, contours, xmin, xmax, kind, a_params
        self.w = xmax - xmin

def glyphs(P, S=100):
    out = []
    for ch in WORD:
        if ch == 'A':
            polys, Wa = a_polys(P, S, 0.0)
            out.append(G('A', polys, 0.0, Wa, 'A', P))
        else:
            cs = sora_contours(ch, S)
            xs = [p[0] for c in cs for p in c]
            out.append(G(ch, cs, min(xs), max(xs), 'sora'))
    return out

# ----------------------------------------------------------------- raster profile (even-odd per contour)
RES = 6   # px per unit
def _raster(g, S=100):
    H = int(math.ceil(CAP * S / 100 * RES)); W = int(math.ceil((g.xmax - g.xmin + 4) * RES))
    img = np.zeros((H, W), dtype=bool)
    for c in g.contours:
        im = Image.new('1', (W, H), 0); d = ImageDraw.Draw(im)
        d.polygon([((x - g.xmin + 2) * RES, H - y * RES) for x, y in c], fill=1)
        img ^= np.array(im, dtype=bool)
    return img

def profile(g, S=100):
    """right and left ink extents per row (in units from the glyph's own ink-left edge), rows bottom->top."""
    img = _raster(g, S); H, W = img.shape
    left = np.full(H, np.nan); right = np.full(H, np.nan)
    for y in range(H):
        xs = np.nonzero(img[y])[0]
        if len(xs):
            left[H - 1 - y] = xs[0] / RES - 2; right[H - 1 - y] = (xs[-1] + 1) / RES - 2
    return left, right

def clamp_gap(gl, gr, depth, S=100):
    """mean horizontal gap between the right edge of gl and the left edge of gr when their ink boxes touch (zero offset),
    with each profile clamped to `depth` units from its extreme (the usual depth-limited area measure)."""
    _, rL = profile(gl, S); lR, _ = profile(gr, S)
    rmax = np.nanmax(rL); lmin = np.nanmin(lR)
    rL = np.where(np.isnan(rL), rmax - depth, np.maximum(rL, rmax - depth))
    lR = np.where(np.isnan(lR), lmin + depth, np.minimum(lR, lmin + depth))
    # gap row = (gl.w + offset_between_ink_boxes + lR) - rL ; with ink boxes abutting offset = 0 and lR measured from gr's left edge
    return float(np.mean((gl.w + lR) - rL)), float(rmax), float(lmin)

def layout(gl_list, S=100, target=None, depth=None, pair_adj=None, ref=('I', 'N')):
    """Return x origins (ink-left) for each glyph so every neighbour pair has the same clamped area gap.
    target defaults to the I-N stem pair measured with the same method. pair_adj: {index: extra units}."""
    k = S / 100.0; depth = depth if depth is not None else 0.22 * CAP * k
    gi = next(g for g in gl_list if g.ch == ref[0]); gn = next(g for g in gl_list if g.ch == ref[1])
    # stem pair at the Round 2 tracking (20 units + sidebearings) gives the reference gap
    ref_gap = (gn.xmin - 0) + (SORA.run('I', S)['width'] - gi.xmax) + 0.2 * S if target is None else target
    xs = [0.0]
    for i in range(len(gl_list) - 1):
        gl, gr = gl_list[i], gl_list[i + 1]
        mean_gap, _, _ = clamp_gap(gl, gr, depth, S)       # gap if ink boxes abut
        off = ref_gap - mean_gap                            # shift to reach target
        off += (pair_adj or {}).get(i, 0.0) * k
        xs.append(xs[-1] + gl.w + off)
    return xs, ref_gap

def min_ink_gaps(word, S=100):
    """Closest horizontal approach between neighbouring glyphs (units), the number that matters for print registration."""
    out = []
    for i in range(len(word.gl) - 1):
        gl, gr = word.gl[i], word.gl[i + 1]
        _, rL = profile(gl, S); lR, _ = profile(gr, S)
        gap = (word.xs[i + 1] + lR) - (word.xs[i] + rL)      # per row, both measured from each glyph's own ink-left
        out.append((gl.ch + gr.ch, float(np.nanmin(gap))))
    return out

def pair_gaps(gl_list, xs, S=100, depth=None):
    k = S / 100.0; depth = depth if depth is not None else 0.22 * CAP * k
    out = []
    for i in range(len(gl_list) - 1):
        gl, gr = gl_list[i], gl_list[i + 1]
        mean_gap, _, _ = clamp_gap(gl, gr, depth, S)
        off = xs[i + 1] - (xs[i] + gl.w)
        out.append((gl.ch + gr.ch, mean_gap + off, off))
    return out

# ----------------------------------------------------------------- svg output
def _path_d(contours, ox, S, H):
    """polygons or flattened contours -> svg 'd' (y flipped so baseline is at y=H)."""
    return ' '.join('M' + ' L'.join(f'{f(x + ox)} {f(H - y)}' for x, y in c) + ' Z' for c in contours)

def glyph_d(g, ox, S=100):
    H = CAP * S / 100.0
    if g.kind == 'A':
        return _path_d(g.contours, ox, S, H)
    pen = SVGPathPen(SORA.gs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
    s = S / SORA.upem
    SORA.gs[g.ch].draw(TransformPen(pen, (s, 0, 0, -s, ox - g.xmin, H)))
    return pen.getCommands()

class Word:
    """A laid-out CARDINAL. .parts is a list of (char, index, d). .W, .H."""
    def __init__(self, P=R2_A, S=100, pair_adj=None, mode='optical', depth=None, target=None):
        self.S = S; self.P = P
        self.gl = glyphs(P, S)
        if mode == 'optical':
            self.xs, self.ref = layout(self.gl, S, target=target, depth=depth, pair_adj=pair_adj)
        else:   # Round 2 tracking: Sora advances + 0.2 em
            r = SORA.run(WORD, S, tracking=0.2); self.xs = []
            for g, (name, x, adv) in zip(self.gl, r['glyphs']):
                self.xs.append(x + (SORA.glyph_bounds(name, S)[0] if g.kind == 'sora' else 0) if g.kind == 'sora' else x + 2.3 * S / 100)
            self.ref = None
        self.H = CAP * S / 100.0
        self.W = self.xs[-1] + self.gl[-1].w
        self.parts = [(g.ch, i, glyph_d(g, self.xs[i], S)) for i, g in enumerate(self.gl)]
        self.apex_cx = {}   # centre x of each A

    def a_boxes(self):
        return [(i, self.xs[i], self.xs[i] + self.gl[i].w) for i, g in enumerate(self.gl) if g.ch == 'A']

def a_leg_paths(word, i, S=100):
    """Return (left_leg_d, right_leg_d, apex_top_d(frac)) for the A at index i, for partial-colour accents."""
    g = word.gl[i]; ox = word.xs[i]; H = word.H
    (L, R) = g.contours
    return _path_d([L], ox, S, H), _path_d([R], ox, S, H)

def a_apex_d(word, i, frac, S=100):
    """The top `frac` of the A (from the cap line down), as one clean polygon."""
    g = word.gl[i]; ox = word.xs[i]; H = word.H
    (L, R) = g.contours
    yc = H * (1 - frac)
    def cut(poly):
        # poly: [bl, br, tr, tl] (y up) -> trapezoid clipped at y = yc
        (x0, _), (x1, _), (xt1, _), (xt0, _) = poly
        t = yc / H
        lx0 = x0 + (xt0 - x0) * t; rx1 = x1 + (xt1 - x1) * t
        return [(lx0, yc), (rx1, yc), (xt1, H), (xt0, H)]
    return _path_d([cut(L), cut(R)], ox, S, H)

if __name__ == '__main__':
    for nm, P in [('Round 2 A', R2_A)]:
        w2 = Word(P, mode='tracking'); wo = Word(P)
        print('round2 pair gaps:', [(a, round(g, 1)) for a, g, _ in pair_gaps(w2.gl, w2.xs)])
        print('optical pair gaps:', [(a, round(g, 1)) for a, g, _ in pair_gaps(wo.gl, wo.xs)])
        print('W', round(w2.W, 1), round(wo.W, 1), 'offsets', [round(o, 1) for _, _, o in pair_gaps(wo.gl, wo.xs)], 'vs r2', [round(o, 1) for _, _, o in pair_gaps(w2.gl, w2.xs)])

# ----------------------------------------------------------------- the approved Round 3 A and treatments
FINAL_A = AParams(0.96, 1.06, 1.20, 'Round 3')
MID, CRIM = '#0B1628', '#B51232'

def treated(word, treat, fg, acc, S=100):
    """Return svg inner markup for a Word with an accent treatment. Single-letter treatments keep identical geometry."""
    a_idx = [i for i, g in enumerate(word.gl) if g.ch == 'A']
    base = {i: fg for i in range(len(word.gl))}
    extra = []
    if treat == 'a1': base[a_idx[0]] = acc
    elif treat == 'a2': base[a_idx[1]] = acc
    elif treat == 'both': base[a_idx[0]] = acc; base[a_idx[1]] = acc
    elif treat == 'i': base[4] = acc
    elif treat == 'leg1': extra.append(('leg', a_idx[0], acc))
    elif treat == 'leg2': extra.append(('leg', a_idx[1], acc))
    elif treat == 'tip1': extra.append(('tip', a_idx[0], acc))
    elif treat == 'tip12': extra.append(('tip', a_idx[0], acc)); extra.append(('tip', a_idx[1], acc))
    out = ''
    groups = {}
    for i, c in base.items(): groups.setdefault(c, []).append(word.parts[i][2])
    for c, ds in groups.items(): out += f'<path d="{" ".join(ds)}" fill="{c}"/>'
    for kind, i, c in extra:
        if kind == 'leg':
            L, R = a_leg_paths(word, i, S); out += f'<path d="{R}" fill="{c}"/>'
        elif kind == 'tip':
            out += f'<path d="{a_apex_d(word, i, 0.27, S)}" fill="{c}"/>'
    return out

_cache = {}
def final_word(S=100):
    if S not in _cache: _cache[S] = Word(FINAL_A, S)
    return _cache[S]

def wordmark_svg(treat='mono', fg=MID, acc=CRIM, w=None, h=None, cls='', title='CARDINAL', pad=0):
    wd = final_word()
    inner = treated(wd, treat, fg, acc)
    size = (f'width="{w}" ' if w else '') + (f'height="{h}" ' if h else '')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="{cls}" viewBox="{-pad} {-pad} {f(wd.W + 2*pad)} {f(wd.H + 2*pad)}" {size}role="img" aria-label="{title}">{inner}</svg>')
