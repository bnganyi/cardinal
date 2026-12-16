"""Constructed caps: CARDINAL drawn from geometry (filled shapes only, so it exports clean and needs no fonts)."""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build"))
from geom import f

def _pt(x, y): return f"{f(x)} {f(y)}"

class Cap:
    """H = cap height. Everything is derived from H and the stem weight w."""
    def __init__(self, H=100, w=11.5, track=0.16, cterm='vertical', capang=40, apex='flat', abar=True, abary=0.66,
                 leg='diag', pin=False, doti=False, wc=1.0, wa=1.0, wr=1.0, wd=1.0, wn=1.0, optical=True, cover=0.0, rbowl=0.56, ncorner='sharp'):
        self.H, self.w, self.track = H, w, track
        self.cterm, self.capang, self.apex, self.abar, self.abary = cterm, capang, apex, abar, abary
        self.leg, self.opt, self.rbowl = leg, optical, rbowl; self.pin, self.doti = pin, doti
        self.k = dict(c=wc, a=wa, r=wr, d=wd, n=wn)

    # each letter returns (list of (d, rule)), width, left-type, right-type
    def C(self):
        H, w = self.H, self.w; Ro = H / 2 * 1.0; cx = Ro * self.k['c']; cy = H / 2
        # allow a slightly wider-than-circle C by stretching x (kept subtle)
        sx = self.k['c']
        Ri = Ro - w
        th = math.radians(self.capang)
        def P(r, a, up): return (Ro + r * math.cos(a) * 1.0, cy + (-1 if up else 1) * r * math.sin(a))
        if self.cterm == 'radial':
            o_t, i_t, o_b, i_b = P(Ro, th, 1), P(Ri, th, 1), P(Ro, th, 0), P(Ri, th, 0)
        elif self.cterm == 'vertical':
            x = Ro + Ro * math.cos(th)
            yo = math.sqrt(max(Ro**2 - (x - Ro)**2, 0)); yi = math.sqrt(max(Ri**2 - (x - Ro)**2, 0))
            o_t, i_t, o_b, i_b = (x, cy - yo), (x, cy - yi), (x, cy + yo), (x, cy + yi)
        else:  # horizontal cut
            y = Ro * math.sin(th)
            xo = math.sqrt(max(Ro**2 - y**2, 0)); xi = math.sqrt(max(Ri**2 - y**2, 0))
            o_t, i_t, o_b, i_b = (Ro + xo, cy - y), (Ro + xi, cy - y), (Ro + xo, cy + y), (Ro + xi, cy + y)
        d = (f"M{_pt(*o_t)} A{f(Ro)} {f(Ro)} 0 1 0 {_pt(*o_b)} L{_pt(*i_b)} "
             f"A{f(Ri)} {f(Ri)} 0 1 1 {_pt(*i_t)} Z")
        wid = max(o_t[0], 2 * Ro) if False else 2 * Ro
        right = max(o_t[0], i_t[0])
        return [(d, 'nonzero')], (right if self.cterm != 'x' else wid), 'R', 'O', right

    def A(self):
        H, w = self.H, self.w * 1.02; Wa = H * 0.96 * self.k['a']; cx = Wa / 2
        t = w * (0.5 if self.apex == 'flat' else 0.0)
        # leg horizontal thickness at constant stroke: w / cos(slant)
        slant = math.atan2(Wa / 2 - t, H); wl = w / math.cos(slant)
        L = f"M0 {f(H)} L{f(wl)} {f(H)} L{f(cx + t)} 0 L{f(cx - t)} 0 Z"
        R = f"M{f(Wa)} {f(H)} L{f(Wa - wl)} {f(H)} L{f(cx - t)} 0 L{f(cx + t)} 0 Z"
        parts = [(L, 'nonzero'), (R, 'nonzero')]
        if self.pin:
            yb = H * self.abary; r = w * 0.74
            parts.append((f"M{f(cx - r)} {f(yb)} a{f(r)} {f(r)} 0 1 0 {f(2*r)} 0 a{f(r)} {f(r)} 0 1 0 {f(-2*r)} 0 Z", 'nonzero'))
        elif self.abar:
            yb = H * self.abary; hb = w * 0.92
            # bar spans between the inner edges of the legs at that height
            def xl(y): return (Wa / 2 - t) * (1 - y / H) * 0 + ( (cx - t) * (H - y) / H ) * 0  # placeholder, replaced below
            # x position of leg centre-line outer edge at height y
            outer_l = (cx - t) * (H - yb) / H
            outer_r = Wa - outer_l
            parts.append((f"M{f(outer_l)} {f(yb)} H{f(outer_r)} V{f(yb + hb)} H{f(outer_l)} Z", 'nonzero'))
        return parts, Wa, 'D', 'D', Wa

    def R(self):
        H, w = self.H, self.w; Wr = H * 0.62 * self.k['r']
        Hb = H * self.rbowl; rb = Hb / 2; xb = Wr - rb
        outer = f"M0 0 H{f(xb)} A{f(rb)} {f(rb)} 0 0 1 {f(xb)} {f(Hb)} H0 Z"
        ri = rb - w
        inner = f"M{f(w)} {f(w)} H{f(xb)} A{f(ri)} {f(ri)} 0 0 1 {f(xb)} {f(Hb - w)} H{f(w)} Z"
        stem = f"M0 0 H{f(w)} V{f(H)} H0 Z"
        lw = w * 1.18
        if self.leg == 'diag':
            xj = w * 1.1 + (Wr - w * 1.1 - lw) * 0.18
            leg = f"M{f(xj)} {f(Hb - w * 0.35)} L{f(xj + lw)} {f(Hb - w * 0.35)} L{f(Wr)} {f(H)} L{f(Wr - lw)} {f(H)} Z"
        else:  # vertical leg
            leg = f"M{f(Wr - w)} {f(Hb - w * .3)} H{f(Wr)} V{f(H)} H{f(Wr - w)} Z"
        return [(outer + " " + inner, 'evenodd'), (stem, 'nonzero'), (leg, 'nonzero')], Wr, 'S', 'M', Wr

    def D(self):
        H, w = self.H, self.w; Wd = H * 0.78 * self.k['d']; rd = H / 2; xr = Wd - rd
        outer = f"M0 0 H{f(xr)} A{f(rd)} {f(rd)} 0 0 1 {f(xr)} {f(H)} H0 Z"
        ri = rd - w
        inner = f"M{f(w)} {f(w)} H{f(xr)} A{f(ri)} {f(ri)} 0 0 1 {f(xr)} {f(H - w)} H{f(w)} Z"
        return [(outer + " " + inner, 'evenodd')], Wd, 'S', 'R', Wd

    def I(self):
        w = self.w
        parts = [(f"M0 0 H{f(w)} V{f(self.H)} H0 Z", 'nonzero')]
        if self.doti:
            r = w * 0.62; cy = -(w * 0.55 + r)
            parts.append((f"M{f(w/2 - r)} {f(cy)} a{f(r)} {f(r)} 0 1 0 {f(2*r)} 0 a{f(r)} {f(r)} 0 1 0 {f(-2*r)} 0 Z", 'nonzero'))
        return parts, w, 'S', 'S', w

    def N(self):
        H, w = self.H, self.w; Wn = H * 0.74 * self.k['n']; dw = w * 1.22
        stems = f"M0 0 H{f(w)} V{f(H)} H0 Z M{f(Wn - w)} 0 H{f(Wn)} V{f(H)} H{f(Wn - w)} Z"
        diag = f"M0 0 L{f(dw)} 0 L{f(Wn)} {f(H)} L{f(Wn - dw)} {f(H)} Z"
        return [(stems, 'nonzero'), (diag, 'nonzero')], Wn, 'S', 'S', Wn

    def L(self):
        H, w = self.H, self.w; Wl = H * 0.5
        return [(f"M0 0 H{f(w)} V{f(H - w * 0.92)} H{f(Wl)} V{f(H)} H0 Z", 'nonzero')], Wl, 'S', 'O', Wl

    SB = {'S': 1.0, 'R': 0.46, 'D': 0.2, 'M': 0.62, 'O': 0.9}

    def build(self, fill='#101828', text="CARDINAL"):
        H = self.H; u = self.track * H + self.w * 0.0
        x = 0; out = []; letters = [self.C, self.A, self.R, self.D, self.I, self.N, self.A, self.L]
        prev_r = None
        for i, fn in enumerate(letters):
            parts, wid, lt, rt, _ = fn()
            if prev_r is not None:
                gap = u * (self.SB[prev_r] + self.SB[lt]) / 2 * (1.0)
                x += gap
            for d, rule in parts:
                out.append(f'<path d="{d}" fill="{fill}" fill-rule="{rule}" transform="translate({f(x)} 0)"/>')
            x += wid; prev_r = rt
        return ''.join(out), x, H
