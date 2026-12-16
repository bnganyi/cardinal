import os, sys, shutil, html
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from brand import *
from stationery import STATIONERY
import sites
from fontTools.ttLib import TTFont

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "out")
os.makedirs(OUT, exist_ok=True)
FONTCSS = open(os.path.join(HERE, "fonts.css")).read()

FIELD = {'A': (RED, 'onbrand'), 'B': (B.MIDN, 'reverse'), 'C': (RED, 'onbrand'), 'D': (RED, 'onbrand')}
DARK = {'A': A.CHAR, 'B': B.MIDN, 'C': MID, 'D': D.INK}
LIGHTBG = {'A': A.STONE, 'B': B.MIST, 'C': CLOUD, 'D': D.PAPER}

# ---------------------------------------------------------------------------------------------- small html helpers
def sv(inner, w, h, style='', cls=''):
    return f'<svg viewBox="0 0 {f(w)} {f(h)}" class="{cls}" style="{style}" role="img" aria-hidden="true">{inner}</svg>'

def lock(k, v='color', product=None, bg='#FFFFFF', width=None, height=None, fluid=None):
    inner, w, h = DIRS[k].lockup(v, product, bg)
    st = ''
    if width: st = f'width:{width}px;height:auto'
    if height: st = f'height:{height}px;width:auto'
    if fluid: st = f'width:{fluid}%;height:auto'
    return sv(inner, w, h, st + ';overflow:visible')

def sym(k, v='color', size=120, bg='#FFFFFF', extra=''):
    return sv(DIRS[k].sym(v, bg), 120, 120, f'width:{size}px;height:{size}px;{extra}')

def icon(k, p, size=64, mode='dark', radius='22.4%'):
    return f'<svg viewBox="0 0 120 120" style="width:{size}px;height:{size}px;border-radius:{radius};display:block;flex:none" aria-hidden="true">{DIRS[k].icon(p, mode)}</svg>'

def esc(s): return html.escape(s, quote=False)

# ---------------------------------------------------------------------------------------------- evidence: font coverage + contrast
COVER_SETS = [("Hausa", "ɓɗƙƴƁƊƘƳ"), ("Yoruba", "ẹọṣẸỌṢàáèéìíòóùúńǹ"), ("Akan, Lingala", "ɛɔƐƆ"), ("Kikuyu", "ĩũĨŨ"),
              ("Wolof", "ŋŊñÑ"), ("Afrikaans", "êëïôûÊËÏÔÛ"), ("₦  ₵", "₦₵")]
COVER_FONTS = [("Inter", "Inter.ttf", "Product UI face"), ("Manrope", "Manrope.ttf", "Proposed in the strategy"),
               ("Plus Jakarta Sans", "PlusJakartaSans.ttf", "Proposed in the strategy"), ("Sora", "Sora.ttf", "Direction B display"),
               ("Outfit", "Outfit.ttf", "Direction C display"), ("Fraunces", "Fraunces.ttf", "Direction D display"),
               ("IBM Plex Mono", "IBMPlexMono-Regular.ttf", "Direction B labels")]
def coverage_table():
    head = '<tr><th>Typeface</th>' + ''.join(f'<th>{n}</th>' for n, _ in COVER_SETS) + '</tr>'
    rows = ''
    for name, fn, role in COVER_FONTS:
        cmap = TTFont(os.path.join(HERE, "..", "fonts", fn), lazy=True).getBestCmap()
        cells = ''
        for n, chars in COVER_SETS:
            miss = sum(1 for c in chars if ord(c) not in cmap)
            cells += '<td class="ok">✓</td>' if not miss else f'<td class="no">✗ <small>{miss} of {len(chars)} missing</small></td>'
        rows += f'<tr><th>{name}<small>{role}</small></th>{cells}</tr>'
    return f'<table class="tbl cov">{head}{rows}</table>'

def ratio_badge(r):
    if r >= 7: return f'<span class="pass">AAA</span>'
    if r >= 4.5: return f'<span class="pass">AA</span>'
    if r >= 3: return f'<span class="mid">Large text and graphics only</span>'
    return f'<span class="fail">Fails</span>'

CONTRAST = [
    ("White text on Cardinal Red", WHITE, RED, "Buttons, labels on the brand colour"),
    ("Cardinal Red on white", RED, WHITE, "Red text or logo on light surfaces"),
    ("Cardinal Red on Midnight", RED, MID, "Logo on dark (as drawn in C and A)"),
    ("Lifted red on Midnight", LRED, MID, "Red used on dark surfaces in B, C and D"),
    ("Slate on white", SLATE, WHITE, "Secondary text"),
    ("Slate on Cloud", SLATE, CLOUD, "Secondary text on app backgrounds"),
    ("Ink on Paper (D)", D.INK, D.PAPER, "Direction D body text"),
    ("Cardinal Red on Paper (D)", RED, D.PAPER, "Red square and rules on paper"),
    ("Stone on Paper (D)", D.STONE, D.PAPER, "Direction D footnotes"),
    ("Steel on Midnight (B)", B.STEEL, B.MIDN, "Direction B secondary text"),
    ("Mist on Midnight (B)", B.MIST, B.MIDN, "Direction B body text on dark"),
    ("Amber accent on white", PBY['trade']['hue'], WHITE, "Product accents used as text (not advised)"),
    ("Emerald accent on white", PBY['accord']['hue'], WHITE, "Product accents used as text (not advised)"),
]
def contrast_table():
    rows = ''.join(f'<tr><td><span class="sw2" style="background:{bg}"><i style="background:{fg}"></i></span>{n}<small>{use}</small></td>'
                   f'<td class="num">{contrast(fg, bg):.2f} : 1</td><td>{ratio_badge(contrast(fg, bg))}</td></tr>' for n, fg, bg, use in CONTRAST)
    return f'<table class="tbl con"><tr><th>Pair</th><th>Contrast</th><th>Result (WCAG 2.2)</th></tr>{rows}</table>'

# ---------------------------------------------------------------------------------------------- direction content
TXT = {
 'A': dict(
    title='The Crest', tag='A one-shape cardinal in profile: crest, stout beak, dark mask.',
    words=['Warm', 'Memorable', 'Emblematic'],
    idea='The most literal reading of the name, and the most emotional. A single geometric cardinal head with a swept crest and a dark mask, drawn from one circle, a few straight lines and two curves. No eye, no feathers, no illustration.',
    why=['The cardinal is the name’s most direct picture. It gives the company a face people can describe from memory.',
         'The dark mask is what makes the shape a cardinal rather than just a bird. It also gives the mark a second colour, which carries product identity in the icon family.',
         'Deep red, charcoal and generous white follow the strategy’s own recommendation. I have kept that palette and only tightened how it is used.'],
    strong=['Instant recognition. It is the only direction a non-designer can sketch from memory.',
            'Works as a standalone app icon at any size. The silhouette is strong even in one colour.',
            'Warm. It softens enterprise software, which helps where the audience includes chama treasurers and shop staff.',
            'Cheapest to produce and apply: one mark, one colour.'],
    weak=['Closest of the four to the sports-team, school and wildlife look that the strategy itself warns about. It needs discipline in every application.',
          'Cardinal birds are widely used as emblems by teams, universities and companies. I expect this to be the weakest on legal distinctiveness. I have not run a trademark search.',
          'Every product icon shares one silhouette, so at twenty products the family depends on tile colour alone.',
          'A bird tied to the Americas carries no African reference. That is deliberate, but it means the mark does no work on origin.',
          'Figurative marks date with illustration fashion and may need redrawing within a decade.'],
    long='Works best if Cardinal stays one friendly, consumer-visible family. As the portfolio tilts to finance, procurement and public-sector products, a bird must carry a lot of seriousness. I would expect to need a more abstract second mark for the enterprise end.',
    type_line='Manrope ExtraBold, outlined, for the wordmark. Inter for all product UI.',
    palette=[('Cardinal Red', RED, 'Symbol and key moments'), ('Charcoal', A.CHAR, 'Wordmark and text'), ('Burgundy', BUR, 'Depth, mask on red'),
             ('Stone', A.STONE, 'Surfaces'), ('Slate', SLATE, 'Secondary text'), ('White', WHITE, 'Primary surface')],
    build=['Head: one circle, radius 33.5 on a 120-unit grid.','Crest: two curves meeting at one point, springing from the head.','Beak: a three-point wedge. Mask: one curve.','No eye and no feather detail, to stay clear of mascot territory.'],
    display='Manrope', dweight=800, sys_note='Tile colour is the product. The bird is constant and the mask takes a darker shade of the tile.'),
 'B': dict(
    title='The Compass', tag='A compass rose with one red point. North is the cardinal.',
    words=['Precise', 'Technical', 'Authoritative'],
    idea='“Cardinal” also means the four directions. A faceted compass rose in Midnight with a single red north point. Red is rare, so when it appears it means something: this way.',
    why=['It expresses “helping organisations navigate complex operations” without a figurative illustration.',
         'It is the most disciplined use of red. Red lives on one point only, so the rest of the system stays calm, which suits dense finance screens.',
         'It gives a logical product system. Each product is a bearing: the red needle turns to the product’s heading. Twenty products sit exactly 18° apart.'],
    strong=['Rare red. A single red point is more distinctive than a red field, and it avoids red-as-error clashes in the product UI.',
            'A dark, technical atmosphere that reads well to procurement, finance and public-sector buyers.',
            'The bearing idea is tidy and numberable. Twenty headings at 18° steps give twenty distinct icons with no new drawing.',
            'A rich visual language for motion and data: needle, bezel, ticks.'],
    weak=['Compass roses are a familiar trope in travel, maritime and property. Distinctiveness comes from execution, not idea.',
          'Four- and eight-point stars are now widely read as AI sparkle in software. The faceting and ring keep it a compass, but at 16 px it reads as a star.',
          'Product icons differ by a rotation and an accent ring. On a phone grid at twenty products those differences are subtle.',
          'The bird is gone. The link to a red cardinal survives only as the red north point.',
          'Fine facets and the thin ring need a simplified version for stamps, embossing and one-colour print. A one-colour version is supplied but loses the red cue.'],
    long='A strong base if Cardinal positions itself as a platform and infrastructure brand with a dark, technical personality. Less natural for the community and consumer end of the portfolio.',
    type_line='Sora Medium in tracked capitals for the wordmark, IBM Plex Mono for labels and bearings, Inter for product UI.',
    palette=[('Midnight', B.MIDN, 'Surfaces and wordmark'), ('Ink blue', B.INK, 'Facets and panels'), ('Steel', B.STEEL, 'Secondary and ring'),
             ('Mist', B.MIST, 'Light surfaces'), ('Cardinal Red', RED, 'North only'), ('Lifted red', LRED, 'North on dark')],
    build=['Eight blades on a 120-unit grid: four long (the cardinal points) and four short.','Each blade is two triangles in two tones, so facets give depth without gradients.','Only north is red. A 24-tick bezel reads as a bearing scale.','The app-icon version keeps the blades and the bezel, and turns the needle.'],
    display='Sora', dweight=500, sys_note='Midnight tile, product accent on the bezel, and the red needle set to the product’s bearing.'),
 'C': dict(
    title='The Engineered C', tag='A C in two interlocking parts: Cardinal in red, the product in its own colour.',
    words=['Modern', 'Systematic', 'Confident'],
    idea='The approved master-brand architecture drawn as a single mark. The upper part is always Cardinal. The lower part belongs to the product. They interlock because the products work independently and better together.',
    why=['This is the only direction where the architecture decision is visible in the mark. Every product icon is recognisably Cardinal and recognisably itself.',
         'A pointed upper terminal and a short beak-like lower terminal give a quiet cardinal cue. This is the A and C combination the strategy suggested, with no illustration.',
         'In the wordmark the C is the symbol. One idea does both jobs, so there is no separate logo to keep in step.'],
    strong=['Architecture made visible. A new product changes one part of the mark and inherits the rest.',
            'Best small-size behaviour: a bold ring that survives 16 px and keeps a clear silhouette in one colour.',
            'Scales by construction. The aperture holds a product glyph, the lower part holds the accent, and twenty products need no new logo.',
            'Neutral and international. No motif to explain and no bird to misread.',
            'Works naturally in light, dark and motion (the two parts can animate apart and together).'],
    weak=['A C monogram is crowded territory, and a red ring C will remind some people of other emblems. The two-part construction and the crest terminal are what make it ownable, and they need a clearance search.',
          'Less emotional than the bird. The cardinal story shrinks to a cue and must be carried by copy and colour.',
          'The two-tone effect depends on colour. In one colour the parting line is a hairline that vanishes below about 24 px.',
          'Accent per product needs governance. Left alone it becomes a rainbow, and several accents collide with success, warning and information colours in the UI (see the challenges above).',
          'It is the most “software company” of the four. That is a strength for credibility and a cost for warmth.'],
    long='The most robust over ten years and twenty products. New products inherit the mark by changing one part. It needs a glyph library, a fixed accent ramp and an owner for both.',
    type_line='Outfit SemiBold, outlined, with the engineered C as the first letter. Inter for product UI.',
    palette=[('Cardinal Red', RED, 'Upper part, brand moments'), ('Deep Burgundy', BUR, 'Master lower part'), ('Midnight', MID, 'Dark surfaces, headings'),
             ('Slate', SLATE, 'Secondary text'), ('Cloud', CLOUD, 'App backgrounds'), ('White', WHITE, 'Primary surface')],
    build=['A ring of outer radius 56 and inner radius 33, opening to the east.','Cut in two on the west side with a stepped overlap, so the pieces visibly interlock.','Upper terminal pointed (the crest). Lower terminal short and angled (the beak).','In the wordmark the ring is thinned to match the stem weight of the letters.'],
    display='Outfit', dweight=600, sys_note='Lower part takes the product colour and the aperture holds the product glyph. Upper part is always Cardinal.'),
 'D': dict(
    title='The Ledger', tag='Ink on paper, a confident serif, and one red square: the entry that closes the line.',
    words=['Institutional', 'Distinct', 'Assured'],
    idea='The strategy’s real differentiator is accountability: who did it, who authorised it, what changed, can it be reconciled. Ledger paper has a red margin rule and every statement ends in a full stop. The red square is the full stop, the posted entry and “the cardinal rule”, in one device.',
    why=['Almost all software uses geometric sans. A serif is rare in the category, so it is recognisable by default.',
         'It carries permanence and trust, two of the strategy’s six qualities, more directly than any other direction.',
         'It gives the brand a voice. Statements are complete and finished: “Run with confidence.” with a red full stop.'],
    strong=['Most distinctive in the category, and the cheapest to apply: letters plus one red square.',
            'The wordmark is the logo, so it scales in running text with no artwork.',
            'A direct visual link to accountability and permanence. Credible with finance directors, boards and public institutions.',
            'The red square is a reusable device: end of headline, “posted” state, bullet, favicon.'],
    weak=['Risk of reading as a bank, law firm or publisher. Less “modern engineering”, and less approachable for a chama treasurer or a shop attendant.',
          'Weakest app-icon system. Two-letter initials in a serif will collide as the portfolio grows. At twenty products I have had to fall back to numerals.',
          'Serif display faces need care in dense UI. None of the display faces tested here cover Hausa, Yoruba or Akan letters, so a paired fallback is needed.',
          'The standalone symbol depends on the typeface. It needs a custom redraw, and at 16 px the square is a dot.',
          'The product accents are muted to suit the paper palette, so product colour is less vivid on a home screen.'],
    long='Excellent as the corporate and enterprise voice. It would need a second, more friendly system for consumer-facing products, which works against the one-family architecture.',
    type_line='Fraunces SemiBold, outlined, for the wordmark and headlines. Inter for product UI.',
    palette=[('Ink', D.INK, 'Text and wordmark'), ('Paper', D.PAPER, 'Primary surface'), ('Cardinal Red', RED, 'The square and the rule'),
             ('Burgundy', BUR, 'Depth'), ('Rule', D.RULE, 'Hairlines'), ('Stone', D.STONE, 'Footnotes')],
    build=['A Fraunces SemiBold capital C, outlined, at the display optical size.','The red square is sized to the thickness of the letter l and sits on the baseline.','It reads as a full stop: “C.” as a symbol, “Cardinal.” as a wordmark.','The red margin of ledger paper (the cardinal rule) is the matching device on paper.'],
    display='Fraunces', dweight=600, sys_note='Muted product colour, two-letter serif initials and the red square. Slots without names use numerals.'),
}

# ---------------------------------------------------------------------------------------------- stress test: twenty products
def stress_icons(k):
    items = []
    base = [dict(p) for p in PRODUCTS]
    extra_hues = [('#BE185D', '#F472B6'), ('#4D7C0F', '#A3E635'), ('#0369A1', '#38BDF8'), ('#475467', '#98A2B3')]
    for i in range(20):
        p = dict(base[i % 8])
        if i >= 8:
            if k in ('A',):
                p['hue'] = shade(base[i % 8]['hue'], .32) if i < 16 else extra_hues[i - 16][0]
            elif k == 'C':
                if i >= 16: p['hue'], p['hue_d'] = extra_hues[i - 16]
                p['glyph'] = GLYPHS[(i * 3) % 8]
            elif k == 'B':
                p['hue_d'] = base[i % 8]['hue_d']
        p['bearing'] = i * 18
        items.append(p)
    out = ''
    for i, p in enumerate(items):
        if k == 'D':
            if i < 8:
                ic = icon('D', p, 54)
            else:
                d = DIRS['D']; F = FA['fra600']; S = 54; r = F.run('%02d' % (i + 1), S, tracking=0.0); bb = r['bbox']
                sq = S * .17; tw = (bb[2] - bb[0]) + S * .05 + sq; x0 = 60 - tw / 2 - bb[0]; base_y = 60 + S * .35
                r = F.run('%02d' % (i + 1), S, x0=x0, y0=base_y)
                acc = ['#2F3E6B', '#1F5B49', '#1E4E79', '#A2631B', '#2C5F63', '#5B3A6B', '#5A5A3A', '#3A3F47'][i % 8]
                inner = (f'<rect width="120" height="120" fill="{acc}"/>' + path(r['d'], D.PAPER)
                         + f'<rect x="{f(x0 + bb[2] + S*.05)}" y="{f(base_y - sq)}" width="{f(sq)}" height="{f(sq)}" fill="{LRED}"/>')
                ic = f'<svg viewBox="0 0 120 120" style="width:54px;height:54px;border-radius:22.4%;display:block" aria-hidden="true">{inner}</svg>'
        else:
            ic = icon(k, p, 54, 'dark')
        out += f'<div class="s20">{ic}<small>{i+1:02d}</small></div>'
    return f'<div class="grid20">{out}</div>'

# ---------------------------------------------------------------------------------------------- application panels
def phone(k):
    d = DIRS[k]
    others = ['Camera', 'Notes', 'Maps', 'Clock', 'Wallet', 'Photos']
    tiles = ''.join(f'<div class="app"><span class="ph"></span><em>{o}</em></div>' for o in others[:4])
    cards = ''
    for p in PRODUCTS:
        cards += f'<div class="app">{icon(k, p, 58)}<em>Cardinal<br>{p["name"]}</em></div>'
    tail = ''.join(f'<div class="app"><span class="ph"></span><em>{o}</em></div>' for o in others[4:])
    return (f'<div class="phone"><div class="screen"><div class="status"><b>9:41</b><span>▮▮▮ ◖</span></div><div class="apps">{tiles}{cards}{tail}</div>'
            f'<div class="dock"><span class="ph"></span><span class="ph"></span><span class="ph"></span><span class="ph"></span></div></div></div>')

def masks(k):
    p = PBY['connect']
    shapes = [('Circle', '50%'), ('Squircle', '30%'), ('Rounded square', '18%')]
    row = ''.join(f'<div class="mk">{icon(k, p, 76, "dark", r)}<small>{n}</small></div>' for n, r in shapes)
    sizes = ''.join(f'<div class="mk">{icon(k, None, s, "dark")}<small>{s}px</small></div>' for s in (60, 40, 29, 20))
    return f'<div class="masks">{row}</div><div class="masks sizes">{sizes}</div>'

def small_tests(k):
    d = DIRS[k]
    def row(v, bgc, sizes, lab):
        cells = ''.join(f'<div class="sz">{sym(k, v, s, bgc)}<small>{s}</small></div>' for s in sizes)
        return f'<div class="szrow" style="background:{bgc}"><span class="szl" style="color:{"#fff" if bgc in (DARK[k],) else "#667085"}">{lab}</span>{cells}</div>'
    return (row('color', '#FFFFFF', [96, 64, 40, 28, 20, 16], 'Colour') + row('reverse', DARK[k], [96, 64, 40, 28, 20, 16], 'Reversed')
            + row('mono', '#FFFFFF', [96, 64, 40, 28, 20, 16], 'One colour'))

def palette_panel(k):
    t = TXT[k]
    sw = ''.join(f'<div class="sw"><span style="background:{c};{"box-shadow:inset 0 0 0 1px #E4E7EC;" if c.upper() in ("#FFFFFF","#F5F7FA","#F6F4F1","#F5F0E6","#E8ECF4") else ""}"></span><b>{n}</b><code>{c}</code><small>{u}</small></div>' for n, c, u in t['palette'])
    return f'<div class="swatches">{sw}</div>'

def type_panel(k):
    t = TXT[k]
    fam = t['display']; w = t['dweight']
    return (f'<div class="typeb"><div class="tsample" style="font-family:\'{fam}\',Inter,sans-serif;font-weight:{w}">Run with confidence.</div>'
            f'<p class="tline">{t["type_line"]}</p>'
            f'<div class="uisample"><b>Product UI: Inter</b><span>Ọlá Adéṣọlá · Kwame Ɔsei · Ɓello Ɗanjuma · Wanjiku Kĩmani · Aïssatou Ndiaye · ₦ 4,500 · ₵ 120</span></div></div>')

def product_lockups(k):
    d = DIRS[k]
    out = ''
    status = {'approved': 'Approved name', 'proposal': 'Working name', 'future': 'Future, illustrative'}
    for p in PRODUCTS:
        nm = p['name'] if p['name'] != 'Procurement' else 'Procurement'
        out += (f'<div class="lk"><div class="lkv">{lock(k, "color", p["name"], "#FFFFFF", height=34)}</div>'
                f'<div class="lkm">{icon(k, p, 40)}<span><b>Cardinal {p["name"]}</b><small>{status[p["status"]]}</small></span></div></div>')
    return f'<div class="lks">{out}</div>'

def stationery(k):
    s = STATIONERY[k]
    return (f'<div class="stat"><div class="sl"><div class="paper">{s["letterhead"]()}</div><small>Letterhead, A4</small></div>'
            f'<div class="sr"><div class="cards"><div class="paper">{s["front"]()}<small>Business card, front</small></div>'
            f'<div class="paper">{s["back"]()}<small>Business card, back</small></div></div>'
            f'<div class="paper env">{s["envelope"]()}<small>Envelope, DL</small></div></div></div>')

def website(k):
    return sites.browser(sites.SITES[k]())

def hero_tiles(k):
    d = DIRS[k]; fb, fv = FIELD[k]
    return (f'<div class="h1row"><div class="tile t-white">{lock(k, "color", None, "#fff", width=420)}</div>'
            f'<div class="tile" style="background:{DARK[k]}">{lock(k, "reverse", None, DARK[k], width=420)}</div></div>'
            f'<div class="h2row"><div class="tile t-white">{sym(k, "color", 132)}</div>'
            f'<div class="tile" style="background:{fb}">{sym(k, fv, 132, fb)}</div>'
            f'<div class="tile" style="background:{LIGHTBG[k]}">{sym(k, "mono", 132, LIGHTBG[k])}</div>'
            f'<div class="tile" style="background:{DARK[k]}">{sym(k, "monoR", 132, DARK[k])}</div></div>')

def construction_panel(k):
    d = DIRS[k]
    notes = ''.join(f'<li>{x}</li>' for x in TXT[k]['build'])
    return (f'<div class="cons"><div class="tile t-white">{sv(d.sym("color") + d.construction(), 120, 120, "width:250px;height:250px")}</div><ul class="bl small">{notes}</ul></div>')

def chapter(k):
    t = TXT[k]; d = DIRS[k]
    lis = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    words = ''.join(f'<span>{w}</span>' for w in t['words'])
    return f'''
<section class="chap" id="dir-{k.lower()}">
 <div class="wrap">
  <header class="chead"><div class="letter">{k}</div><div><p class="kick">Direction {k}{" · from the strategy" if k in "ABC" else " · my own"}</p><h2>{t['title']}</h2><p class="tag">{t['tag']}</p></div><div class="words">{words}</div></header>
  <div class="panel lead"><p>{t['idea']}</p></div>

  <h3>1 · Corporate wordmark and symbol</h3>
  {hero_tiles(k)}
  <div class="g2">
    <div class="panel"><p class="cap">How it is built</p>{construction_panel(k)}<p class="small">{t['sys_note'] if False else ''}</p></div>
    <div class="panel"><p class="cap">Small-size and one-colour test</p>{small_tests(k)}</div>
  </div>

  <h3>2 · Colour and type</h3>
  <div class="g2 g2b"><div class="panel"><p class="cap">Palette</p>{palette_panel(k)}</div><div class="panel"><p class="cap">Typography</p>{type_panel(k)}</div></div>

  <h3>3 · Product extensions</h3>
  <p class="lede2">The same rule applied to every product. “Cardinal Connect” is the approved name. The others are working names from the strategy, and the last three are illustrative future products.</p>
  <div class="panel">{product_lockups(k)}</div>

  <h3>4 · Mobile application icons</h3>
  <p class="lede2">{t['sys_note']}</p>
  <div class="mob">
    <div class="panel pc">{phone(k)}</div>
    <div class="panel"><p class="cap">Adaptive masks and small sizes (master icon)</p>{masks(k)}<p class="cap" style="margin-top:1.6rem">Twenty-product stress test <span class="muted">(placeholders, not product names)</span></p>{stress_icons(k)}</div>
  </div>

  <h3>5 · Corporate stationery</h3>
  <p class="lede2">Sample text is placeholder. The legal name appears only in the small legal line, as decided.</p>
  {stationery(k)}

  <h3>6 · Sample website treatment</h3>
  <p class="lede2">Homepage opening only, to show the identity in use. Copy contains no figures, customers, plans or capability claims. This is not the website design; that waits for your approval.</p>
  {website(k)}

  <h3>7 · Assessment</h3>
  <div class="g2 g2b">
    <div class="panel"><p class="cap">Rationale</p><ul class="bl">{lis(t['why'])}</ul></div>
    <div class="panel"><p class="cap">Long-term implications</p><p>{t['long']}</p></div>
  </div>
  <div class="g2 g2b">
    <div class="panel good"><p class="cap">Strengths</p><ul class="bl">{lis(t['strong'])}</ul></div>
    <div class="panel bad"><p class="cap">Weaknesses and risks</p><ul class="bl">{lis(t['weak'])}</ul></div>
  </div>
 </div>
</section>'''

# ---------------------------------------------------------------------------------------------- comparison
CRIT = [
 ("Confidence and credibility with enterprise buyers", [3, 4, 4, 5]),
 ("Financial and operational trust", [3, 4, 4, 5]),
 ("Distinctiveness, before any clearance search", [2, 3, 3, 4]),
 ("Memorability", [5, 3, 4, 4]),
 ("Small size and one-colour reproduction", [4, 2, 4, 3]),
 ("Scales to twenty or more products", [2, 3, 5, 2]),
 ("Expresses the approved master-brand architecture", [2, 3, 5, 3]),
 ("Warmth: from a chama treasurer to a procurement officer", [5, 2, 4, 2]),
 ("Avoids clichés (mascot, compass trope or sparkle, generic monogram)", [2, 2, 3, 4]),
 ("Fit with product UI, dark mode and motion", [3, 5, 5, 3]),
 ("Cost and ease of applying consistently", [4, 3, 4, 5]),
]
def dots(n): return '<span class="dots">' + '●' * n + '<i>' + '●' * (5 - n) + '</i></span>'
def compare():
    head = '<tr><th>Criterion</th>' + ''.join(f'<th><span class="cl">{k}</span>{TXT[k]["title"]}</th>' for k in 'ABCD') + '</tr>'
    rows = ''.join(f'<tr><td>{c}</td>' + ''.join(f'<td class="{"best" if v == max(vs) else ""}">{dots(v)}</td>' for v in vs) + '</tr>' for c, vs in CRIT)
    return f'<table class="tbl cmp">{head}{rows}</table>'

# ---------------------------------------------------------------------------------------------- assets export
def export_assets(root):
    ad = os.path.join(root, 'assets')
    if os.path.isdir(ad): shutil.rmtree(ad)
    n = 0
    for k, d in DIRS.items():
        dd = os.path.join(ad, f'direction-{k}-{TXT[k]["title"].lower().replace(" ", "-")}'); os.makedirs(dd)
        def w(name, inner, vw, vh, bg=None, pad=0):
            nonlocal n
            b = f'<rect x="{-pad}" y="{-pad}" width="{f(vw+2*pad)}" height="{f(vh+2*pad)}" fill="{bg}"/>' if bg else ''
            open(os.path.join(dd, name), 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-pad} {f(vw+2*pad)} {f(vh+2*pad)}">{b}{inner}</svg>'); n += 1
        for v, bgc, tag in (('color', None, 'colour'), ('reverse', DARK[k], 'reversed'), ('mono', None, 'one-colour-black')):
            i, ww, hh = d.lockup(v, None, '#FFFFFF'); w(f'wordmark-{tag}.svg', i, ww, hh, bgc, pad=hh * 0.25)
            w(f'symbol-{tag}.svg', d.sym(v, '#FFFFFF'), 120, 120, bgc, pad=6)
        i, ww, hh = d.lockup('color', 'Connect'); w('lockup-cardinal-connect-colour.svg', i, ww, hh, None, pad=hh * .25)
        i, ww, hh = d.lockup('reverse', 'Connect', DARK[k]); w('lockup-cardinal-connect-reversed.svg', i, ww, hh, DARK[k], pad=hh * .25)
        w('app-icon-master.svg', d.icon(None), 120, 120)
        for p in PRODUCTS: w(f'app-icon-{p["id"]}.svg', d.icon(p), 120, 120)
    return n

# ---------------------------------------------------------------------------------------------- the document
CSS = open(os.path.join(HERE, 'doc.css')).read()

def build():
    glance = ''
    for k in 'ABCD':
        t = TXT[k]
        glance += (f'<a class="gcard" href="#dir-{k.lower()}"><div class="gtop"><span class="cl">{k}</span><b>{t["title"]}</b></div>'
                   f'<div class="gsym">{sym(k, "color", 118)}</div><div class="gword">{lock(k, "color", None, "#fff", width=210)}</div>'
                   f'<p>{t["tag"]}</p><div class="words sm">' + ''.join(f'<span>{w}</span>' for w in t['words']) + '</div></a>')
    body = f'''
<header class="cover"><div class="wrap">
  <p class="kick">Cardinal · Corporate identity</p>
  <h1>Four directions for the Cardinal identity.</h1>
  <p class="cover-sub">Stage 1 of 2. For your review and approval · 16 December 2026</p>
  <p class="cover-note">The full website and the application design system have not been started. They wait for your decision on a direction.</p>
</div></header>

<section id="summary"><div class="wrap">
  <div class="rec">
    <div><p class="kick">My recommendation</p><h2>Take Direction C, The Engineered C, forward, with four conditions.</h2>
    <p>It is the only direction where the approved master-brand decision is visible in the mark itself: the upper part is always Cardinal, and the lower part is the product. That makes it the one that holds up best at twenty products and at 16 pixels, which are the two things that are hardest to fix later.</p>
    <p>It gives up some of the bird’s warmth and some of the Ledger’s distinctiveness. Section “Recommendation” sets out what I would refine, the four conditions, and what would change my mind.</p></div>
    <div class="recvis">{sym('C', 'color', 150)}{lock('C', 'color', 'Connect', '#fff', width=300)}</div>
  </div>
  <h2 class="h2s">The four directions at a glance</h2>
  <div class="glance">{glance}</div>
  <div class="g2 g2b" style="margin-top:1.4rem">
   <div class="panel"><p class="cap">What each direction is shown on</p><p>Every direction is demonstrated on the same seven applications: wordmark, standalone symbol, product extensions, mobile app icons, stationery, a sample website opening, and a twenty-product stress test. Scroll or use the bar above.</p></div>
   <div class="panel"><p class="cap">Decisions I need from you</p><ol class="num">
     <li>Which direction (or combination) goes into the brand manual.</li>
     <li>The red rule: brand red is never an error colour or a primary action colour inside products.</li>
     <li>The name of the procurement product under the unified architecture (see challenge 5).</li>
     <li>Approval to run trademark, domain and handle clearance on the chosen direction.</li></ol></div>
  </div>
</div></section>

<section id="brief"><div class="wrap">
  <h2 class="h2s">The brief I designed against</h2>
  <div class="g2 g2b">
   <div class="panel"><p class="cap">What the identity must express</p>
    <ul class="traits"><li><b>Confidence</b></li><li><b>Precision</b></li><li><b>Financial and operational trust</b></li><li><b>Modern engineering</b></li><li><b>Simplicity</b></li><li><b>Permanence</b></li></ul>
    <p class="small">The first six are the strategy’s own list. African origin should show up as confidence and craft, not as motif.</p></div>
   <div class="panel"><p class="cap">What it must survive</p><ul class="bl">
     <li>Twenty or more products over a decade, without a new logo each time.</li>
     <li>Small, low-resolution Android screens, one-colour print, photocopies and rubber stamps.</li>
     <li>Light and dark product interfaces.</li>
     <li>Reading as pan-African and international, not only Kenyan.</li>
     <li>Names that include letters outside basic English: Hausa, Yoruba, Akan, Kikuyu and others.</li></ul></div>
  </div>
  <div class="panel decis"><p class="cap">Decisions already made, and where they show up</p><div class="g4">
    <div><b>Cardinal is the master brand</b><small>Every product reads “Cardinal ___”.</small></div>
    <div><b>Cardinal ICT is for legal use only</b><small>It appears only in the small legal line on stationery and the website footer.</small></div>
    <div><b>The Midas brand is retired</b><small>It appears nowhere in these designs.</small></div>
    <div><b>Payments is now Cardinal Connect</b><small>Used as the lead product example throughout.</small></div></div></div>
</div></section>

<section id="challenges"><div class="wrap">
  <h2 class="h2s">Where I challenged the brief</h2>
  <p class="lede2">You invited this. Six places where I would depart from the preliminary recommendations, with the reasoning.</p>
  <div class="chs">
   <div class="panel ch"><span class="n">1</span><h4>Keep Cardinal Red, but never let it mean “error”</h4>
    <p>Red is the strategy’s colour and a good one. But in finance software red already means a rejected payment, an overdraft, a failed upload. If product screens also use brand red for buttons, users cannot tell a call to action from a warning.</p>
    <p><b>Rule I propose:</b> brand red lives in the logo, marketing and identity moments. Inside products, actions use Midnight or the product accent, and errors use a separate, more orange “signal red”.</p></div>
   <div class="panel ch"><span class="n">2</span><h4>Inter for product screens, because the proposed alternatives fail African names</h4>
    <p>I tested the three proposed typefaces against the Latin letters used in Hausa, Yoruba, Akan, Kikuyu, Wolof and Afrikaans, and the Naira and Cedi signs. Of the three, only Inter covers all of them. Manrope and Plus Jakarta Sans lack ɓ ɗ ƙ and ɛ ɔ, which appear in people’s names. A payroll or member list would show broken letters in Nigeria or Ghana.</p>
    <p>Inter is common, so each direction gets its character from its own display face, which sets only marketing headlines. Those display faces would need a paired fallback before launching copy in those languages. Table in the appendix.</p></div>
   <div class="panel ch"><span class="n">3</span><h4>Product accent colours need rules, not just hues</h4>
    <p>The strategy gives five product accents. Two problems. Five hues cannot carry twenty products. And emerald, amber and blue are also the usual success, warning and information colours in an interface, so an Accord screen in emerald looks permanently “successful”.</p>
    <p><b>Proposal:</b> accents appear only on identity surfaces (icon, product header strip). UI status colours are separate. Past eight products, differentiate by glyph and tone, not by new hues.</p></div>
   <div class="panel ch"><span class="n">4</span><h4>Sample copy makes no capability claims</h4>
    <p>The strategy’s own principle is to publish only what can be demonstrated. So the sample websites describe each product by its business area, not by what it does, and show no availability or status. That keeps the designs safe to show outside the company, and it will need your sign-off product by product later.</p></div>
   <div class="panel ch"><span class="n">5</span><h4>The procurement product’s name is inconsistent in the strategy</h4>
    <p>The architecture table calls it “Cardinal Procurement”. The shortlist calls it “KenTender by Cardinal”. Only the first fits the unified master-brand decision, so I have used “Cardinal Procurement” provisionally. Please confirm which applies, since the product already carries its own name.</p></div>
   <div class="panel ch"><span class="n">6</span><h4>“Cardinal” is a common name, so the logo has to work harder</h4>
    <p>The strategy notes this. Sports teams, universities and several companies already use the cardinal bird or a red “Cardinal”. I have not run a trademark, domain or handle search, and none of these designs is cleared. A formal clearance is a condition of approval, not an afterthought.</p></div>
  </div>
</div></section>

{chapter('A')}{chapter('B')}{chapter('C')}{chapter('D')}

<section id="compare" class="chap"><div class="wrap">
  <h2 class="h2s">Side by side</h2>
  <p class="lede2">Designer’s judgement against the brief. These are ratings, not measurements, and I have not weighted or totalled them. Shaded cells mark the strongest in each row.</p>
  <p class="lede2"><b>Do not just count the shaded cells.</b> D wins more rows than C. But scale to twenty products, small-size reproduction and fit with the master-brand architecture are the three things that cannot be fixed after launch, and D is weakest at exactly those. Wordmark polish, warmth and cost can be tuned later. That is why the recommendation below is C.</p>
  <div class="panel tblw">{compare()}</div>
</div></section>

<section id="recommendation" class="chap"><div class="wrap">
  <h2 class="h2s">Recommendation</h2>
  <div class="panel lead rbig"><p><b>Take Direction C, The Engineered C, into the brand manual,</b> refined as below. It is not the most emotional (A) or the most distinctive (D). It is the one least likely to need replacing, and the hardest things to change later are scale, small size and architecture.</p></div>
  <div class="g3">
    <div class="panel"><p class="cap">Why C</p><ul class="bl">
      <li>The approved decision is visible in the mark. A new product changes one part and inherits the rest.</li>
      <li>It is the strongest at the two hard constraints: twenty-plus products and 16-pixel use.</li>
      <li>It is neutral and international, and its personality (modern, systematic, confident) matches the strategy’s “modern engineering” and “precision”.</li></ul></div>
    <div class="panel"><p class="cap">What I would refine before approval</p><ul class="bl">
      <li>Optical redraw at 16, 24 and 32 px, and a stronger one-colour version of the joint.</li>
      <li>Three variants of the crest terminal, to find the one that reads most clearly as a cardinal cue.</li>
      <li>Decide how much of the cardinal story the copy carries, since the bird is only a cue here.</li>
      <li>A glyph library and a fixed accent ramp, owned by one person.</li></ul></div>
    <div class="panel"><p class="cap">Four conditions</p><ol class="num">
      <li>Trademark, domain and handle clearance, in Kenya first, then regional and international filings.</li>
      <li>The red rule: brand red is never an error or primary-action colour inside products.</li>
      <li>Accents on identity surfaces only, with UI status colours kept separate.</li>
      <li>A paired fallback for display type before launching copy in Hausa, Yoruba or Akan.</li></ol></div>
  </div>
  <div class="panel" style="margin-top:1.2rem"><p class="cap">What would change my mind</p>
   <ul class="bl"><li><b>Choose A (Crest)</b> if recognition with community users matters most and the first customers are chamas. Fix the sports-team risk with strict rules, and accept a weaker enterprise end.</li>
   <li><b>Choose D (Ledger)</b> if the first buyers are boards, finance directors and public institutions, and you want the most distinctive voice. Accept a weaker product-icon system.</li>
   <li><b>Choose B (Compass)</b> only if Cardinal will be positioned as a platform and infrastructure brand with a dark, technical personality.</li>
   <li><b>Combine:</b> I would not blend two directions. They are different ideas, and a hybrid usually keeps the weaknesses of both. If you want the bird’s warmth, it could live as an illustration asset beside C, but that is a decision for the brand manual.</li></ul></div>
  <div class="panel" style="margin-top:1.2rem"><p class="cap">Not started, as instructed</p><p>Full website design, the application design system, the brand manual, motion, photography and illustration. Each waits for your approval of a direction.</p></div>
</div></section>

<section id="appendix" class="chap"><div class="wrap">
  <h2 class="h2s">Appendix: evidence and limits</h2>
  <div class="panel tblw"><p class="cap">Latin letter coverage, tested on the font files</p>{coverage_table()}
   <p class="small">Method: I checked whether each font maps the precomposed letters used in each language. Tone marks that combine with letters were not tested. Result: only Inter covers all of them. Display faces would need a fallback for those languages.</p></div>
  <div class="panel tblw" style="margin-top:1.2rem"><p class="cap">Colour contrast of the pairs used in these designs</p>{contrast_table()}
   <p class="small">Calculated with the WCAG 2.2 relative-luminance formula. Text needs 4.5 : 1. Large text and graphics need 3 : 1. Product accents are meant for identity surfaces and are not advised for text, as the last two rows show.</p></div>
  <div class="g2 g2b" style="margin-top:1.2rem">
   <div class="panel"><p class="cap">What I did and did not do</p><ul class="bl">
    <li>Symbols are first-round concept drawings, built from geometry in code. A professional redraw with optical correction would follow approval.</li>
    <li>Wordmarks are bespoke typesetting of open-licence fonts (SIL Open Font Licence), converted to outlines, so they do not depend on a font being installed.</li>
    <li>No trademark, domain, handle or user testing has been done.</li>
    <li>Sample contact details and legal text are placeholders. Names, addresses and numbers are invented or marked “to be inserted”.</li></ul></div>
   <div class="panel"><p class="cap">Confidentiality</p><p>The strategy document is confidential. Nothing from its financial projections, personal financial considerations, internal development discussions or unvalidated product capabilities appears in these designs or in the sample copy. Names other than Cardinal Connect are working proposals and are marked as such.</p>
   <p class="cap" style="margin-top:1.2rem">Files</p><p class="small">SVG logos, symbols, lockups and app icons for every direction are in the <code>assets</code> folder next to this document.</p></div>
  </div>
</div></section>
<footer class="foot2"><div class="wrap">Cardinal · Corporate identity review · Stage 1 of 2 · 16 December 2026 · Internal</div></footer>
'''
    nav = ''.join(f'<a href="#{i}">{n}</a>' for i, n in [('summary', 'Summary'), ('brief', 'Brief'), ('challenges', 'Challenges'), ('dir-a', 'A · Crest'), ('dir-b', 'B · Compass'),
                                                       ('dir-c', 'C · Engineered C'), ('dir-d', 'D · Ledger'), ('compare', 'Compare'), ('recommendation', 'Recommendation'), ('appendix', 'Appendix')])
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>Cardinal · Corporate identity: four directions</title><style>{FONTCSS}{CSS}{sites.CSS}</style></head><body>'
            f'<nav class="top"><div class="in"><b class="brandmark">Cardinal <i>identity review</i></b>{nav}</div></nav>{body}</body></html>')

if __name__ == '__main__':
    n = export_assets(OUT)
    out = build()
    open(os.path.join(OUT, 'Cardinal_Corporate_Identity_Review.html'), 'w').write(out)
    print(f'html {len(out)/1024:.0f} KB; {n} svg assets')
