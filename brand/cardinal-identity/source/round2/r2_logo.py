"""Round 2, part 1: logo studies. HTML builders for the contact sheets."""
import math, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from r2lib import *
from capword import Cap

INK = BLK
SORAC = SORA.glyph_bounds('C', 100)

# ---------------------------------------------------------------- word studies
def _w4(fg, acc=None): return Cap(w=10, track=.2).build(fg)
WORDFN = {
    'B':  lambda fg, acc=None: sora_word(fg),
    'W1': lambda fg, acc=None: sora_custom(fg, a='open'),
    'W2': lambda fg, acc=None: sora_custom(fg, a='pin', acc=acc or fg),
    'W3': lambda fg, acc=None: sora_custom(fg, i='dot', acc=acc or fg),
    'W4': _w4,
    'W5': lambda fg, acc=None: lower_word(fg, acc or fg),
}
WNAMES = {'B': 'Control: Sora Medium, unmodified', 'W1': 'Open A', 'W2': 'Pin A', 'W3': 'Dotted I', 'W4': 'Constructed caps', 'W5': 'Lowercase'}

def wsvg(kind, fg, acc=None, h=None, w=None, cls=''):
    inner, ww, hh = WORDFN[kind](fg, acc)
    size = ''
    if h: size = f'height="{h}" '
    if w: size += f'width="{w}" '
    return f'<svg xmlns="http://www.w3.org/2000/svg" class="{cls}" viewBox="0 0 {f(ww)} {f(hh)}" {size}role="img" aria-label="CARDINAL">{inner}</svg>'

# ---------------------------------------------------------------- compact icons derived from lettering (100 box, one colour)
def _fit(d, bounds, box=62):
    x0, y0, x1, y1 = bounds; s = box / max(x1 - x0, y1 - y0)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return f'<g transform="translate(50 50) scale({f(s)}) translate({f(-cx)} {f(-cy)})"><path d="{d}"/></g>'

def ic_B(fg):
    d = SORA.glyph_path('C', 100, 0, 0); gb = SORA.glyph_bounds('C', 100)   # bounds are y-up; path is y-down
    b = (gb[0], -gb[3], gb[2], -gb[1])
    return f'<g fill="{fg}">{_fit(d, b, 58)}</g>'
def ic_W1(fg): return O3(fg)
def ic_W2(fg): return lam(fg, fg)
def ic_W3(fg): return f'<rect x="41" y="40" width="18" height="52" fill="{fg}"/><circle cx="50" cy="19" r="11.5" fill="{fg}"/>'
def ic_W4(fg):
    c = Cap(w=10, track=.2); parts, wid, *_ = c.C(); d = parts[0][0]
    return f'<g fill="{fg}">{_fit(d, (0, 0, 88.3, 100), 70)}</g>'
def ic_W5(fg):
    d = HANKEN.glyph_path('c', 100, 0, 0); gb = HANKEN.glyph_bounds('c', 100)
    return f'<g fill="{fg}">{_fit(d, (gb[0], -gb[3], gb[2], -gb[1]), 60)}</g>'
WICON = {'B': ic_B, 'W1': ic_W1, 'W2': ic_W2, 'W3': ic_W3, 'W4': ic_W4, 'W5': ic_W5}

def sym_svg(fn, fg, size=None, cls=''):
    s = f' width="{size}" height="{size}"' if size else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" class="{cls}" viewBox="0 0 100 100"{s}>{fn(fg)}</svg>'

def tile_svg(fn, bg, fg, size=None, scale=0.66, rx=22.4, cls=''):
    s = f' width="{size}" height="{size}"' if size else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="{cls}" viewBox="0 0 100 100"{s}><rect width="100" height="100" rx="{rx}" fill="{bg}"/>'
            f'<g transform="translate(50 50) scale({scale}) translate(-50 -50)">{fn(fg)}</g></svg>')

def lock_svg(fn, fg, h=64):
    """Symbol beside the unmodified B wordmark."""
    inner, ww, hh = sora_word(fg)
    sh = hh * 2.05; sc = sh / 100; gap = hh * 0.62
    W = sh + gap + ww
    g = (f'<g transform="scale({f(sc)})">{fn(fg)}</g>'
         f'<g transform="translate({f(sh + gap)} {f((sh - hh) / 2)})">{inner}</g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(W)} {f(sh)}" height="{h}">{g}</svg>'

# ---------------------------------------------------------------- cards
SYM_ORDER = ['M1', 'M2', 'M3', 'R1', 'R2', 'R3', 'O1', 'O2', 'O3', 'I1', 'I2', 'I3']
FAMILY = {'1': 'Bespoke wordmark', '2': 'Geometric monogram', '3': 'Abstract bird', '4': 'Abstract direction', '5': 'Independent concepts'}

def word_card(wid):
    nm = WNAMES[wid]; ctl = wid == 'B'
    ic = WICON[wid]
    iconlt = tile_svg(ic, INK, WHITE, 56); icondk = tile_svg(ic, WHITE, INK, 56)
    small_l = ''.join(f'<span class="sz">{wsvg(wid, INK, None, h=hh)}</span>' for hh in (22, 14, 10))
    small_d = ''.join(f'<span class="sz">{wsvg(wid, WHITE, None, h=hh)}</span>' for hh in (22, 14, 10))
    fav = ''.join(f'<span class="sz">{tile_svg(ic, INK, WHITE, s)}</span>' for s in (32, 16))
    favd = ''.join(f'<span class="sz">{tile_svg(ic, WHITE, INK, s)}</span>' for s in (32, 16))
    ref_l = '' if ctl else f'<div class="ref">{wsvg("B", "#9AA0A6", None, w=300)}<small>B, unmodified</small></div>'
    ref_d = '' if ctl else f'<div class="ref">{wsvg("B", "#7A7F85", None, w=300)}<small>B, unmodified</small></div>'
    return f'''<article class="st stw" id="st-{wid}"><header><b>{wid if not ctl else "B"}</b><span>{nm}</span></header>
<div class="pair"><div class="lt big">{wsvg(wid, INK, None, w=420)}{ref_l}</div><div class="dk big">{wsvg(wid, WHITE, None, w=420)}{ref_d}</div></div>
<div class="row"><div class="lt rw">{small_l}<i class="sep"></i>{iconlt}{fav}</div><div class="dk rw">{small_d}<i class="sep"></i>{icondk}{favd}</div></div></article>'''

def sym_card(sid):
    fam, nm, fn = SYMS[sid]; istile = sid == 'M1'
    big_l = sym_svg(fn, INK, 132); big_d = sym_svg(fn, WHITE, 132)
    sizes = ''.join(f'<span class="sz">{sym_svg(fn, INK, s)}</span>' for s in (48, 32, 24, 16))
    sizesd = ''.join(f'<span class="sz">{sym_svg(fn, WHITE, s)}</span>' for s in (48, 32, 24, 16))
    if istile: ic_l, ic_d = sym_svg(fn, INK, 56), sym_svg(fn, WHITE, 56)
    else: ic_l, ic_d = tile_svg(fn, INK, WHITE, 56), tile_svg(fn, WHITE, INK, 56)
    return f'''<article class="st" id="st-{sid}"><header><b>{sid}</b><span>{nm}</span></header>
<div class="pair"><div class="lt big">{big_l}</div><div class="dk big">{big_d}</div></div>
<div class="row"><div class="lt rw">{sizes}<i class="sep"></i>{ic_l}</div><div class="dk rw">{sizesd}<i class="sep"></i>{ic_d}</div></div>
<div class="pair lk"><div class="lt">{lock_svg(fn, INK, 46)}</div><div class="dk">{lock_svg(fn, WHITE, 46)}</div></div></article>'''

def sheet_words():
    return '<div class="stgrid w">' + ''.join(word_card(w) for w in ['B', 'W1', 'W2', 'W3', 'W4', 'W5']) + '</div>'

def sheet_symbols():
    out = ''
    for fam in '2345':
        ids = [s for s in SYM_ORDER if SYMS[s][0] == fam]
        out += f'<h3 class="fam">Family {fam} · {FAMILY[fam]}</h3><div class="stgrid">' + ''.join(sym_card(s) for s in ids) + '</div>'
    return out

# ---------------------------------------------------------------- compact-size test
def small_test():
    rows = ''
    for sid in SYM_ORDER:
        fam, nm, fn = SYMS[sid]
        cells = ''
        for s in (64, 32, 24, 16): cells += f'<td class="lt">{sym_svg(fn, INK, s)}</td>'
        for s in (32, 16): cells += f'<td class="dk">{sym_svg(fn, WHITE, s)}</td>'
        rows += f'<tr><th>{sid}<small>{nm}</small></th>{cells}</tr>'
    for wid in ['B', 'W1', 'W2', 'W3', 'W4', 'W5']:
        ic = WICON[wid]; cells = ''
        for s in (64, 32, 24, 16): cells += f'<td class="lt">{tile_svg(ic, INK, WHITE, s)}</td>'
        for s in (32, 16): cells += f'<td class="dk">{tile_svg(ic, WHITE, INK, s)}</td>'
        rows += f'<tr><th>{wid if wid != "B" else "B"}<small>compact icon from {WNAMES[wid].lower()}</small></th>{cells}</tr>'
    hd = ''.join(f'<th>{s}px</th>' for s in (64, 32, 24, 16)) + '<th>32px reversed</th><th>16px reversed</th>'
    return f'<div class="tblw"><table class="tbl smt"><thead><tr><th>Study</th>{hd}</tr></thead><tbody>{rows}</tbody></table></div>'

def wordmark_small():
    rows = ''
    for wid in ['B', 'W1', 'W2', 'W3', 'W4', 'W5']:
        cells = ''.join(f'<td class="lt">{wsvg(wid, INK, None, h=hh)}</td>' for hh in (32, 20, 14, 10)) + ''.join(f'<td class="dk">{wsvg(wid, WHITE, None, h=hh)}</td>' for hh in (20, 12))
        rows += f'<tr><th>{wid}<small>{WNAMES[wid]}</small></th>{cells}</tr>'
    hd = ''.join(f'<th>cap height {s}px</th>' for s in (32, 20, 14, 10)) + '<th>20px reversed</th><th>12px reversed</th>'
    return f'<div class="tblw"><table class="tbl smt"><thead><tr><th>Wordmark</th>{hd}</tr></thead><tbody>{rows}</tbody></table></div>'

# ---------------------------------------------------------------- my reading (shown after the visuals)
SCORES = [  # id, name, silhouette, small size, ownable, fit with B, portfolio, verdict
    ('W1', 'Open A', 3, 5, 3, 5, 5, 'Quiet and safe. The open A is the only signature. Holds at every size.'),
    ('W2', 'Pin A', 3, 3, 4, 5, 5, 'The one detail that carries a meaning (the hinge pin) and a place for colour. The pin disappears below about 14px, so a small-size version drops it.'),
    ('W3', 'Dotted I', 4, 4, 4, 4, 5, 'The dot sits above the cap line like a point on a map. Distinctive and survives small sizes. Slightly more playful than B, and its compact icon reads as an information icon.'),
    ('W4', 'Constructed caps', 3, 4, 4, 3, 4, 'Closest to a custom typeface. Lighter and more elegant than Sora, but a different character from B, and spacing needs real type-design time.'),
    ('W5', 'Lowercase', 3, 5, 2, 1, 3, 'Warm and legible, and the opposite of what B does well. Reads as consumer. Not recommended.'),
    ('M1', 'Tile C', 3, 5, 3, 3, 4, 'A clean app icon, not a corporate symbol. Many companies have a C in a tile.'),
    ('M2', 'Slab C', 4, 5, 2, 2, 3, 'Strong silhouette but reads as a magnet or a U-turn sign.'),
    ('M3', 'C and pin', 4, 4, 3, 5, 4, 'Elegant and close to B. Risk of reading as a game character eating a pellet.'),
    ('R1', 'Folded bird', 3, 3, 3, 2, 3, 'Reads as a paper plane. The bird is not discoverable.'),
    ('R2', 'Faceted head', 4, 4, 3, 2, 3, 'The most bird-like of the three, and still heavier and more sporting than B.'),
    ('R3', 'Crest in negative', 3, 4, 1, 2, 3, 'Looks like an existing soft-drink mark. Rejected.'),
    ('O1', 'Two summits', 4, 5, 3, 3, 4, 'Clean. Reads as a sail or a delta. Reserve idea: two summits for ambition and endurance.'),
    ('O2', 'Needle', 2, 4, 2, 3, 3, 'A diamond with nothing to say. Rejected.'),
    ('O3', 'Open A', 3, 5, 3, 5, 4, 'The chevron from W1. Clean, but without the pin it is a generic caret.'),
    ('I1', 'Hinge pin', 4, 4, 4, 5, 5, 'The open A with its pin. Same device as the wordmark, so symbol and lettering agree. The strongest symbol here.'),
    ('I2', 'Two leaves', 3, 4, 3, 3, 3, 'A V on a ball. Reads as a tuning fork or a Y.'),
    ('I3', 'Arch and keystone', 3, 4, 2, 2, 3, 'Reads as a horseshoe magnet or a keyhole. Rejected.'),
]
def dots5(n): return '<span class="dots">' + '\u25CF' * n + '<i>' + '\u25CF' * (5 - n) + '</i></span>'
def score_table():
    rows = ''
    for sid, nm, a, b, c, d, e, v in SCORES:
        top = sid in ('W2', 'I1')
        rows += (f'<tr class="{"top" if top else ""}"><td><b>{sid}</b> {nm}</td><td>{dots5(a)}</td><td>{dots5(b)}</td><td>{dots5(c)}</td><td>{dots5(d)}</td><td>{dots5(e)}</td><td class="vd">{v}</td></tr>')
    return ('<div class="tblw"><table class="tbl sc"><thead><tr><th>Study</th><th>Silhouette</th><th>Small size</th><th>Ownable</th><th>Fit with B</th><th>Portfolio</th><th>Reading</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')

# ---------------------------------------------------------------- shortlist routes
ROUTES = [
    ('Route 1', 'Pin A', 'W2', lambda fg, acc: lam(fg, acc), 'A type-only identity. The compact mark is the same A and its pin.'),
    ('Route 2', 'Open A', 'W1', lambda fg, acc: O3(fg), 'Maximum restraint. No accent device. The chevron is the compact mark.'),
    ('Route 3', 'Dotted I', 'W3', lambda fg, acc: f'<rect x="41" y="40" width="18" height="52" fill="{fg}"/><circle cx="50" cy="19" r="11.5" fill="{acc or fg}"/>', 'A point of colour above the I. The compact mark is the dotted I.'),
]
def route_card(i):
    lab, nm, wid, iconfn, note = ROUTES[i]
    pri, sig = '#0B1628', '#BC1538'; sigd = lift(sig, pri)
    lt = wsvg(wid, pri, sig, w=360)
    dk = wsvg(wid, WHITE, sigd, w=360)
    ink = wsvg(wid, INK, None, w=360)
    ic = tile_svg(lambda fg: iconfn(fg, sigd if fg == WHITE else sig), pri, WHITE, 76)
    ic2 = tile_svg(lambda fg: iconfn(fg, '#fff'), sig, WHITE, 76)
    ic3 = tile_svg(lambda fg: iconfn(fg, sig), WHITE, pri, 76)
    stack = (f'<div class="stk"><svg viewBox="0 0 100 100" width="56">{iconfn(pri, sig)}</svg>{wsvg(wid, pri, sig, w=260)}</div>')
    favs = ''.join(f'<span class="sz">{tile_svg(lambda fg: iconfn(fg, sigd), pri, WHITE, s)}</span>' for s in (48, 32, 24, 16))
    return f'''<article class="route"><header><span class="rl">{lab}</span><b>{nm}</b><p>{note}</p></header>
<div class="rgrid"><div class="r-l">{lt}</div><div class="r-d">{dk}</div><div class="r-m">{ink}<small>One colour</small></div>
<div class="r-s">{stack}</div><div class="r-i">{ic}{ic2}{ic3}<span class="fv">{favs}</span></div></div></article>'''
