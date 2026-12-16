"""Round 2, part 3: portfolio architecture. One unchanged master identity, differentiated by descriptor and by product icon."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from r2_colour import *

INTER = Face("Inter.ttf", {"wght": 500, "opsz": 14})
SORA_L = Face("Sora.ttf", {"wght": 300})
SORA_S = Face("Sora.ttf", {"wght": 600})
RP = dict(pri='#0B1628', sig='#B51232', sec='#435670', surf='#F3F6FA'); RP['sig_dark'] = lift(RP['sig'], RP['pri'], 3.0)

def plock(name, treat, pri=None, sig=None, accent=None, bg=None, S=100):
    """CARDINAL (pin A, unchanged) + hairline + product descriptor. treat: 1 quiet caps, 2 caps in accent, 3 sentence case."""
    pri = pri or RP['pri']; sig = sig or RP['sig']
    inner, w, h = sora_custom(pri, a='pin', acc=sig)
    H = 73.0; cy = H / 2; g = 0.62 * H
    x = w + g
    out = inner + f'<rect x="{f(x)}" y="{f(H*0.04)}" width="1.7" height="{f(H*0.92)}" fill="{pri}" opacity=".28"/>'
    x += 1.7 + g
    if treat == 1:
        capH = H * 0.60; face, col, trk = SORA_L, pri, 0.2; text = name.upper()
    elif treat == 2:
        capH = H * 0.60; face, col, trk = SORA_S, accent or sig, 0.16; text = name.upper()
    else:
        capH = H * 0.84; face, col, trk = INTER, '#475467', -0.005; text = name
    size = capH / face.cap
    r = face.run(text, size, tracking=trk, x0=0, y0=0)
    out += f'<path d="{r["d"]}" fill="{col}" transform="translate({f(x)} {f(cy + capH/2)})"/>'
    W = x + r['width']
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(W)} {f(H)}" height="26">{out}</svg>', W, H

# ---------------------------------------------------------------- twenty product glyphs on one grid (24 box, centred)
def G(c, body, sw=2.0): return f'<g fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{body}</g>'
def glyph20(i, c):
    fill = lambda b: f'<g fill="{c}">{b}</g>'
    return {
        0: G(c, '<circle cx="0" cy="-5" r="4"/><path d="M-8.5 10c0-7 17-7 17 0"/>'),
        1: G(c, '<circle cx="-4.2" cy="0" r="6.6"/><circle cx="4.2" cy="0" r="6.6"/>'),
        2: fill('<circle cx="-8" cy="0" r="3.6"/><circle cx="8" cy="0" r="3.6"/><rect x="-8" y="-1.4" width="16" height="2.8"/>'),
        3: G(c, '<path d="M-9 -4.5H7M3 -8.5L7.2 -4.5L3 -0.5M9 5H-7M-3 1L-7.2 5L-3 9"/>'),
        4: G(c, '<rect x="-7" y="-9.5" width="14" height="19" rx="2"/><path d="M-3.2 -3H3.2M-3.2 2H3.2"/>'),
        5: fill('<rect x="-9" y="-7.5" width="18" height="3" rx="1"/><rect x="-9" y="-1.5" width="12" height="3" rx="1"/><rect x="-9" y="4.5" width="16" height="3" rx="1"/>'),
        6: G(c, '<circle r="3"/><circle r="8.5"/>'),
        7: fill('<rect x="-9" y="1" width="5" height="9" rx="1"/><rect x="-2.5" y="-4" width="5" height="14" rx="1"/><rect x="4" y="-9" width="5" height="19" rx="1"/>'),
        8: G(c, '<path d="M0 -10L8.5 -6V1.5C8.5 6 4.5 9 0 11C-4.5 9 -8.5 6 -8.5 1.5V-6Z"/>'),
        9: G(c, '<rect x="-9" y="-7" width="18" height="16" rx="2"/><path d="M-9 -2H9M-4 -10V-5M4 -10V-5"/>'),
        10: G(c, '<circle r="9"/><path d="M0 -5V0L4 3"/>'),
        11: G(c, '<path d="M-10 -3H10L8 9H-8Z"/><path d="M-5 -3L-2 -9M5 -3L2 -9"/>'),
        12: G(c, '<rect x="-11" y="-6" width="13" height="11"/><path d="M2 -2H7L10 2V5H2"/><circle cx="-6" cy="7" r="1.8"/><circle cx="6" cy="7" r="1.8"/>'),
        13: G(c, '<path d="M0 -10L9 -5V5L0 10L-9 5V-5Z"/><path d="M-9 -5L0 0L9 -5M0 0V10"/>'),
        14: G(c, '<path d="M-10 7L-4 -1L1 3L9 -7"/>'),
        15: G(c, '<circle cx="-4" cy="-3" r="4.5"/><path d="M-1 0.5L9 9M5 6L7.5 3.5"/>'),
        16: G(c, '<path d="M-7 5H7C5 3 5 0 5 -2A5 5 0 0 0 -5 -2C-5 0 -5 3 -7 5Z"/><path d="M-2 8Q0 10 2 8"/>'),
        17: G(c, '<path d="M0 10C-6 3-8 0-8 -3A8 8 0 0 1 8 -3C8 0 6 3 0 10Z"/><circle cx="0" cy="-3" r="2.8"/>'),
        18: G(c, '<path d="M0 -9L10 -4L0 1L-10 -4Z"/><path d="M-10 1L0 6L10 1M-10 6L0 11L10 6"/>'),
        19: G(c, '<circle r="3"/><path d="M0 -10V-7M0 7V10M-10 0H-7M7 0H10M-7 -7L-5 -5M5 5L7 7M-7 7L-5 5M5 -5L7 -7"/>'),
    }[i]

NAMES20 = ['People', 'Accord', 'Connect', 'Trade', 'Procurement', 'Books', 'CRM', 'Insights'] + [f'Product {n:02d}' for n in range(9, 21)]
ACC8 = ['#4F46E5', '#059669', '#2563EB', '#D97706', '#0D9488', '#7C3AED', '#EA580C', '#0891B2']

def ptile(i, bg, fg, size=56, pin=None):
    p = f'<circle cx="81" cy="81" r="4.6" fill="{pin}"/>' if pin else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="{size}" height="{size}"><rect width="100" height="100" rx="22.4" fill="{bg}"/>'
            f'<g transform="translate(50 50) scale(2.15)">{glyph20(i, fg)}</g>{p}</svg>')

def portfolio_section():
    four = ['People', 'Accord', 'Connect', 'Trade']
    out = ''
    labels = {1: 'A \u00b7 Descriptor in Sora Light capitals, same ink as the wordmark', 2: 'B \u00b7 Descriptor in Sora SemiBold capitals, in the product\u2019s accent colour', 3: 'C \u00b7 Descriptor in Inter Medium, sentence case, slate'}
    for t in (1, 2, 3):
        out += f'<p class="trt">{labels[t]}</p><div class="plk">'
        for i, nm in enumerate(four):
            out += f'<div>{plock(nm, t, accent=ACC8[[0, 1, 2, 3][i]])[0]}</div>'
        out += '</div>'
    # twenty icons
    mono = ''.join(f'<div>{ptile(i, RP["pri"], WHITE, 54, RP["sig_dark"])}<small>{NAMES20[i]}</small></div>' for i in range(20))
    tinted = ''.join(f'<div>{ptile(i, ACC8[i], WHITE, 54)}<small>{NAMES20[i]}</small></div>' for i in range(8))
    lst = ''.join(f'<div>{plock(NAMES20[i], 3)[0]}</div>' for i in range(20))
    return out, mono, tinted, lst
