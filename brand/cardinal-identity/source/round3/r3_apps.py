"""Round 3: the identity as a working company. Eight finished applications plus the product family in use. Placeholders throughout."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from r3_ui import *

DK = lift(CRIM, MID, 3.0)               # crimson as used on Midnight
def wm(h=None, w=None, treat='a1', on='light', cls=''):
    if on == 'dark': return wordmark_svg(treat, fg='#fff', acc=DK, h=h, w=w, cls=cls)
    return wordmark_svg(treat, fg=MID, acc=CRIM, h=h, w=w, cls=cls)

def fit(inner, w, cls='', mx=None):
    """A mock drawn at a fixed design width, scaled to its container by a tiny script (mx caps the scale)."""
    return f'<div class="fitbox {cls}" data-w="{w}"{f" data-max={mx}" if mx else ""}><div class="fitin" style="width:{w}px">{inner}</div></div>'
def phonefit(inner): return fit(inner, 390, mx=1)

BIGA = None
def big_a(fg, w=420, op=1.0, stroke=False):
    """The corporate A drawn large, same geometry as the wordmark's A."""
    polys, Wa = a_polys(FINAL_A, 100); H = CAP
    d = ' '.join('M' + ' L'.join(f'{f(x)} {f(H - y)}' for x, y in P) + ' Z' for P in polys)
    return f'<svg viewBox="0 0 {f(Wa)} {f(H)}" width="{w}" style="display:block" aria-hidden="true"><path d="{d}" fill="{fg}" opacity="{op}"/></svg>'

PRODUCT_LINES = {'people': 'Workforce', 'accord': 'Membership', 'connect': 'Payments', 'trade': 'Commerce', 'procurement': 'Tendering'}

# ============================================================ 1 homepage
def home_desktop():
    cards = ''
    for i, (k, lab, cat, c) in enumerate(PRODUCTS):
        gi = [g[2] for g in GLYPHS].index(k)
        cards += (f'<a class="pc" style="--pc:{c}"><i class="rule"></i>{product_icon(gi, 52)}'
                  f'<div class="pn">CARDINAL <b>{lab}</b></div><p>{cat}</p><em>Learn more \u2192</em></a>')
    return f'''<div class="bw"><div class="bar"><i></i><i></i><i></i><span class="url">cardinal.example</span></div>
<div class="site">
 <header class="sh">{wm(h=22)}<nav><a>Products</a><a>Company</a><a>Insights</a><a>Careers</a></nav><b class="btn p">Contact us</b></header>
 <section class="hero"><div class="hl"><p class="eyebrow">Software company \u00b7 Kenya</p><h1>Business software,<br>built to last.</h1><p class="sub">Cardinal builds products that organisations rely on every day.</p><div class="hb"><b class="btn p lg">Explore our products</b><a class="tl">Talk to us</a></div></div>
 <div class="hr">{big_a('#fff', 300)}<i class="g1"></i><i class="g2"></i></div></section>
 <section class="prods"><h2>Our products</h2><p class="lede">A growing family, each with one job.</p><div class="pcs">{cards}</div></section>
 <footer class="sf"><div>{wm(h=18, on='dark')}<p>Software for organisations that last.</p></div><div><b>Products</b><a>People</a><a>Accord</a><a>Connect</a><a>Trade</a><a>Procurement</a></div><div><b>Company</b><a>About</a><a>Careers</a><a>Contact</a></div><div class="legal">\u00a9 2026 Cardinal ICT Limited</div></footer>
</div></div>'''

def home_mobile():
    rows = ''
    for k, lab, cat, c in PRODUCTS:
        gi = [g[2] for g in GLYPHS].index(k)
        rows += f'<a class="mr" style="--pc:{c}">{product_icon(gi, 40)}<div><b>CARDINAL {lab}</b><p>{cat}</p></div><em>\u203a</em></a>'
    return f'''<div class="ph"><div class="notch"></div><div class="msite">
 <header class="mh">{wm(h=15)}<svg viewBox="0 0 24 24" width="24" height="24"><path d="M4 8h16M4 16h16" stroke="{MID}" stroke-width="2" stroke-linecap="round"/></svg></header>
 <section class="mhero"><p class="eyebrow">Software company \u00b7 Kenya</p><h1>Business software, built to last.</h1><p class="sub">Cardinal builds products that organisations rely on every day.</p><b class="btn p lg wide">Explore our products</b></section>
 <section class="mprod"><h2>Our products</h2>{rows}</section>
 <div class="mfoot">{wm(h=13, on='dark')}<small>\u00a9 2026 Cardinal ICT Limited</small></div></div></div>'''

# ============================================================ 2 business card
def business_card():
    front = f'<div class="bc front" style="background:{MID}">{wm(w=170, on="dark")}</div>'
    back = (f'<div class="bc back"><div class="emb">{big_a("#EEF1F6", 230)}</div><div class="bd"><b>Amani Njeri</b><span>Partnerships Director</span>'
            f'<p>amani@cardinal.example<br>+254 700 000 000<br>Street address, Kenya</p></div><div class="bf">{wm(w=74)}</div></div>')
    return f'<div class="cards">{front}{back}</div>'

# ============================================================ 3 proposal cover
def proposal_cover():
    return f'''<div class="a4"><div class="a4-top">{wm(w=150)}<span>Confidential</span></div>
<div class="a4-art" style="background:{MID}">{big_a('#fff', 190)}<i></i></div>
<div class="a4-t"><small>Proposal</small><h3>Sample Client Limited</h3><p>Prepared for the Board \u00b7 December 2026</p></div>
<div class="a4-f"><span>Cardinal ICT Limited</span><span>cardinal.example</span></div></div>'''

# ============================================================ 4 reception wall
def reception():
    wd = final_word(); W, H = wd.W, wd.H
    inner = ''
    # extruded letters: darker copies stepped down-right behind a face layer
    ds_all = ' '.join(p[2] for i, p in enumerate(wd.parts) if i != 1)
    d_a = wd.parts[1][2]
    depth = ''.join(f'<g transform="translate({k*0.55:.2f} {k*0.7:.2f})"><path d="{ds_all}" fill="#9AA3B2"/><path d="{d_a}" fill="#6E0B22"/></g>' for k in range(10, 0, -1))
    face = f'<path d="{ds_all}" fill="url(#steel)"/><path d="{d_a}" fill="url(#crim)"/>'
    return f'''<svg viewBox="0 0 1200 640" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Reception wall lettering">
<defs><linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0F1B30"/><stop offset="1" stop-color="#0B1628"/></linearGradient>
<radialGradient id="spot" cx=".5" cy=".38" r=".7"><stop offset="0" stop-color="#2A3B5A" stop-opacity=".75"/><stop offset="1" stop-color="#0B1628" stop-opacity="0"/></radialGradient>
<linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#E4E8EF"/><stop offset="1" stop-color="#C9D0DC"/></linearGradient>
<linearGradient id="crim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D2284A"/><stop offset="1" stop-color="#A30F2D"/></linearGradient>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9CED8"/><stop offset="1" stop-color="#E7E9EE"/></linearGradient>
<filter id="soft" x="-10%" y="-10%" width="120%" height="140%"><feGaussianBlur stdDeviation="9"/></filter></defs>
<rect width="1200" height="520" fill="url(#wall)"/><rect width="1200" height="520" fill="url(#spot)"/>
<g opacity=".07">{''.join(f'<rect x="{x}" y="0" width="2" height="520" fill="#fff"/>' for x in range(0, 1200, 120))}</g>
<g transform="translate(150 190) scale({900/W:.4f})"><g filter="url(#soft)" opacity=".5" transform="translate(10 26)"><path d="{ds_all} {d_a}" fill="#000"/></g>{depth}{face}</g>
<rect y="520" width="1200" height="120" fill="url(#floor)"/><rect y="516" width="1200" height="6" fill="#0A1222"/>
<g><rect x="360" y="552" width="480" height="14" rx="4" fill="#D5D9E1"/><rect x="380" y="566" width="440" height="40" fill="#F4F5F8"/><rect x="380" y="566" width="440" height="3" fill="#B9BFCB"/></g>
</svg>'''

# ============================================================ 5 conference backdrop
def conference():
    icons = ''.join(product_icon(i, 84) for i in range(5))
    return f'''<div class="conf"><div class="bd2"><div class="bd-l">{wm(w=420, on='dark')}<p>Software for organisations that last.</p></div>
<div class="bd-r">{icons}</div><span class="bd-f">Event name \u00b7 Date \u00b7 Venue</span></div>
<div class="lect"><div class="lt">{wm(w=96, on='dark')}</div></div></div>'''

# ============================================================ 6 laptop
def laptop():
    return f'<div class="lap"><div class="scr">{fit(connect_app(1120), 1120)}</div><div class="base"><i></i></div></div>'

# ============================================================ 7 phone home screen
def phone_home():
    names = ['People', 'Accord', 'Connect', 'Trade']
    apps = ''.join(f'<div class="ap">{product_icon([g[0] for g in GLYPHS].index(n), 62)}<span>{n}</span></div>' for n in names)
    corp = f'<div class="ap">{corp_icon(62, "mono", acc=None)}<span>Cardinal</span></div>'
    filler = ''.join(f'<div class="ap"><i class="fk"></i><span>&nbsp;</span></div>' for _ in range(7))
    return f'''<div class="ph home"><div class="notch"></div><div class="sb"><b>9:41</b><span></span></div><div class="clock"><small>Tuesday 16 December</small></div>
<div class="grid">{apps}{corp}{filler}</div><div class="dock"><i class="fk"></i><i class="fk"></i><i class="fk"></i><i class="fk"></i></div></div>'''

# ============================================================ 8 email signature
SIG_NAME = 'Amani Njeri'
def email_signature():
    return f'''<div class="mail"><div class="mh2"><b>To:</b> Sample Client &lt;client@example.com&gt;<br><b>Subject:</b> Introduction</div>
<div class="mbody"><p>Dear colleague,</p><p>Thank you for your time today. I have attached the outline we discussed.</p><p>Kind regards,</p>
<table class="sig" cellpadding="0" cellspacing="0"><tr><td class="sg-bar"></td><td class="sg-c"><div class="sg-n">{SIG_NAME}</div><div class="sg-t">Partnerships Director</div>
<div class="sg-w">{wm(w=132)}</div><div class="sg-d">+254 700 000 000 &nbsp;|&nbsp; amani@cardinal.example<br>cardinal.example</div><div class="sg-l">Cardinal ICT Limited</div></td></tr></table></div></div>'''
