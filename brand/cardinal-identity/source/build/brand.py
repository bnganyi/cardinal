"""Cardinal identity concepts: symbols, wordmarks, lockups, app icons for four directions (A crest, B compass, C engineered C, D ledger)."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from geom import P, f, pt, engC, rose_blades
from typeset import Face

# ------------------------------------------------------------------ colour helpers
def _rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def _hex(c): return '#%02X%02X%02X' % tuple(max(0, min(255, round(v))) for v in c)
def mix(a, b, t): ra, rb = _rgb(a), _rgb(b); return _hex([ra[i] + (rb[i] - ra[i]) * t for i in range(3)])
def shade(h, k): return mix(h, '#000000', k)
def tint(h, k): return mix(h, '#FFFFFF', k)
def _lin(v): v /= 255; return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
def lum(h): r, g, b = _rgb(h); return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)
def contrast(a, b):
    la, lb = lum(a), lum(b); hi, lo = max(la, lb), min(la, lb); return (hi + 0.05) / (lo + 0.05)

RED = "#C41E3A"; BUR = "#85152A"; MID = "#101828"; SLATE = "#475467"; CLOUD = "#F5F7FA"; WHITE = "#FFFFFF"
LRED = "#E8344F"   # red lifted for use on dark fields

PRODUCTS = [
    dict(id='people', name='People', hue='#4F46E5', hue_d='#818CF8', glyph='person', domain='People and payroll', status='proposal'),
    dict(id='accord', name='Accord', hue='#059669', hue_d='#34D399', glyph='pair', domain='Groups and shared savings', status='proposal'),
    dict(id='connect', name='Connect', hue='#2563EB', hue_d='#60A5FA', glyph='link', domain='Payments and integrations', status='approved'),
    dict(id='trade', name='Trade', hue='#D97706', hue_d='#FBBF24', glyph='swap', domain='Retail and distribution', status='proposal'),
    dict(id='procurement', name='Procurement', hue='#0D9488', hue_d='#2DD4BF', glyph='doc', domain='Tendering and contracts', status='proposal'),
    dict(id='books', name='Books', hue='#7C3AED', hue_d='#A78BFA', glyph='ledger', domain='Accounting', status='future'),
    dict(id='crm', name='CRM', hue='#EA580C', hue_d='#FB923C', glyph='orbit', domain='Customer relationships', status='future'),
    dict(id='insights', name='Insights', hue='#0891B2', hue_d='#22D3EE', glyph='bars', domain='Reporting', status='future'),
]
PBY = {p['id']: p for p in PRODUCTS}
for i, p in enumerate(PRODUCTS): p['bearing'] = i * 45

# ------------------------------------------------------------------ faces (outlined, so wordmarks never depend on a font loading)
FA = {
    'man800': Face("Manrope.ttf", {"wght": 800}), 'man500': Face("Manrope.ttf", {"wght": 500}),
    'sora500': Face("Sora.ttf", {"wght": 500}), 'sora300': Face("Sora.ttf", {"wght": 300}),
    'out600': Face("Outfit.ttf", {"wght": 600}), 'out400': Face("Outfit.ttf", {"wght": 400}),
    'fra600': Face("Fraunces.ttf", {"wght": 600, "opsz": 144, "SOFT": 0, "WONK": 0}),
    'fra400': Face("Fraunces.ttf", {"wght": 400, "opsz": 144, "SOFT": 0, "WONK": 0}),
}

def svg(inner, w, h, extra=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}" {extra}>{inner}</svg>'

def path(d, fill, tr=''):
    return f'<path d="{d}" fill="{fill}"{(" transform=%s" % chr(34) + tr + chr(34)) if tr else ""}/>'

def T(x, y, s=1.0):
    return f'translate({f(x)} {f(y)}) scale({f(s)})'

# ------------------------------------------------------------------ product glyphs (24x24 box centred on 0,0; for the C aperture)
def glyph(name, c, k=1.0):
    sw = 2.7
    g = {
        'person': f'<circle cx="0" cy="-5" r="4.4" fill="{c}"/><path d="M-9.5 10 C-9.5 2 9.5 2 9.5 10Z" fill="{c}"/>',
        'pair': f'<circle cx="-4.2" cy="0" r="7" fill="none" stroke="{c}" stroke-width="{sw}"/><circle cx="4.2" cy="0" r="7" fill="none" stroke="{c}" stroke-width="{sw}"/>',
        'link': f'<circle cx="-8" cy="0" r="3.8" fill="{c}"/><circle cx="8" cy="0" r="3.8" fill="{c}"/><rect x="-8" y="-1.5" width="16" height="3" fill="{c}"/>',
        'swap': f'<path d="M-10 -4.5H7M3 -8.8L7.4 -4.5L3 -0.2M10 5H-7M-3 0.7L-7.4 5L-3 9.3" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>',
        'doc': f'<rect x="-7.5" y="-10" width="15" height="20" rx="2.2" fill="none" stroke="{c}" stroke-width="{sw}"/><path d="M-3.4 -3H3.4M-3.4 2.4H3.4" stroke="{c}" stroke-width="2.3" stroke-linecap="round"/>',
        'ledger': f'<rect x="-10" y="-8" width="20" height="3.2" rx="1" fill="{c}"/><rect x="-10" y="-1.6" width="13" height="3.2" rx="1" fill="{c}"/><rect x="-10" y="4.8" width="17" height="3.2" rx="1" fill="{c}"/>',
        'orbit': f'<circle cx="0" cy="0" r="3.4" fill="{c}"/><circle cx="0" cy="0" r="9.4" fill="none" stroke="{c}" stroke-width="2.4"/>',
        'bars': f'<rect x="-9.5" y="0" width="5.2" height="9.5" rx="1" fill="{c}"/><rect x="-2.6" y="-5" width="5.2" height="14.5" rx="1" fill="{c}"/><rect x="4.3" y="-10" width="5.2" height="19.5" rx="1" fill="{c}"/>',
    }[name]
    return f'<g transform="scale({k})">{g}</g>'
GLYPHS = ['person', 'pair', 'link', 'swap', 'doc', 'ledger', 'orbit', 'bars']

# =================================================================================================== A  THE CREST
class A:
    key = 'A'; name = 'The Crest'
    CHAR = "#1F2125"; STONE = "#F6F4F1"; BAR = "#85152A"
    HEAD = "M8 70 L28 56 A33 33 0 0 1 47 38 C70 40 92 30 108 6 C103 28 100 42 92 56 A33 33 0 1 1 29 84 Z"
    MASK = "M28 56 C36 53 45 54 51 60 C49 68 44 75 38 79 L29 84 L8 70 Z"
    BB = (8, 6, 100, 96)    # x, y, w, h of the symbol's visible shape in its 120 box

    def cols(self, v, bg='#FFFFFF'):
        return {
            'color': dict(bird=RED, mask=self.CHAR, word=self.CHAR, sub=SLATE),
            'reverse': dict(bird=WHITE, mask=RED, word=WHITE, sub='#C9CDD3'),
            'onbrand': dict(bird=WHITE, mask=BUR, word=WHITE, sub='#F3C9D1'),
            'mono': dict(bird=self.CHAR, mask=bg, word=self.CHAR, sub=self.CHAR),
            'monoR': dict(bird=WHITE, mask=bg, word=WHITE, sub=WHITE),
        }[v]

    def sym(self, v='color', bg='#FFFFFF'):
        c = self.cols(v, bg)
        if v in ('mono', 'monoR'):   # one colour: keep the whole silhouette, separate the mask with a parting line
            return (path(self.HEAD, c['bird'])
                    + f'<path d="{self.MASK}" fill="{c["bird"]}" stroke="{bg}" stroke-width="2" stroke-linejoin="round"/>')
        return path(self.HEAD, c['bird']) + path(self.MASK, c['mask'])

    def construction(self):
        s = '#8E96A3'
        return (f'<circle cx="60" cy="68" r="33.5" fill="none" stroke="{s}" stroke-width=".6" stroke-dasharray="2 2"/>'
                f'<path d="M108 6 L47 38 M108 6 L92 56 M8 70 L28 56 M8 70 L29 84 M28 56 L29 84" fill="none" stroke="{s}" stroke-width=".6"/>'
                + ''.join(f'<circle cx="{x}" cy="{y}" r="1.5" fill="{RED}"/>' for x, y in [(108, 6), (8, 70), (47, 38), (92, 56)]))

    def word(self, v='color', product=None, bg='#FFFFFF', S=100):
        c = self.cols(v, bg)
        r1 = FA['man800'].run("Cardinal", S, tracking=-0.012)
        out = path(r1['d'], c['word']); w = r1['width']
        if product:
            r2 = FA['man500'].run(product, S, tracking=-0.006)
            x = r1['width'] + 0.26 * S
            out += path(r2['d'], c['sub'], f'translate({f(x)} 0)'); w = x + r2['width']
        return out, w, r1['cap']

    def lockup(self, v='color', product=None, bg='#FFFFFF'):
        S = 100
        word, ww, cap = self.word(v, product, bg, S)
        sh = 1.55 * cap; sc = sh / self.BB[3]; sw_ = self.BB[2] * sc
        sym = f'<g transform="translate({f(-self.BB[0]*sc)} {f(-self.BB[1]*sc)}) scale({f(sc)})">{self.sym(v, bg)}</g>'
        gap = 0.24 * S; base = sh / 2 + cap / 2
        inner = sym + f'<g transform="translate({f(sw_ + gap)} {f(base)})">{word}</g>'
        return inner, sw_ + gap + ww, sh

    def icon(self, product=None, mode='dark'):
        hue = RED if product is None else product['hue']
        sc = 0.7; cx, cy = 58, 54
        return (f'<rect width="120" height="120" fill="{hue}"/>'
                f'<g transform="translate({f(60-cx*sc)} {f(60-cy*sc)}) scale({sc})">{path(self.HEAD, WHITE)}{path(self.MASK, shade(hue, .42))}</g>')


# =================================================================================================== B  THE COMPASS
class B:
    key = 'B'; name = 'The Compass'
    MIDN = "#0B1220"; INK = "#1D2A44"; STEEL = "#8E9AB2"; MIST = "#E8ECF4"

    def cols(self, v, bg='#FFFFFF'):
        return {
            'color': dict(nl=BUR, nr=RED, ml='#0B1220', mr='#2A3B61', il='#8E9AB2', ir='#B7C0D2', word=self.MIDN, sub=SLATE, ring='#8E9AB2'),
            'reverse': dict(nl='#A31B34', nr=LRED, ml='#9AA6BD', mr='#F2F5FA', il='#56627C', ir='#76829C', word=WHITE, sub='#AEB8CC', ring='#56627C'),
            'onbrand': dict(nl='#0B1220', nr='#1D2A44', ml=WHITE, mr=WHITE, il=WHITE, ir=WHITE, word=WHITE, sub=WHITE, ring=WHITE),
            'mono': dict(nl=self.MIDN, nr=self.MIDN, ml=self.MIDN, mr=self.MIDN, il=self.MIDN, ir=self.MIDN, word=self.MIDN, sub=self.MIDN, ring=self.MIDN, facet=bg),
            'monoR': dict(nl=WHITE, nr=WHITE, ml=WHITE, mr=WHITE, il=WHITE, ir=WHITE, word=WHITE, sub=WHITE, ring=WHITE, facet=bg),
        }[v]

    def rose(self, v='color', north=0.0, ring=False, bg='#FFFFFF', ring_col=None, minor=True):
        c = self.cols(v, bg)
        R, R2, ri = (46, 30, 11) if ring else (56, 36, 13.5)
        out = ''
        for b in rose_blades(R=R, R2=R2, ri=ri, north=north):
            for side, pts in (('left', b['left']), ('right', b['right'])):
                if not minor and not b['main']: continue
                key = ('n' if b['north'] else ('m' if b['main'] else 'i')) + ('l' if side == 'left' else 'r')
                st = f' stroke="{c["facet"]}" stroke-width="1.1" stroke-linejoin="miter"' if 'facet' in c else ''
                out += f'<polygon points="{" ".join(pt(p) for p in pts)}" fill="{c[key]}"{st}/>'
        if ring:
            rc = ring_col or c['ring']
            out = f'<circle cx="60" cy="60" r="57" fill="none" stroke="{rc}" stroke-width="1.3"/>' + \
                  ''.join(f'<line x1="{f(P(60,60,57,a)[0])}" y1="{f(P(60,60,57,a)[1])}" x2="{f(P(60,60,57-(6.5 if a%90==0 else 3.6),a)[0])}" y2="{f(P(60,60,57-(6.5 if a%90==0 else 3.6),a)[1])}" stroke="{rc}" stroke-width="{1.5 if a%90==0 else 1}"/>' for a in range(0, 360, 15)) + out
        return out

    def sym(self, v='color', bg='#FFFFFF', ring=True):
        return self.rose(v, 0, ring, bg)

    def construction(self):
        s = '#8E96A3'
        return (f'<circle cx="60" cy="60" r="57" fill="none" stroke="{s}" stroke-width=".6" stroke-dasharray="2 2"/>'
                f'<circle cx="60" cy="60" r="46" fill="none" stroke="{s}" stroke-width=".6" stroke-dasharray="2 2"/>'
                f'<circle cx="60" cy="60" r="30" fill="none" stroke="{s}" stroke-width=".6" stroke-dasharray="2 2"/>'
                f'<circle cx="60" cy="60" r="11" fill="none" stroke="{s}" stroke-width=".6"/>'
                + ''.join(f'<line x1="60" y1="60" x2="{f(P(60,60,58,a)[0])}" y2="{f(P(60,60,58,a)[1])}" stroke="{s}" stroke-width=".5"/>' for a in range(-90, 270, 22) )
                + f'<circle cx="60" cy="14" r="1.6" fill="{RED}"/>')

    def word(self, v='color', product=None, bg='#FFFFFF', S=100):
        c = self.cols(v, bg)
        r1 = FA['sora500'].run("CARDINAL", S, tracking=0.2)
        out = path(r1['d'], c['word']); w = r1['width']
        if product:
            r2 = FA['sora300'].run(product.upper(), S, tracking=0.2)
            x = r1['width'] + 0.78 * S
            out += f'<rect x="{f(x - 0.39*S)}" y="{f(-r1["cap"]-4)}" width="1.6" height="{f(r1["cap"]+8)}" fill="{c["sub"]}"/>'
            out += path(r2['d'], c['sub'], f'translate({f(x)} 0)'); w = x + r2['width']
        return out, w, r1['cap']

    def lockup(self, v='color', product=None, bg='#FFFFFF'):
        S = 100
        word, ww, cap = self.word(v, product, bg, S)
        sh = 2.35 * cap; sc = sh / 120
        sym = f'<g transform="scale({f(sc)})">{self.rose(v, 0, True, bg)}</g>'
        gap = 0.40 * S; base = sh / 2 + cap / 2
        return sym + f'<g transform="translate({f(sh + gap)} {f(base)})">{word}</g>', sh + gap + ww, sh

    def icon(self, product=None, mode='dark'):
        hue_d = '#8E9AB2' if product is None else product['hue_d']
        bear = 0 if product is None else product['bearing']
        c = self.cols('reverse')
        rose = ''
        for b in rose_blades(R=44, R2=29, ri=10.5, north=bear):
            for side, pts in (('left', b['left']), ('right', b['right'])):
                key = ('n' if b['north'] else ('m' if b['main'] else 'i')) + ('l' if side == 'left' else 'r')
                rose += f'<polygon points="{" ".join(pt(p) for p in pts)}" fill="{c[key]}"/>'
        bezel = f'<circle cx="60" cy="60" r="53" fill="none" stroke="{hue_d}" stroke-width="2"/>' + ''.join(
            f'<line x1="{f(P(60,60,53,a)[0])}" y1="{f(P(60,60,53,a)[1])}" x2="{f(P(60,60,53-(7 if a%90==0 else 4),a)[0])}" y2="{f(P(60,60,53-(7 if a%90==0 else 4),a)[1])}" stroke="{hue_d}" stroke-width="{2 if a%90==0 else 1.4}"/>' for a in range(0, 360, 30))
        return f'<rect width="120" height="120" fill="{self.MIDN}"/>' + bezel + rose


# =================================================================================================== C  THE ENGINEERED C
class C:
    key = 'C'; name = 'The Engineered C'
    BOLD = dict(Ro=56, Ri=33, L=22, gap=1.8, up_o=156, up_i=125, lo_o=-142, lo_i=-131)

    def cols(self, v, product=None, bg='#FFFFFF'):
        hue = BUR if product is None else product['hue']
        hue_d = '#B4223C' if product is None else product['hue_d']
        return {
            'color': dict(up=RED, lo=hue, word=MID, sub=SLATE, glyph=SLATE),
            'reverse': dict(up=LRED, lo=hue_d, word=WHITE, sub='#AEB8CC', glyph=WHITE),
            'onbrand': dict(up=WHITE, lo=tint(RED, .55), word=WHITE, sub='#F3C9D1', glyph=WHITE),
            'mono': dict(up=MID, lo=MID, word=MID, sub=MID, glyph=MID),
            'monoR': dict(up=WHITE, lo=WHITE, word=WHITE, sub=WHITE, glyph=WHITE),
        }[v]

    def mark(self, up_c, lo_c, geo=None, bg=None):
        u, l = engC(**(geo or self.BOLD))
        st = f' stroke="{bg}" stroke-width="1.3" stroke-linejoin="round"' if bg else ''   # mono: parting line drawn in background
        return f'<path d="{u}" fill="{up_c}"{st}/><path d="{l}" fill="{lo_c}"{st}/>'

    def sym(self, v='color', bg='#FFFFFF', product=None, with_glyph=False):
        c = self.cols(v, product, bg)
        s = self.mark(c['up'], c['lo'], bg=bg if v in ('mono', 'monoR') else None)
        if with_glyph and product:
            s += f'<g transform="translate(60 60)">{glyph(product["glyph"], c["glyph"], 1.5)}</g>'
        return s

    def construction(self):
        s = '#8E96A3'; g = self.BOLD
        out = (f'<circle cx="60" cy="60" r="{g["Ro"]}" fill="none" stroke="{s}" stroke-width=".6" stroke-dasharray="2 2"/>'
               f'<circle cx="60" cy="60" r="{g["Ri"]}" fill="none" stroke="{s}" stroke-width=".6" stroke-dasharray="2 2"/>'
               f'<circle cx="60" cy="60" r="{(g["Ro"]+g["Ri"])/2}" fill="none" stroke="{s}" stroke-width=".6" stroke-dasharray="1 2"/>')
        for ang in (180 - g['L'], 180 + g['L']):
            a = P(60, 60, g['Ri'], ang); b = P(60, 60, g['Ro'], ang)
            out += f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="{RED}" stroke-width=".8"/>'
        out += f'<line x1="2" y1="60" x2="118" y2="60" stroke="{s}" stroke-width=".5"/>'
        for r_, a_ in [(g['Ro'], 180 + g['up_o']), (g['Ri'], 180 + g['up_i']), (g['Ro'], 180 + g['lo_o']), (g['Ri'], 180 + g['lo_i'])]:
            p = P(60, 60, r_, a_); out += f'<circle cx="{f(p[0])}" cy="{f(p[1])}" r="1.5" fill="{RED}"/>'
        return out

    def word_c(self, S, up_c, lo_c, cap, stem):
        """a text-weight engineered C: outer diameter = cap height (+ overshoot), ring weight matched to the face's stem"""
        sc = (cap * 1.035) / 112.0
        Ri = 56 - (stem * 1.3) / sc
        geo = dict(self.BOLD, Ri=Ri, L=18, gap=1.2, up_o=148, up_i=122, lo_o=-140, lo_i=-131)
        return self.mark(up_c, lo_c, geo), sc

    @staticmethod
    def _pr(product):
        return next((p for p in PRODUCTS if p['name'].lower() == product.lower()), None) if product else None

    def word(self, v='color', product=None, bg='#FFFFFF', S=100):
        pr = self._pr(product)
        c = self.cols(v, pr, bg)
        fb = FA['out600']; fl = FA['out400']
        rest = fb.run("ardinal", S, tracking=-0.004)
        cap = fb.cap * S
        lb = fb.glyph_bounds('l', S); stem = lb[2] - lb[0]
        mk, sc = self.word_c(S, c['up'], c['lo'], cap, stem)
        out = f'<g transform="translate({f(-4*sc)} {f(-cap/2 - 60*sc)}) scale({f(sc)})">{mk}</g>'
        x = (105 - 4) * sc + 0.015 * S
        out += path(rest['d'], c['word'], f'translate({f(x)} 0)'); w = x + rest['width']
        if pr:
            r2 = fl.run(pr['name'], S, tracking=0.0)
            x2 = w + 0.26 * S
            out += path(r2['d'], c['sub'], f'translate({f(x2)} 0)'); w = x2 + r2['width']
        return out, w, cap

    def lockup(self, v='color', product=None, bg='#FFFFFF'):
        out, w, cap = self.word(v, product, bg, 100)
        h = cap * 1.25
        return f'<g transform="translate(0 {f(h/2 + cap/2)})">{out}</g>', w, h

    def icon(self, product=None, mode='dark'):
        pr = product
        dark = (mode == 'dark')
        c = self.cols('reverse' if dark else 'color', pr)
        bg = MID if dark else '#F5F7FA'
        sc = 0.66; cx, cy = 60, 60
        glyph_k = 0.95
        return (f'<rect width="120" height="120" fill="{bg}"/>'
                f'<g transform="translate({f(60-cx*sc-1.2)} {f(60-cy*sc)}) scale({sc})">{self.mark(c["up"], c["lo"])}'
                + (f'<g transform="translate(60 60)">{glyph(pr["glyph"], c["glyph"], 1.55)}</g>' if pr else '') + '</g>')


# =================================================================================================== D  THE LEDGER
class D:
    key = 'D'; name = 'The Ledger'
    INK = "#14110F"; PAPER = "#F5F0E6"; RULE = "#D8CFBC"; STONE = "#8A8171"
    ACC = {'people': '#2F3E6B', 'accord': '#1F5B49', 'connect': '#1E4E79', 'trade': '#A2631B', 'procurement': '#2C5F63',
           'books': '#5B3A6B', 'crm': '#5A5A3A', 'insights': '#3A3F47'}

    def cols(self, v, bg='#FFFFFF'):
        return {
            'color': dict(ink=self.INK, dot=RED, sub=SLATE if False else '#5B5346'),
            'reverse': dict(ink=self.PAPER, dot=LRED, sub='#BDB4A2'),
            'onbrand': dict(ink=WHITE, dot=self.INK, sub='#F3C9D1'),
            'mono': dict(ink=self.INK, dot=self.INK, sub=self.INK),
            'monoR': dict(ink=WHITE, dot=WHITE, sub=WHITE),
        }[v]

    def _c(self, S=100):
        F = FA['fra600']
        b = F.glyph_bounds('C', S)
        return F, b

    def sym(self, v='color', bg='#FFFFFF'):
        c = self.cols(v)
        S = 118
        F, b = self._c(S)
        sq = S * 0.17
        total_w = (b[2] - b[0]) + S * 0.045 + sq
        x0 = 60 - total_w / 2 - b[0]
        base = 60 + (b[3] - b[1]) / 2 - (-b[1]) if False else 60 + S * 0.7 / 2   # baseline so cap centre sits at 60
        d = F.glyph_path('C', S, x0, base)
        sqx = x0 + b[2] + S * 0.045
        return path(d, c['ink']) + f'<rect x="{f(sqx)}" y="{f(base - sq)}" width="{f(sq)}" height="{f(sq)}" fill="{c["dot"]}"/>'

    def construction(self):
        s = '#8E96A3'
        S = 118; base = 60 + S * 0.7 / 2; cap = S * 0.7
        return (f'<line x1="0" y1="{f(base)}" x2="120" y2="{f(base)}" stroke="{s}" stroke-width=".6"/>'
                f'<line x1="0" y1="{f(base-cap)}" x2="120" y2="{f(base-cap)}" stroke="{s}" stroke-width=".6"/>'
                f'<line x1="0" y1="{f(base-S*0.17)}" x2="120" y2="{f(base-S*0.17)}" stroke="{s}" stroke-width=".6" stroke-dasharray="2 2"/>'
                f'<line x1="0" y1="60" x2="120" y2="60" stroke="{s}" stroke-width=".4" stroke-dasharray="1 2"/>')

    def word(self, v='color', product=None, bg='#FFFFFF', S=100):
        c = self.cols(v)
        Fb, Fl = FA['fra600'], FA['fra400']
        r1 = Fb.run("Cardinal", S, tracking=-0.008)
        lb = Fb.glyph_bounds('l', S); stem = lb[2] - lb[0]
        sq = stem * 1.28
        out = path(r1['d'], c['ink']); w = r1['width']
        if product:
            r2 = Fl.run(product, S, tracking=0.0)
            x = w + 0.24 * S
            out += path(r2['d'], c['sub'], f'translate({f(x)} 0)'); w = x + r2['width']
        out += f'<rect x="{f(w + 0.05*S)}" y="{f(-sq)}" width="{f(sq)}" height="{f(sq)}" fill="{c["dot"]}"/>'
        w += 0.05 * S + sq
        return out, w, Fb.cap * S

    def lockup(self, v='color', product=None, bg='#FFFFFF'):
        pr = next((p for p in PRODUCTS if p['name'].lower() == product.lower()), None) if product else None
        out, w, cap = self.word(v, product, bg, 100)
        h = cap * 1.2
        return f'<g transform="translate(0 {f(h/2 + cap/2)})">{out}</g>', w, h

    def initials(self, name):
        return {'CRM': 'Cr'}.get(name, name[:2])

    def icon(self, product=None, mode='dark'):
        acc = self.INK if product is None else self.ACC[product['id']]
        F = FA['fra600']
        if product is None:
            S = 66
            b = F.glyph_bounds('C', S); sq = S * 0.17
            tw = (b[2] - b[0]) + S * 0.05 + sq
            x0 = 60 - tw / 2 - b[0]; base = 60 + S * 0.35
            return (f'<rect width="120" height="120" fill="{acc}"/>' + path(F.glyph_path('C', S, x0, base), self.PAPER)
                    + f'<rect x="{f(x0 + b[2] + S*0.05)}" y="{f(base - sq)}" width="{f(sq)}" height="{f(sq)}" fill="{LRED}"/>')
        S = 56; txt = self.initials(product['name'])
        r = F.run(txt, S, tracking=0.0)
        bb = r['bbox']; sq = S * 0.17
        tw = (bb[2] - bb[0]) + S * 0.05 + sq
        x0 = 60 - tw / 2 - bb[0]; base = 60 + S * 0.35
        r = F.run(txt, S, x0=x0, y0=base)
        return (f'<rect width="120" height="120" fill="{acc}"/>' + path(r['d'], self.PAPER)
                + f'<rect x="{f(x0 + bb[2] + S*0.05)}" y="{f(base - sq)}" width="{f(sq)}" height="{f(sq)}" fill="{LRED}"/>')

DIRS = {'A': A(), 'B': B(), 'C': C(), 'D': D()}
