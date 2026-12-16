"""Round 2 shared helpers: colour maths, palettes, status colours, logo parts."""
import math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "build"))
from geom import f
from studies import *
from typeset import Face

# ---------------------------------------------------------------- colour
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def hexc(c): return '#%02X%02X%02X' % tuple(max(0, min(255, round(v))) for v in c)
def mix(a, b, t): ra, rb = rgb(a), rgb(b); return hexc([ra[i] + (rb[i] - ra[i]) * t for i in range(3)])
def _lin(v): v /= 255; return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
def lum(h): r, g, b = rgb(h); return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)
def contrast(a, b):
    la, lb = lum(a), lum(b); hi, lo = max(la, lb), min(la, lb); return (hi + 0.05) / (lo + 0.05)
def hue(h):
    r, g, b = [v / 255 for v in rgb(h)]; mx, mn = max(r, g, b), min(r, g, b); d = mx - mn
    if d == 0: return 0.0
    if mx == r: hh = ((g - b) / d) % 6
    elif mx == g: hh = (b - r) / d + 2
    else: hh = (r - g) / d + 4
    return (hh * 60) % 360
def hdist(a, b): d = abs(hue(a) - hue(b)) % 360; return min(d, 360 - d)
def lab(h):
    r, g, b = [_lin(v) for v in rgb(h)]
    X = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047; Y = 0.2126 * r + 0.7152 * g + 0.0722 * b; Z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    fn = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = fn(X), fn(Y), fn(Z); return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))
def dE(a, b): la, lb = lab(a), lab(b); return math.sqrt(sum((la[i] - lb[i]) ** 2 for i in range(3)))
def lift(c, bg, target=3.0):
    """Lighten c until it reaches `target` contrast on bg (for signature colours on dark fields)."""
    t = 0.0; cur = c
    while contrast(cur, bg) < target and t < 1: t += 0.04; cur = mix(c, '#FFFFFF', t)
    return cur
def sink(c, bg, target=4.5):
    t = 0.0; cur = c
    while contrast(cur, bg) < target and t < 1: t += 0.04; cur = mix(c, '#000000', t)
    return cur

WHITE = '#FFFFFF'; BLK = '#0B0B0C'

# ---------------------------------------------------------------- palettes (name, primary, signature, secondary, surface, neutral)
FAMS = [
    dict(n=1, name='Midnight and Crimson', pri='#0B1628', sig='#BC1538', sec='#435670', surf='#F3F6FA', note='Evolves B. Restrained crimson detail.'),
    dict(n=2, name='Graphite and Carmine', pri='#202124', sig='#A6192E', sec='#62666D', surf='#F7F7F5', note='Precision engineering, maturity.'),
    dict(n=3, name='Midnight and Cobalt', pri='#09162B', sig='#2454E6', sec='#799CF5', surf='#F1F5FC', note='Contemporary technology.'),
    dict(n=4, name='Deep Teal and Jade', pri='#073C3C', sig='#009B83', sec='#78B8A8', surf='#F0F7F5', note='Calm, progressive, human.'),
    dict(n=5, name='Obsidian and Burgundy', pri='#151518', sig='#801D37', sec='#817D7B', surf='#F8F6F2', note='Premium, discreet, authoritative.'),
    dict(n=6, name='Ink and Jacaranda', pri='#0F1224', sig='#6246B5', sec='#6B6F8C', surf='#F4F3FA', note='Design\u2019s independent proposal.'),
]
for p in FAMS:
    p['sig_dark'] = lift(p['sig'], p['pri'], 3.0)       # signature as used on the primary colour
    p['neu'] = WHITE

STATUS = dict(
    error=dict(c='#D92D20', bg='#FEF3F2', tx='#B42318', label='Failed'),
    warning=dict(c='#DC6803', bg='#FFFAEB', tx='#93370D', label='Needs review'),
    success=dict(c='#079455', bg='#ECFDF3', tx='#067647', label='Matched'),
    info=dict(c='#1570EF', bg='#EFF8FF', tx='#175CD3', label='Pending'),
)

REDS = [
    ('Cardinal Red', '#C41E3A', 'Traditional, assertive; the original control'),
    ('Crimson', '#B51232', 'Refined, confident'),
    ('Carmine', '#A6192E', 'Established, mature'),
    ('Oxblood', '#70192B', 'Premium, understated'),
    ('Ruby', '#C81048', 'Contemporary, expressive'),
    ('Vermilion', '#E34234', 'Energetic, technology-oriented'),
]

if __name__ == '__main__':
    for p in FAMS:
        print(p['n'], p['name'], 'sig/white %.2f' % contrast(p['sig'], WHITE), 'sig_dark %s %.2f' % (p['sig_dark'], contrast(p['sig_dark'], p['pri'])), 'hue %.0f' % hue(p['sig']),
              {k: round(hdist(p['sig'], v['c'])) for k, v in STATUS.items()})
    for n, h, _ in REDS: print(n, h, 'white %.2f' % contrast(h, WHITE), 'mid %.2f' % contrast(h, '#0B1628'), 'hue %.0f' % hue(h), 'dE err %.1f' % dE(h, STATUS['error']['c']))
