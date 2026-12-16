"""Round 3: wordmark figures (A refinement, spacing, accent placement, reversed, print, compact, size and clear space, Accord beside A)."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from r3_apps import *
from r3_mark import _raster

def raw_word_svg(word, fg=MID, w=None, h=None, pad=2, cls=''):
    d = ' '.join(p[2] for p in word.parts)
    size = (f'width="{w}" ' if w else '') + (f'height="{h}" ' if h else '')
    return f'<svg xmlns="http://www.w3.org/2000/svg" class="{cls}" viewBox="{-pad} {-pad} {f(word.W + 2*pad)} {f(word.H + 2*pad)}" {size}aria-hidden="true"><path d="{d}" fill="{fg}"/></svg>'

def a_only_svg(P, fg=MID, h=96):
    polys, Wa = a_polys(P, 100); H = CAP
    d = ' '.join('M' + ' L'.join(f'{f(x)} {f(H - y)}' for x, y in Q) + ' Z' for Q in polys)
    return f'<svg viewBox="-2 -2 {f(Wa+4)} {f(H+4)}" height="{h}" aria-hidden="true"><path d="{d}" fill="{fg}"/></svg>'

def ink_ratio(P):
    gl = glyphs(P); ar = {g.ch: int(_raster(g).sum()) for g in gl}
    return ar['A'] / ar['N']

# ============================================================ A refinement ladder
LADDER = [
    ('Round 2', R2_A, 'The Route 2 artwork as received.'),
    ('Narrower', AParams(.96, 1.0, .92), 'Width 96% of Sora\u2019s A. The A sat wider than the C and D beside it.'),
    ('Heavier legs', AParams(.96, 1.06, .92), 'Leg thickness +6%. With no crossbar the A is the lightest capital; this brings it level with R and C.'),
    ('Flatter apex', FINAL_A, 'Apex flat of 1.2 stems, up from 0.92. The point is less brittle at small sizes and in print.'),
]
def fig_ladder():
    out = ''
    for i, (nm, P, note) in enumerate(LADDER):
        wd = Word(P)
        Wa = (74.2 - 2.3) * P.width
        out += (f'<div class="cellx"><p class="lab"><b>{"R2" if i == 0 else "R3" if i == 3 else "\u2192"}</b>{nm}</p>'
                f'<div class="stage mist" style="padding:14px 10px">{a_only_svg(P, MID, 110)}</div>'
                f'<table class="tbl3" style="margin-top:8px"><tr><td>Width</td><td>{Wa:.1f} units</td></tr><tr><td>Leg</td><td>{P.leg:.2f} stems</td></tr><tr><td>Apex flat</td><td>{P.apex:.2f} stems</td></tr>'
                f'<tr><td>Ink vs N</td><td>{ink_ratio(P)*100:.0f}%</td></tr></table><p class="n">{note}</p></div>')
    return f'<div class="gx c4">{out}</div>'

# ============================================================ spacing
def spacing_data():
    before = Word(R2_A, mode='tracking'); after = final_word()
    gb = pair_gaps(before.gl, before.xs); ga = pair_gaps(after.gl, after.xs)
    return before, after, gb, ga

def pair_crop(word, i, fg=MID, w=230):
    """A crop around the pair (i, i+1) cut at the glyph ink edges plus margin."""
    x0 = word.xs[i] - 6; x1 = word.xs[i + 1] + word.gl[i + 1].w + 6
    d = ' '.join(p[2] for p in word.parts[i:i + 2])
    return f'<svg viewBox="{f(x0)} -4 {f(x1 - x0)} {f(word.H + 8)}" width="{w}" aria-hidden="true"><path d="{d}" fill="{fg}"/></svg>'

def fig_spacing():
    before, after, gb, ga = spacing_data()
    rows = ''
    for (a, g0, o0), (_, g1, o1) in zip(gb, ga):
        rows += f'<tr><td><b>{a}</b></td><td>{g0:.1f}</td><td>{g1:.1f}</td><td>{(g1-g0)/g0*100:+.0f}%</td></tr>'
    bars = ''
    mx = 48
    for k, ((a, g0, _), (_, g1, _)) in enumerate(zip(gb, ga)):
        y = 12 + k * 26
        bars += (f'<text x="0" y="{y+9}" font-size="11" font-family="Inter" fill="#475467">{a}</text>'
                 f'<rect x="30" y="{y}" width="{g0/mx*260:.1f}" height="9" fill="#98A2B3"/><rect x="30" y="{y+10}" width="{g1/mx*260:.1f}" height="9" fill="{MID}"/>')
    chart = (f'<svg viewBox="0 0 340 204" width="100%" aria-label="Pair gaps, before and after">{bars}'
             f'<line x1="{30+39.8/mx*260:.1f}" x2="{30+39.8/mx*260:.1f}" y1="4" y2="196" stroke="{CRIM}" stroke-dasharray="3 3"/><text x="{30+39.8/mx*260+4:.1f}" y="200" font-size="10" font-family="Inter" fill="{CRIM}">I\u2013N reference</text></svg>')
    crops = ''
    for i, lab in ((0, 'CA'), (1, 'AR'), (5, 'NA'), (6, 'AL'), (4, 'IN')):
        crops += (f'<div class="cellx"><p class="lab"><b>{lab}</b></p><div class="stage" style="padding:8px">{pair_crop(before, i, "#98A2B3", 150)}</div>'
                  f'<div class="stage" style="padding:8px;margin-top:6px">{pair_crop(after, i, MID, 150)}</div></div>')
    return f'''<div class="gx c2" style="align-items:start"><div class="cellx"><p class="lab"><b>R2</b>Round 2 spacing (tracking 0.2 em)</p><div class="stage">{raw_word_svg(before, "#98A2B3", w=470)}</div>
<p class="lab" style="margin-top:14px"><b>R3</b>Round 3 spacing (equal optical gap)</p><div class="stage">{raw_word_svg(after, MID, w=470)}</div>
<p class="n">Both lines are drawn to the same cap height. Round 3 is {100 - after.W/before.W*100:.1f}% narrower overall.</p></div>
<div class="cellx"><p class="lab">Measured gap between neighbours (units, depth-limited area)</p>{chart}
<table class="tbl3" style="margin-top:10px"><tr><th>Pair</th><th>R2</th><th>R3</th><th>Change</th></tr>{rows}</table></div></div>
<div class="gx c5" style="margin-top:14px">{crops}</div>
<p class="small" style="margin-top:10px">Method: each pair is rasterised and the horizontal gap averaged over the cap height, with each glyph\u2019s profile limited to 22% of the cap height from its extreme, so a counter or an open A does not count as solid space. The straight-stem pair I\u2013N sets the target and every other pair is moved to it. This removes the 9 to 13 per cent of extra space that the open A\u2019s sides had in Round 2. It is a measurement, not a replacement for the founder\u2019s eye.</p>'''

# ============================================================ accent placement
TREATS = [
    ('mono', 'Control', 'All Midnight. No accent.'),
    ('a1', 'Crimson first A', 'The A that follows the C.'),
    ('a2', 'Crimson second A', 'The A before the L.'),
    ('tip1', 'Subtle, within one letter', 'Top 27% of the first A.'),
]
ALTS = [('both', 'Both As', 'Two accents split the word.'), ('i', 'The I', 'A bar of red; reads as an alert.'), ('leg1', 'One leg of the first A', 'Reads as a rendering fault.')]

def share_of_ink(treat):
    wd = final_word(); gl = wd.gl
    ar = [int(_raster(g).sum()) for g in gl]; tot = sum(ar)
    if treat in ('a1', 'a2'): return ar[1] / tot
    if treat == 'both': return (ar[1] + ar[6]) / tot
    if treat == 'i': return ar[4] / tot
    if treat == 'tip1': return ar[1] * 0.27 * 1.2 / tot
    if treat == 'leg1': return ar[1] / 2 / tot
    return 0.0

def treat_cell(t, label, note, rec=False):
    ink = share_of_ink(t) * 100
    sq = wordmark_svg(t, w=150)
    ids = {'mono': 'C0', 'a1': 'A1', 'a2': 'A2', 'tip1': 'C3', 'both': 'C4', 'i': 'C5', 'leg1': 'C6'}
    return (f'<div class="cellx" style="{"outline:2px solid "+MID if rec else ""}"><p class="lab"><b>{ids[t]}</b>{label}{" \u00b7 recommended" if rec else ""}</p>'
            f'<div class="stage" style="padding:16px 8px">{wordmark_svg(t, w=240)}</div><div class="stage mid" style="margin-top:6px;padding:16px 8px">{wordmark_svg(t, fg="#fff", acc=DK, w=240)}</div>'
            f'<div class="stage" style="margin-top:6px;filter:blur(1.6px);padding:12px">{sq}</div>'
            f'<p class="n">{note} Crimson is {ink:.0f}% of the ink. <i>Bottom: squint test.</i></p></div>')

def fig_accent():
    main = ''.join(treat_cell(t, l, n, rec=(t == 'a1')) for t, l, n in TREATS)
    alts = ''.join(treat_cell(t, l, n) for t, l, n in ALTS)
    return f'<div class="gx c4">{main}{alts}</div><p class="small" style="margin-top:8px">C0 to A2 and C3 are the shortlist. C4 to C6 are other placements I tried. All seven use identical geometry, scale and spacing.</p>'

# ============================================================ reversed
def fig_reversed():
    opts = [('Crimson as is', CRIM, contrast(CRIM, MID)), ('Lifted to 3:1', lift(CRIM, MID, 3.0), contrast(lift(CRIM, MID, 3.0), MID)),
            ('Lifted to 4.5:1', lift(CRIM, MID, 4.5), contrast(lift(CRIM, MID, 4.5), MID))]
    out = ''
    for lab, c, r in opts:
        sm = wordmark_svg('a1', fg='#fff', acc=c, w=110)
        out += (f'<div class="cellx"><p class="lab"><b>{c}</b>{lab}</p><div class="stage mid">{wordmark_svg("a1", fg="#fff", acc=c, w=300)}</div>'
                f'<div class="stage mid" style="margin-top:6px">{sm}</div><p class="n">{r:.2f}:1 against Midnight. {"Fails the 3:1 graphics test: the A loses definition." if r < 3 else "Passes 3:1 for a large graphic." if r < 4.5 else "Passes 4.5:1 and survives at very small sizes."}</p></div>')
    return f'<div class="gx c3">{out}</div>'

# ============================================================ print and one colour
def naive_cmyk(h):
    r, g, b = [v / 255 for v in rgb(h)]; k = 1 - max(r, g, b)
    if k >= 1: return (0, 0, 0, 100)
    return tuple(round(100 * v) for v in ((1 - r - k) / (1 - k), (1 - g - k) / (1 - k), (1 - b - k) / (1 - k), k))

def min_gap_ratio():
    wd = final_word(); gaps = [g for n, g in min_ink_gaps(wd) if 'A' in n]
    # smallest ink gap beside either A, in units of cap height (the closest approach, not the average)
    return min(gaps) / CAP

def fig_print():
    kraft = '#CBA982'
    items = [('Full colour on white', 'a1', MID, CRIM, '#fff'), ('One colour, black', 'mono', '#111', None, '#fff'),
             ('One colour, Midnight', 'mono', MID, None, '#fff'), ('Reversed out of black', 'mono', '#fff', None, '#111'),
             ('One colour on stock', 'mono', '#1A1208', None, kraft), ('Reversed, Midnight with lifted crimson', 'a1', '#fff', DK, MID)]
    cells = ''
    for lab, t, fg, acc, bg in items:
        cells += f'<div class="cellx"><p class="lab">{lab}</p><div class="stage" style="background:{bg};border-color:{bg}">{wordmark_svg(t, fg=fg, acc=acc or fg, w=250)}</div></div>'
    cm = ''.join(f'<tr><td><span class="swatch" style="background:{c}"></span>{n}</td><td class="mono">{c}</td><td class="mono">{naive_cmyk(c)[0]} {naive_cmyk(c)[1]} {naive_cmyk(c)[2]} {naive_cmyk(c)[3]}</td></tr>' for n, c in (('Midnight', MID), ('Crimson', CRIM), ('Mist', MIST)))
    # actual-size strip at 20 mm and 25 mm (browser mm are nominal on screen)
    mm = ''.join(f'<div style="text-align:center"><div style="width:{w}mm">{wordmark_svg("a1", w=None, cls="mmw")}</div><small class="small">{w} mm</small></div>' for w in (20, 25, 40))
    gapmm = 20 * min_gap_ratio() * CAP / final_word().W
    return f'''<div class="gx c3">{cells}</div>
<div class="gx c2" style="margin-top:14px"><div class="cellx"><p class="lab">Actual size, nominal on screen</p><div class="row" style="gap:28px;align-items:flex-end">{mm}</div>
<p class="n">The coloured A never touches another letter. Its closest approach to a neighbour is {min_gap_ratio()*100:.0f}% of the cap height, which is {gapmm:.2f} mm at the 20 mm minimum width. Typical press registration is 0.1 to 0.2 mm, so {'no trap or overprint is needed' if gapmm > 0.4 else 'check trapping with the printer'}.</p></div>
<div class="cellx"><p class="lab">Starting values for a printer\u2019s proof</p><table class="tbl3"><tr><th>Colour</th><th>RGB</th><th>CMYK (naive)</th></tr>{cm}</table>
<p class="n">The CMYK figures come from a plain mathematical conversion. They are a starting point, not a press specification. A printer should proof against a profile and match Midnight and Crimson to a spot ink if the job warrants it.</p></div></div>'''

# ============================================================ compact A
SMALL_A = AParams(.96, 1.28, 1.35, 'small cut')
def small_a_svg(fg, scale=0.66):
    polys, Wa = a_polys(SMALL_A, 100); H = CAP; s = scale * 100 / max(Wa, H); ox = 50 - Wa * s / 2; oy = 50 + H * s / 2
    return ''.join(f'<polygon points="{" ".join(f"{f(ox+x*s)},{f(oy-y*s)}" for x, y in P)}" fill="{fg}"/>' for P in polys)

def fig_compact():
    out = ''
    variants = [('Midnight, white A', MID, lambda: corp_a_svg('#fff'), 'App icon and default favicon'),
                ('Midnight, lifted crimson A', MID, lambda: corp_a_svg(DK, DK, 'full'), 'Dark surfaces, brand-coloured'),
                ('White, crimson A', '#fff', lambda: corp_a_svg(CRIM, CRIM, 'full'), 'Light avatar, matches the wordmark'),
                ('White, Midnight A', '#fff', lambda: corp_a_svg(MID), 'One-colour use')]
    for lab, bg, fn, use in variants:
        bdr = ' style="border:1px solid #D0D5DD;border-radius:22%"' if bg == '#fff' else ''
        sizes = ''.join(f'<div class="col"><span{bdr if False else ""} style="display:block;line-height:0;{"outline:1px solid #D0D5DD;border-radius:22%" if bg == "#fff" else ""}">{tile(fn(), bg, s, rx=22.4)}</span><small class="small">{s}</small></div>' for s in (64, 32, 24, 16))
        out += f'<div class="cellx"><p class="lab">{lab}</p><div class="row" style="gap:14px;align-items:flex-end">{sizes}</div><p class="n">{use}</p></div>'
    # the 16 px issue and its exception
    std = tile(corp_a_svg('#fff'), MID, 16); sm = tile(small_a_svg('#fff'), MID, 16)
    stdb = tile(corp_a_svg('#fff'), MID, 128); smb = tile(small_a_svg('#fff'), MID, 128)
    h16 = CAP * 0.58 * 100 / 73 / 100 * 16
    exc = (f'<div class="cellx"><p class="lab">The one exception: favicon at 16 px</p><div class="row" style="gap:30px;align-items:flex-end">'
           f'<div class="col">{std}<small class="small">approved</small></div><div class="col">{sm}<small class="small">small cut</small></div>'
           f'<div class="col">{stdb}<small class="small">approved \u00d7 8</small></div><div class="col">{smb}<small class="small">small cut \u00d7 8</small></div></div>'
           f'<p class="n">At 16 px the approved A is {h16:.1f} px tall with legs about 1.4 px wide, which anti-aliases to grey. The small cut keeps the same drawing with legs 21% heavier, a flatter apex and 14% more height. Use it for 16 px only.</p></div>')
    return f'<div class="gx c4">{out}</div><div style="margin-top:14px">{exc}</div>'

# ============================================================ size and clear space
def fig_clear():
    wd = final_word(); W, H = wd.W, wd.H; c = H
    inner = treated(wd, 'a1', MID, CRIM)
    x = f'<rect x="{-c}" y="{-c}" width="{f(W+2*c)}" height="{f(H+2*c)}" fill="none" stroke="#98A2B3" stroke-dasharray="4 4"/><rect x="0" y="0" width="{f(W)}" height="{f(H)}" fill="none" stroke="#98A2B3" stroke-width=".5"/>'
    marks = ''.join(f'<rect x="{xx}" y="{yy}" width="{c}" height="{c}" fill="{CRIM}" opacity=".12"/>' for xx, yy in ((-c, -c), (W, -c), (-c, H), (W, H)))
    cs = (f'<svg viewBox="{-c-6} {-c-6} {f(W+2*c+12)} {f(H+2*c+12)}" width="100%">{marks}{x}{inner}'
          f'<text x="{-c/2}" y="{H/2+4}" font-size="14" text-anchor="middle" font-family="Inter" fill="{CRIM}">X</text><text x="{W+c/2}" y="{H/2+4}" font-size="14" text-anchor="middle" font-family="Inter" fill="{CRIM}">X</text></svg>')
    ws = ''.join(f'<div class="col"><div style="border:1px solid #EAECF0;padding:8px">{wordmark_svg("a1", w=w)}</div><small class="small">{w} px</small></div>' for w in (64, 80, 96, 120, 160))
    a = a_only_svg(FINAL_A, MID, 70)
    pol, Wa = a_polys(FINAL_A, 100)
    ac = (f'<svg viewBox="-24 -24 {f(Wa+48)} {f(CAP+48)}" height="150"><rect x="-{Wa/3:.1f}" y="-{Wa/3:.1f}" width="{f(Wa*5/3)}" height="{f(CAP+Wa*2/3)}" fill="none" stroke="#98A2B3" stroke-dasharray="3 3"/>'
          f'<g transform="translate(0 0)">' + ''.join(f'<polygon points="{" ".join(f"{f(xx)},{f(CAP-yy)}" for xx, yy in P)}" fill="{MID}"/>' for P in pol) + f'</g><text x="-{Wa/6:.1f}" y="{CAP/2+3}" font-size="9" text-anchor="middle" font-family="Inter" fill="{CRIM}">\u2153</text></svg>')
    return f'''<div class="gx c2"><div class="cellx"><p class="lab">Clear space: X is the cap height of the wordmark</p><div class="stage">{cs}</div></div>
<div class="cellx"><p class="lab">Minimum size</p><div class="row" style="gap:14px;align-items:flex-end">{ws}</div>
<p class="n"><b>Wordmark:</b> 80 px wide on screen (cap height 9 px), 20 mm in print. Below that, use the compact A. Lockups with a descriptor: 92 px wide wordmark (cap height 10 px). <b>Compact A:</b> 16 px as a favicon (small cut), 24 px elsewhere. Clear space for the compact A is one third of its width.</p><div class="stage" style="margin-top:8px;padding:10px">{ac}</div></div></div>'''

# ============================================================ Accord beside the corporate A
def fig_accord_pair():
    gi = [g[0] for g in GLYPHS].index('Accord'); ci = corp_icon; sil = lambda fn, c='#000': tile(glyph_svg(fn, c), '#fff', 120, rx=22.4)
    big = f'<div class="row" style="gap:22px;align-items:flex-end">{corp_icon(150)}{product_icon(gi, 150)}</div>'
    mid = f'<div class="row" style="gap:18px;align-items:flex-end">{corp_icon(60)}{product_icon(gi, 60)}{corp_icon(40)}{product_icon(gi, 40)}{corp_icon(29)}{product_icon(gi, 29)}</div>'
    mono = f'<div class="row" style="gap:22px"><div style="border:1px solid #D0D5DD;border-radius:12px">{tile(corp_a_svg("#000"), "#fff", 100)}</div><div style="border:1px solid #D0D5DD;border-radius:12px">{tile(glyph_svg(split_disc(), "#000"), "#fff", 100)}</div></div>'
    Rc = glyph_raster(corp_a_ops()); Ra = glyph_raster(split_disc()); iou = (Rc & Ra).sum() / (Rc | Ra).sum()
    return (f'<div class="gx c3"><div class="cellx"><p class="lab">Corporate A and Accord</p>{big}</div><div class="cellx"><p class="lab">At 60, 40 and 29 px</p>{mid}</div>'
            f'<div class="cellx"><p class="lab">Shape alone</p>{mono}<p class="n">The A is a slanted chevron with an open base. Accord is a closed disc. Their silhouettes overlap by {iou*100:.0f}% (0% is no overlap). The A keeps its Midnight tile, so the corporate icon is the only dark one in the family.</p></div></div>')
