"""Corporate stationery for each direction, as SVG (mm units). Sample content is placeholder only."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brand import *

CONTACT = ["cardinal.example", "hello@cardinal.example", "+254 700 000 000", "[Street address], Kenya"]
LEGAL = "Cardinal ICT  ·  Registered in Kenya  ·  [Registration number and registered office to be inserted]"

def place(lock, x, y, h=None, w=None):
    inner, lw, lh = lock
    s = (h / lh) if h else (w / lw)
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">{inner}</g>', lw * s, lh * s

def txt(x, y, s, size=2.6, fill='#111', anchor='start', fam='Inter', weight=400, ls=0, extra=''):
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{fam}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" letter-spacing="{ls}" {extra}>{s}</text>')

def greek(x, y, w_list, gap=4.2, h=1.5, fill='#E7E9EE'):
    return ''.join(f'<rect x="{f(x)}" y="{f(y + i*gap)}" width="{f(w)}" height="{h}" rx="{h/2}" fill="{fill}"/>' for i, w in enumerate(w_list))

def body(ink, mute, greekc, x=20, y0=66, fam='Inter', date_x=None, date_anchor='start', tab=False):
    o = txt(date_x if date_x is not None else x, y0, "16 December 2026", 2.7, mute, date_anchor, fam,
            extra='style="font-variant-numeric:tabular-nums"')
    for i, l in enumerate(["Ms Jane Doe", "Finance Director", "Sample Organisation Ltd", "[Address line]"]):
        o += txt(x, y0 + 12 + i * 4.6, l, 2.8, ink if i == 0 else mute, weight=600 if i == 0 else 400, fam=fam)
    o += txt(x, y0 + 40, "Dear Ms Doe,", 2.9, ink, fam=fam)
    o += greek(x, y0 + 47, [170, 168, 171, 120], fill=greekc)
    o += greek(x, y0 + 67, [169, 172, 166, 171, 90], fill=greekc)
    o += greek(x, y0 + 91, [170, 160, 172, 140], fill=greekc)
    o += txt(x, y0 + 116, "Yours sincerely,", 2.9, ink, fam=fam)
    o += txt(x, y0 + 134, "Amani Njeri", 3.1, ink, weight=600, fam=fam)
    o += txt(x, y0 + 138.6, "Customer Partnerships", 2.7, mute, fam=fam)
    return o

def wrap(inner, w, h, bg=None, defs=''):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="display:block">{defs}{b}{inner}</svg>'

# ------------------------------------------------------------------------------------------ A
def A_letterhead():
    d = DIRS['A']; o = ''
    # faint watermark crest, bleeding off the lower right
    lk, lw, lh = place(d.lockup('color'), 20, 17, h=11); o += lk
    for i, l in enumerate(CONTACT): o += txt(190, 19 + i * 3.9, l, 2.5, SLATE, 'end')
    o += f'<rect x="20" y="40" width="170" height=".3" fill="#C9CDD3"/>'
    o += body(d.CHAR, SLATE, '#E7E9EE')
    o += txt(20, 285, LEGAL, 2.1, '#8A8F98')
    o += f'<rect y="291" width="210" height="6" fill="{RED}"/>'
    return wrap(o, 210, 297, WHITE)

def A_card_front():
    d = DIRS['A']
    sym = f'<g transform="translate(26.5 9.5) scale(.30)">{d.sym("onbrand")}</g>'
    return wrap(sym + txt(42.5, 47.5, "Cardinal", 4.2, WHITE, 'middle', 'Manrope', 800), 85, 55, RED)

def A_card_back():
    d = DIRS['A']; o = ''
    lk, w, h = place(d.lockup('color'), 7, 7, h=6.2); o += lk
    o += txt(7, 33, "Amani Njeri", 4.0, d.CHAR, weight=700, fam='Manrope')
    o += txt(7, 37.6, "Customer Partnerships", 2.6, SLATE)
    for i, l in enumerate(["+254 700 000 000", "amani@cardinal.example", "cardinal.example"]):
        o += txt(7, 44 + i * 3.5, l, 2.3, d.CHAR)
    o += f'<rect x="0" y="52" width="85" height="3" fill="{RED}"/>'
    return wrap(o, 85, 55, WHITE)

def A_envelope():
    d = DIRS['A']; o = ''
    lk, w, h = place(d.lockup('color'), 12, 12, h=9); o += lk
    o += txt(12, 29, "Cardinal  ·  [Street address], Kenya", 2.4, SLATE)
    for i, (l, wt) in enumerate([("Ms Jane Doe", 600), ("Sample Organisation Ltd", 400), ("[Address line]", 400), ("[City]", 400)]):
        o += txt(112, 62 + i * 5.2, l, 3.6, d.CHAR if i == 0 else SLATE, weight=wt)
    o += f'<rect x="212" y="0" width="8" height="110" fill="{RED}"/>'
    return wrap(o, 220, 110, WHITE)

# ------------------------------------------------------------------------------------------ B
def B_letterhead():
    d = DIRS['B']; o = ''
    for i in range(0, 52):
        y = 20 + i * 5; major = (i % 5 == 0)
        o += f'<rect x="{9 if major else 10.6}" y="{y}" width="{4.4 if major else 2.8}" height=".25" fill="{"#8E9AB2" if major else "#D5DAE5"}"/>'
        if major and i < 51: o += txt(7.4, y + 0.8, f"{i*5:03d}", 1.5, '#8E9AB2', 'end', 'Plex Mono')
    o += f'<polygon points="8.6,16.6 11.2,16.6 9.9,13.6" fill="{RED}"/>'
    lk, w, h = place(d.lockup('color'), 22, 15, h=12.5); o += lk
    for i, l in enumerate(CONTACT): o += txt(190, 18 + i * 3.7, l.upper(), 2.0, SLATE, 'end', 'Plex Mono', ls=.2)
    o += f'<rect x="22" y="40" width="168" height=".3" fill="#0B1220"/>'
    o += body('#0B1220', SLATE, '#E5E9F1', x=22)
    o += txt(22, 285, "CARDINAL ICT  /  REG. NO. [TO BE INSERTED]  /  REGISTERED IN KENYA", 1.9, '#8E9AB2', 'start', 'Plex Mono', ls=.25)
    o += txt(190, 285, "000°", 1.9, RED, 'end', 'Plex Mono', 500, ls=.25)
    return wrap(o, 210, 297, WHITE)

def B_card_front():
    d = DIRS['B']; o = ''
    o += f'<g transform="translate(36 -14) scale(.72)" opacity=".55">{d.sym("reverse")}</g>'
    lk, w, h = place(d.lockup('reverse'), 7, 41.5, h=6.4); o += lk
    return wrap(o, 85, 55, d.MIDN)

def B_card_back():
    d = DIRS['B']; o = ''
    lk, w, h = place(d.lockup('color'), 7, 7, h=6.4); o += lk
    o += txt(7, 32, "Amani Njeri", 3.8, d.MIDN, weight=600, fam='Sora')
    o += txt(7, 36.4, "CUSTOMER PARTNERSHIPS", 1.9, SLATE, 'start', 'Plex Mono', ls=.2)
    for i, l in enumerate(["+254 700 000 000", "amani@cardinal.example", "cardinal.example"]):
        o += txt(7, 43.5 + i * 3.4, l.upper(), 1.95, d.MIDN, 'start', 'Plex Mono', ls=.15)
    o += f'<polygon points="78,7 82,7 80,3.2" fill="{RED}"/>'
    return wrap(o, 85, 55, WHITE)

def B_envelope():
    d = DIRS['B']; o = ''
    o += f'<g transform="translate(150 -30) scale(1.0)" opacity=".16">{d.sym("reverse")}</g>'
    lk, w, h = place(d.lockup('reverse'), 12, 12, h=10); o += lk
    for i, (l, wt) in enumerate([("Ms Jane Doe", 600), ("Sample Organisation Ltd", 400), ("[Address line]", 400), ("[City]", 400)]):
        o += txt(112, 62 + i * 5.2, l, 3.6, WHITE if i == 0 else '#AEB8CC', weight=wt)
    return wrap(o, 220, 110, d.MIDN)

# ------------------------------------------------------------------------------------------ C
def _c_rule(y, h=2.6, x0=0, w=210):
    # the "lap" rule: red bar stepping into burgundy bar, echoing the joint in the C
    j = x0 + w * 0.52
    return (f'<rect x="{x0}" y="{y}" width="{f(j-x0+6)}" height="{h}" fill="{RED}"/>'
            f'<rect x="{f(j-6)}" y="{f(y+h)}" width="{f(x0+w-j+6)}" height="{h}" fill="{BUR}"/>')

def C_letterhead():
    d = DIRS['C']; o = ''
    mark = d.mark(tint(RED, .93), tint(BUR, .90))
    o += f'<g transform="translate(112 168) scale(1.62)">{mark}</g>'
    o += _c_rule(0, 2.4)
    lk, w, h = place(d.lockup('color'), 20, 16, h=12); o += lk
    for i, l in enumerate(CONTACT): o += txt(190, 19 + i * 3.9, l, 2.5, SLATE, 'end')
    o += body(MID, SLATE, '#E7EBF1')
    o += txt(20, 285, LEGAL, 2.1, '#8A93A3')
    return wrap(o, 210, 297, WHITE)

def C_card_front():
    d = DIRS['C']
    inner, lw, lh = d.lockup('reverse')
    h = 9.5; k = h / lh
    return wrap(f'<g transform="translate({f((85 - lw*k)/2)} {f((55 - h)/2)}) scale({f(k)})">{inner}</g>', 85, 55, MID)

def C_card_back():
    d = DIRS['C']; o = ''
    o += _c_rule(0, 1.8, 0, 85)
    lk, w, h = place(d.lockup('color'), 7, 8, h=6.6); o += lk
    o += txt(7, 32, "Amani Njeri", 4.0, MID, weight=600, fam='Outfit')
    o += txt(7, 36.6, "Customer Partnerships", 2.6, SLATE)
    for i, l in enumerate(["+254 700 000 000", "amani@cardinal.example", "cardinal.example"]):
        o += txt(7, 43.5 + i * 3.5, l, 2.3, MID)
    return wrap(o, 85, 55, WHITE)

def C_envelope():
    d = DIRS['C']; o = ''
    o += _c_rule(0, 3, 0, 220)
    lk, w, h = place(d.lockup('color'), 12, 14, h=10); o += lk
    o += f'<g transform="translate(172 54) scale(.42)">{d.mark(tint(RED,.9), tint(BUR,.86))}</g>'
    for i, (l, wt) in enumerate([("Ms Jane Doe", 600), ("Sample Organisation Ltd", 400), ("[Address line]", 400), ("[City]", 400)]):
        o += txt(104, 62 + i * 5.2, l, 3.6, MID if i == 0 else SLATE, weight=wt)
    return wrap(o, 220, 110, WHITE)

# ------------------------------------------------------------------------------------------ D
def D_letterhead():
    d = DIRS['D']; o = ''
    o += f'<rect x="14" y="0" width=".5" height="297" fill="{RED}"/>'           # the cardinal rule: the red ledger margin
    lk, w, h = place(d.lockup('color'), 22, 16, h=11); o += lk
    for i, l in enumerate(CONTACT): o += txt(190, 19 + i * 3.9, l, 2.4, '#5B5346', 'end')
    o += f'<rect x="22" y="38" width="168" height=".35" fill="{d.INK}"/><rect x="22" y="39.3" width="168" height=".15" fill="{d.INK}"/>'
    o += body(d.INK, '#5B5346', '#E4DCCB', x=22)
    o += txt(22, 285, LEGAL, 2.1, d.STONE, 'start', 'Inter')
    return wrap(o, 210, 297, d.PAPER)

def D_card_front():
    d = DIRS['D']; o = ''
    o += f'<rect x="8" y="0" width=".4" height="55" fill="{LRED}"/>'
    o += f'<g transform="translate(26 3.4) scale(.36)">{d.sym("reverse")}</g>'
    return wrap(o, 85, 55, d.INK)

def D_card_back():
    d = DIRS['D']; o = ''
    o += f'<rect x="8" y="0" width=".4" height="55" fill="{RED}"/>'
    lk, w, h = place(d.lockup('color'), 13, 8, h=6.8); o += lk
    o += txt(13, 31, "Amani Njeri", 4.3, d.INK, weight=600, fam='Fraunces')
    o += txt(13, 35.6, "Customer Partnerships", 2.5, '#5B5346')
    for i, l in enumerate(["+254 700 000 000", "amani@cardinal.example", "cardinal.example"]):
        o += txt(13, 43 + i * 3.5, l, 2.3, d.INK)
    return wrap(o, 85, 55, d.PAPER)

def D_envelope():
    d = DIRS['D']; o = ''
    o += f'<rect x="20" y="0" width=".5" height="110" fill="{RED}"/>'
    lk, w, h = place(d.lockup('color'), 28, 14, h=9.5); o += lk
    for i, (l, wt) in enumerate([("Ms Jane Doe", 600), ("Sample Organisation Ltd", 400), ("[Address line]", 400), ("[City]", 400)]):
        o += txt(112, 62 + i * 5.2, l, 3.6, d.INK if i == 0 else '#5B5346', weight=wt)
    return wrap(o, 220, 110, d.PAPER)

STATIONERY = {
    'A': dict(letterhead=A_letterhead, front=A_card_front, back=A_card_back, envelope=A_envelope),
    'B': dict(letterhead=B_letterhead, front=B_card_front, back=B_card_back, envelope=B_envelope),
    'C': dict(letterhead=C_letterhead, front=C_card_front, back=C_card_back, envelope=C_envelope),
    'D': dict(letterhead=D_letterhead, front=D_card_front, back=D_card_back, envelope=D_envelope),
}
