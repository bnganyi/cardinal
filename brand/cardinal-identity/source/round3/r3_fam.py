"""Round 3: product family figures."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from r3_figs import *
from r2lib import lab as labcolor

GI = {g[0]: i for i, g in enumerate(GLYPHS)}
KEYGI = {g[2]: i for i, g in enumerate(GLYPHS) if g[2]}

def lk(key, treat='a1', dark=False, h=30, **kw):
    if dark: return lockup_svg(key, treat, fg='#fff', acc=DK, dcol=pcol_dark(key), h=h, **kw)[0]
    return lockup_svg(key, treat, h=h, **kw)[0]

# ============================================================ lockups, desktop and mobile
def fig_lockups():
    light = ''.join(f'<div class="stage" style="justify-items:start;padding:16px 22px">{lk(k, h=30)}</div>' for k, *_ in PRODUCTS)
    dark = ''.join(f'<div class="stage mid" style="justify-items:start;padding:16px 22px">{lk(k, dark=True, h=30)}</div>' for k, *_ in PRODUCTS)
    # mobile header strips at 390 px: short (PEOPLE) and long (PROCUREMENT) names
    def hdr(k, dark):
        bg = MID if dark else '#fff'; ic = '#fff' if dark else MID
        s = lk(k, dark=dark, h=17)
        return (f'<div style="width:390px;background:{bg};border:1px solid #E4E7EC;display:flex;align-items:center;justify-content:space-between;padding:14px 16px">{s}'
                f'<svg viewBox="0 0 24 24" width="24" height="24"><path d="M4 8h16M4 16h16" stroke="{ic}" stroke-width="2" stroke-linecap="round"/></svg></div>')
    mob = f'<div class="gx c2"><div style="overflow:auto">{hdr("people", False)}<div style="height:8px"></div>{hdr("procurement", False)}</div><div style="overflow:auto">{hdr("people", True)}<div style="height:8px"></div>{hdr("procurement", True)}</div></div>'
    w_long = lockup_svg('procurement', h=17)[1] / 73 * 17
    return (f'<div class="gx c2"><div class="gx">{light}</div><div class="gx">{dark}</div></div>'
            f'<h4 style="margin:26px 0 10px">Mobile header at 390 px, short and long names</h4>{mob}'
            f'<p class="small">The longest lockup, CARDINAL PROCUREMENT, is {w_long:.0f} px wide at the mobile header height of 17 px, inside the {390-32-24-8} px available. On a viewport narrower than about 340 px a stacked form (descriptor under the wordmark) would be needed; it is not drawn in this round.</p>')

# ============================================================ colours
def fig_colours():
    rows = ''
    for k, l, cat, c in PRODUCTS:
        nearest = min(((s, hdist(c, v['c'])) for s, v in STATUS.items()), key=lambda t: t[1])
        d = pcol_dark(k)
        Lc = labcolor(c)[0]
        rows += (f'<tr><td><span class="swatch" style="background:{c}"></span><b>{l.title()}</b></td><td class="mono">{c}</td><td>{contrast(c, WHITE):.1f}</td><td>{contrast(c, MIST):.1f}</td>'
                 f'<td class="mono">{d}</td><td>{contrast(d, MID):.1f}</td><td>{nearest[1]:.0f}\u00b0 from {nearest[0]}</td><td>{Lc:.0f}</td></tr>')
    st = ''.join(f'<span class="swatch" style="background:{v["c"]}" title="{s}"></span>' for s, v in STATUS.items())
    return (f'<div class="cellx" style="overflow:auto"><table class="tbl3"><tr><th>Product</th><th>Colour</th><th>On white</th><th>On mist</th><th>Lifted for Midnight</th><th>Contrast on Midnight</th><th>Nearest status hue</th><th>Lightness</th></tr>{rows}</table>'
            f'<p class="n">Status colours for reference: {st} Error, warning, success, information. Contrast is WCAG 2, text threshold 4.5:1. Hue distance is the angle on the HSL wheel. Two product colours sit closer to a status hue than the 30\u00b0 I aimed for: People (teal) is {hdist(PCOL["people"], STATUS["info"]["c"]):.0f}\u00b0 from information blue and Connect (indigo) {hdist(PCOL["connect"], STATUS["info"]["c"]):.0f}\u00b0. They are deep and muted where the status colours are bright, and a status is always shown with an icon and a word, but this is the weakest point of the palette and needs checking on real screens.</p></div>')

# ============================================================ balance between accent A and descriptor
def fig_balance():
    cases = [('A1 + descriptor', 'a1', False, 'Crimson A and a coloured descriptor, both at full strength.'), ('Subtle tip + descriptor', 'tip1', False, 'A quieter crimson with the coloured descriptor.'), ('Neutral wordmark + descriptor', 'mono', True, 'One-colour master, the descriptor carries the colour.')]
    out = ''
    for lab, t, neutral, note in cases:
        out += (f'<div class="cellx"><p class="lab">{lab}</p>' + ''.join(f'<div class="stage" style="margin-bottom:6px;justify-items:start;padding:14px 18px">{lockup_svg(k, t, h=24, wm_neutral=neutral)[0]}</div>' for k in ('people', 'connect', 'procurement'))
                + f'<div class="stage mid" style="justify-items:start;padding:14px 18px">{lockup_svg("accord", t, fg="#fff", acc=DK, dcol=pcol_dark("accord"), h=24, wm_neutral=neutral)[0]}</div><p class="n">{note}</p></div>')
    return f'<div class="gx c3">{out}</div>'

# ============================================================ Accord across placements
def fig_accord_continuity():
    k = 'accord'; c = PCOL[k]; gi = KEYGI[k]
    items = [PRODUCTS[i] for i in (0, 1, 2, 3)]
    sw = ''.join(f'<div class="it{" on" if kk == k else ""}" style="--pc:{PCOL[kk]}">{product_icon(KEYGI[kk], 30)}<div><b style="font-weight:600">{lab.title()}</b><small>{cat}</small></div></div>' for kk, lab, cat, _ in [PRODUCTS[i] for i in (0, 1, 2, 3, 4)])
    switcher = f'<div class="switcher" style="--pc:{c}">{sw}</div>'
    bar = (f'<div class="appbar" style="--pc:{c}"><div class="top3">{lk(k, "mono", h=16)}<span class="grow"></span>{product_icon(gi, 26)}</div><div class="body3"><i style="width:40%"></i><i style="width:92%"></i><i style="width:78%"></i><i style="width:84%"></i></div></div>')
    card = (f'<a class="pc" style="--pc:{c};max-width:260px"><i class="rule"></i>{product_icon(gi, 52)}<div class="pn"><b>ACCORD</b></div><p>Membership</p><em>Learn more \u2192</em></a>')
    cover = (f'<div class="cover2" style="--pc:{c};max-width:230px"><i class="bandc"></i><div>{lk(k, "a1", h=14)}</div><div style="align-self:end"><small>Report</small><h3>Sample Organisation, annual review</h3><p>December 2026</p></div><div style="font:10px Inter;color:#98A2B3;margin-top:18px">Cardinal ICT Limited</div></div>')
    sign = phone_signin(k, 290)
    icon = f'<div class="row" style="gap:14px;align-items:flex-end">{product_icon(gi, 96)}{product_icon(gi, 60)}{product_icon(gi, 29)}</div>'
    lock = f'<div class="stage" style="justify-items:start;padding:18px 22px;margin-bottom:8px">{lk(k, h=34)}</div><div class="stage mid" style="justify-items:start;padding:18px 22px">{lk(k, dark=True, h=34)}</div>'
    cells = [('Descriptor lockup', lock), ('App icon', icon), ('Product switcher', switcher), ('Sign-in identity', sign), ('Application header', bar), ('Website product card', card), ('Document cover', cover)]
    return '<div class="gx c3">' + ''.join(f'<div class="cellx"><p class="lab">{n}</p>{h}</div>' for n, h in cells) + '</div>'

# ============================================================ apps on a phone; shape and small size
def fig_apps():
    names = ['People', 'Accord', 'Connect', 'Trade']
    small = ''
    for s in (60, 40, 29, 20):
        col = ''.join(product_icon(GI[n], s) for n in names) + corp_icon(s)
        gry = ''.join(f'<span style="filter:grayscale(1);display:inline-block;line-height:0">{product_icon(GI[n], s)}</span>' for n in names) + f'<span style="filter:grayscale(1);display:inline-block;line-height:0">{corp_icon(s)}</span>'
        small += f'<div class="cellx"><p class="lab"><b>{s}</b>px</p><div class="row" style="gap:10px">{col}</div><div class="row" style="gap:10px;margin-top:8px">{gry}</div></div>'
    sil = ''.join(f'<div class="col">{tile(glyph_svg(GLYPHS[GI[n]][1](), "#000"), "#fff", 96)}<small class="small">{n}</small></div>' for n in names) + f'<div class="col">{tile(corp_a_svg("#000"), "#fff", 96)}<small class="small">Cardinal</small></div>'
    # pairwise overlap among the five
    R = {n: glyph_raster(GLYPHS[GI[n]][1]()) for n in names + ['Procurement']}; R['Cardinal'] = glyph_raster(corp_a_ops())
    worst = max(((R[a] & R[b]).sum() / (R[a] | R[b]).sum(), a, b) for i, a in enumerate(R) for b in list(R)[i + 1:])
    return (f'<div class="gx hm" style="grid-template-columns:minmax(0,420px) minmax(0,1fr);align-items:start"><div>{phonefit(phone_home())}</div><div class="gx"><div class="cellx"><p class="lab">Shape alone (black on white)</p><div class="row" style="gap:12px">{sil}</div>'
            f'<p class="n">The closest pair among the five products and the corporate A overlaps by {worst[0]*100:.0f}% ({worst[1]} and {worst[2]}); 100% would be identical. In greyscale the tiles converge (lightness 35 to 47), so the shapes, not the colours, carry recognition.</p></div>'
            f'<div class="cellx"><p class="lab">Colour, then greyscale, at iOS sizes</p><div class="gx">{small}</div></div></div></div>')

# ============================================================ growth to twenty
DOMAIN = {  # product -> domain colour key (a domain, not a product, owns a hue)
    'People': 'people', 'Care': 'people', 'Learning': 'people', 'Support': 'people',
    'Accord': 'accord', 'Events': 'accord', 'Identity': 'accord',
    'Connect': 'connect', 'Ledger': 'connect', 'Insight': 'connect',
    'Trade': 'trade', 'Inventory': 'trade', 'Logistics': 'trade', 'Fleet': 'trade',
    'Procurement': 'procurement', 'Compliance': 'procurement', 'Assets': 'procurement', 'Land': 'procurement', 'Projects': 'procurement', 'Archive': 'procurement',
}
def fig_growth():
    tiles = ''
    for i, (n, fn, key) in enumerate(GLYPHS):
        tiles += f'<div class="col">{tile(glyph_svg(fn(), "#fff"), PCOL[DOMAIN[n]], 74, title=n)}<small class="small">{n}{"" if key else "*"}</small></div>'
    mono = ''.join(f'<div class="col">{tile(glyph_svg(fn(), "#000"), "#fff", 74, title=n)}</div>' for n, fn, key in GLYPHS)
    R = [glyph_raster(g[1]()) for g in GLYPHS]
    pairs = sorted(((R[i] & R[j]).sum() / (R[i] | R[j]).sum(), GLYPHS[i][0], GLYPHS[j][0]) for i in range(20) for j in range(i + 1, 20))
    worst = pairs[-1]; med = pairs[len(pairs) // 2][0]
    return (f'<div class="cellx"><p class="lab">Twenty products, five domain colours</p><div class="row" style="gap:12px">{tiles}</div>'
            f'<p class="n">Colour belongs to a domain (workforce, membership, money, commerce, public sector), never to one product, so a sixth, tenth or twentieth product joins a family and needs only a new shape. * = illustrative name, not a plan.</p></div>'
            f'<div class="cellx" style="margin-top:14px"><p class="lab">The same twenty by shape alone</p><div class="row" style="gap:12px">{mono}</div>'
            f'<p class="n">Silhouette overlap across all 190 pairs: median {med*100:.0f}%, closest {worst[0]*100:.0f}% ({worst[1]} and {worst[2]}). {'Those two should be redrawn before they ship together. ' if worst[0] > 0.7 else 'None is close enough to need redrawing. '}Overlap is a crude measure (every glyph fills a similar square), so treat it as a screen.</p></div>')

# ============================================================ Sora Light check
def stem_px(face, ref_cap_px):
    """stem width in px of a capital I at a given cap height."""
    gb = face.glyph_bounds('I', 100); return (gb[2] - gb[0]) / (face.cap * 100) * ref_cap_px

def fig_light():
    rows = ''
    for H in (8, 10, 12, 14, 16, 20, 24):
        dcap = H * 0.60
        sl, sr = stem_px(SORA_L, dcap), stem_px(SORA_R, dcap)
        a = lockup_svg('connect', h=H, face=SORA_L)[0]; b = lockup_svg('connect', h=H, face=SORA_R)[0]
        rows += (f'<tr><td>{H} px</td><td>{dcap:.1f} px</td><td>{sl:.2f} px</td><td>{a}</td><td>{sr:.2f} px</td><td>{b}</td></tr>')
    ctr = ''.join(f'<td>{contrast(PCOL[k], WHITE):.1f}</td>' for k, *_ in PRODUCTS)
    return (f'<div class="cellx" style="overflow:auto"><table class="tbl3"><tr><th>Wordmark cap height</th><th>Descriptor cap height</th><th>Light stem</th><th>Light (approved)</th><th>Regular stem</th><th>Regular (exception)</th></tr>{rows}</table>'
            f'<p class="n">Rendered at actual size (one CSS pixel per pixel; view at 100% zoom). Sora Light capitals have a stem of about 0.07 of the cap height. The issue: at a wordmark cap height of 10 px the Light stem is 0.62 px and the descriptor greys out; at 12 px it is 0.75 px and holds. Exception proposed: when the wordmark cap height is under 12 px, set the descriptor in Sora Regular (stem 0.64 px at 8 px, 0.81 px at 10 px). Everything else is unchanged. Below 10 px, use the wordmark alone.</p></div>')
