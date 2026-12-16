import math

def P(cx, cy, r, deg):
    a = math.radians(deg)
    return (cx + r * math.cos(a), cy + r * math.sin(a))

def f(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")

def pt(p):
    return f"{f(p[0])} {f(p[1])}"

# ---------------------------------------------------------------- C : the engineered C
def engC(Ro=56.0, Ri=33.0, cx=60.0, cy=60.0, L=22.0, gap=1.8,
         up_o=160.0, up_i=126.0, lo_o=-142.0, lo_i=-130.0):
    """Two interlocking pieces forming a C that opens to the east, with a stepped (lap) joint on the west.
    s = angle from the west axis (+ over the top, - under the bottom). Returns (upper_path, lower_path)."""
    Rm = (Ro + Ri) / 2
    th = lambda s: 180.0 + s
    h = gap / 2.0
    ao = math.degrees(math.atan2(h, (Rm + Ro) / 2))   # angular shift for outer radial edges
    ai = math.degrees(math.atan2(h, (Ri + Rm) / 2))   # ... for inner radial edges
    def arc(r, p, sweep, large=0):
        return f"A{f(r)} {f(r)} 0 {large} {sweep} {pt(p)}"
    # upper: outer part for s >= -L (+shift), inner part for s >= +L (+shift)
    A = P(cx, cy, Ro, th(-L + ao)); B = P(cx, cy, Ro, th(up_o)); C = P(cx, cy, Ri, th(up_i))
    D = P(cx, cy, Ri, th(L + ai)); E = P(cx, cy, Rm + h, th(L + ai)); F = P(cx, cy, Rm + h, th(-L + ao))
    up = (f"M{pt(A)} {arc(Ro, B, 1, 1 if (up_o + L - ao) > 180 else 0)} L{pt(C)} "
          f"{arc(Ri, D, 0, 1 if (up_i - L - ai) > 180 else 0)} L{pt(E)} {arc(Rm + h, F, 0)} Z")
    # lower: outer part for s <= -L (-shift), inner part for s <= +L (-shift)
    B2 = P(cx, cy, Ro, th(lo_o)); A2 = P(cx, cy, Ro, th(-L - ao)); F2 = P(cx, cy, Rm - h, th(-L - ao))
    E2 = P(cx, cy, Rm - h, th(L - ai)); D2 = P(cx, cy, Ri, th(L - ai)); C2 = P(cx, cy, Ri, th(lo_i))
    lo = (f"M{pt(B2)} {arc(Ro, A2, 1, 1 if (-L - ao - lo_o) > 180 else 0)} L{pt(F2)} {arc(Rm - h, E2, 1)} L{pt(D2)} "
          f"{arc(Ri, C2, 0, 1 if (L - ai - lo_i) > 180 else 0)} Z")
    return up, lo

# ---------------------------------------------------------------- B : the compass rose
def rose_blades(cx=60, cy=60, R=56, R2=36, ri=12.5, north=0.0):
    """Return list of (points, tone) polygons. tone: 'N_dark','N_light','M_dark','M_light','S_dark','S_light' (main, secondary).
    angles measured clockwise from north; `north` rotates the whole rose."""
    out = []
    def a2xy(r, ang):
        return P(cx, cy, r, ang - 90 + north)
    for k in range(8):
        ang = k * 45.0
        main = (k % 2 == 0)
        Rt = R if main else R2
        tip = a2xy(Rt, ang)
        l = a2xy(ri if main else ri * 0.9, ang - 22.5)
        r_ = a2xy(ri if main else ri * 0.9, ang + 22.5)
        c = (cx, cy)
        out.append(dict(k=k, main=main, north=(k == 0), left=[c, tip, l], right=[c, tip, r_]))
    return out

# ---------------------------------------------------------------- A : the crest
def crest_paths():
    head = ("M6 63 L30 47 C35 36 45 30.5 57 31 C71 30 89 22 105 3 "
            "C99 22 97 36 95 50 C97 72 88 100 61 113 C45 109 34 95 32.5 79 Z")
    mask = ("M30 47 C38 47 47 50 53 56 C50 64 46 71 40 75 C37 77 35 78 32.5 79 L6 63 Z")
    return head, mask
