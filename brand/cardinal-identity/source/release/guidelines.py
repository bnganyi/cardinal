"""Cardinal Brand Guidelines v1.0. Editable source: this file generates guidelines/Cardinal_Brand_Guidelines_v1.0.html;
the PDF is that page printed by Chromium.  python3 guidelines.py  (run after the artwork and previews exist)."""
import shutil, re
from assets import *
import assets as A
from assets import hsl, naive_cmyk, hex2rgb, lockup, icon_svg, product_inner
from rel_css import FONTS, BASE
from r2lib import dE
from r3_fam import DOMAIN
from r3_ui import pill, st_icon
from PIL import Image

GH = 'https://github.com/bnganyi/cardinal/blob/claude/confident-pascal-8v1gga/brand/cardinal-identity/v1.0/'
LINKMODE = 'relative'      # 'relative' for the shipped HTML, 'github' for the PDF
def lnk(path, text=None):
    href = ('../' + path) if LINKMODE == 'relative' else GH + path
    return f'<a href="{href}" class="mono">{text or path}</a>'

FIG = os.path.join(R, 'guidelines', 'figures')
def fig(name, cap='', crop_top=64, w='100%', cls=''):
    return f'<figure class="fg {cls}" style="width:{w}"><img src="figures/{name}" alt="{cap}">{f"<figcaption>{cap}</figcaption>" if cap else ""}</figure>'

def prepare_figures():
    os.makedirs(FIG, exist_ok=True)
    srcdir = os.path.join(HERE, '_stage', 'r3')
    want = {'02-1-corporate-homepage-desktop-and-mobile.png': 'app-homepage.png', '07-4-reception-wall-lettering.png': 'app-reception.png', '08-5-conference-backdrop-and-lectern.png': 'app-conference.png',
            '09-6-laptop-with-a-cardinal-application.png': 'app-laptop.png', '18-3a-review-matched-failed-and-reverse-payment-tog.png': 'status-three-together.png', '19-3b-the-connect-screen.png': 'status-connect-screen.png',
            '20-3c-contrast-of-the-controls.png': 'status-control-contrast.png', '25-4d-one-product-across-its-placements-accord.png': 'accord-placements.png', '26-4e-four-installed-apps-beside-the-corporate-a.png': 'installed-apps.png',
            '27-4f-growing-to-twenty.png': 'family-growth.png', '15-2f-the-compact-a-at-64-32-24-and-16-px.png': 'compact-sizes.png', '17-2h-the-corporate-a-beside-the-accord-icon.png': 'a-vs-accord.png',
            '28-4g-sora-light-at-actual-size.png': 'descriptor-actual-size.png', '16-2g-minimum-size-and-clear-space.png': 'min-size-clear-space.png', '13-2d-reversed-on-midnight.png': 'reversed-on-midnight.png', '23-4b-product-colours.png': 'product-colours.png'}
    for s, d in want.items():
        im = Image.open(os.path.join(srcdir, s)); im = im.crop((0, 66, im.width, im.height)); im.save(os.path.join(FIG, d), optimize=True)

# ------------------------------------------------------------------ small drawing helpers
def sw(label, hexv, lines, text=None):
    tx = text or ('#fff' if contrast(hexv, WHITE) > 4.5 else MID)
    return f'<div class="sw nb"><i style="background:{hexv};{"border-bottom:.3mm solid #D0D5DD" if hexv.upper() in ("#FFFFFF", MIST.upper()) else ""}"></i><b>{label}</b><span>{"<br>".join(lines)}</span></div>'
def specs(h): r = hex2rgb(h); return [h.upper(), f'RGB {r[0]} {r[1]} {r[2]}', 'HSL %d %d%% %d%%' % tuple(hsl(h)), 'CMYK* %d %d %d %d' % tuple(naive_cmyk(h))]
def stage(inner, cls='', style=''): return f'<div class="stage {cls}" style="{style}">{inner}</div>'
def inl(svg, w=None, h=None): return svg_sized(svg, w, h) if (w and h) else svg
def wm_w(w, treat='a1', fg=MID, acc=CRIM): return svg_sized(wordmark_svg(treat, fg=fg, acc=acc), w, round(w / aspect(wordmark_svg()), 1))
def lk_w(k, w, mode='light', small=False, neutral=False, mono=None):
    svg, W, H = lockup(k, mode, small, neutral, mono); return svg_sized(svg, w, round(w * H / W, 1))
def tl(key, s, **kw): return svg_sized(icon_svg(key, **kw), s, s)
def tag(t, k=''): return f'<span class="tag {k}">{t}</span>'

CSS = r"""
@page{size:A4;margin:17mm 16mm 20mm 16mm;@bottom-left{content:"Cardinal Brand Guidelines v1.0";font:7pt Inter,sans-serif;color:#667085}@bottom-right{content:counter(page);font:7pt Inter,sans-serif;color:#667085}}
@page :first{margin:0;@bottom-left{content:none}@bottom-right{content:none}}
body{font-size:9.6pt}
section.chap{break-before:page} h2,h3,h4{break-after:avoid} h2{font-size:22pt;margin-bottom:2mm} .lede{margin-bottom:6mm}
.cover{height:297mm;background:#0B1628;color:#fff;position:relative;padding:20mm 18mm;overflow:hidden}
.cover .big{position:absolute;right:-30mm;top:62mm;width:150mm;opacity:1}
.cover h1{color:#fff;font-size:34pt;position:absolute;left:18mm;top:128mm;line-height:1.1}
.cover .k{position:absolute;left:18mm;top:118mm;font:500 8pt Sora,sans-serif;letter-spacing:.22em;color:#C7D0DD;text-transform:uppercase}
.cover .meta{position:absolute;left:18mm;bottom:20mm;font-size:8.5pt;color:#C7D0DD;line-height:1.6;width:120mm}
.cover .rc{position:absolute;left:18mm;top:166mm;display:inline-block;border:.3mm solid #C7D0DD;color:#fff;font:500 7.4pt Sora,sans-serif;letter-spacing:.16em;padding:1.4mm 3mm;border-radius:1mm}
.fg{margin:3mm 0 4mm;break-inside:avoid} .fg img{display:block;width:100%;border:.25mm solid #E4E7EC;border-radius:1.5mm} .fg figcaption{font-size:7.8pt;color:#475467;margin-top:1.4mm}
.toc{columns:2;column-gap:10mm;font-size:9.4pt} .toc div{break-inside:avoid;margin-bottom:1.4mm;display:flex;gap:3mm}.toc b{font:500 8pt Sora;color:#B51232;width:7mm}
.rule{border:0;border-top:.3mm solid var(--line);margin:5mm 0}
.dd{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm} .dd .c{break-inside:avoid} .dd .stage{min-height:19mm;padding:2.5mm} .dd .cap{margin-top:1.2mm}
.no2,.ok2b{display:inline-block;font:500 6.6pt Sora;letter-spacing:.12em;padding:.3mm 1.6mm;border-radius:.8mm;margin-right:1.6mm;text-transform:uppercase}.no2{background:#FEF3F2;color:#B42318}.ok2b{background:#ECFDF3;color:#067647}
.kv td:first-child{width:38mm;color:#475467} td b{font-weight:600}
.num{font:500 8pt Sora;color:#B51232;letter-spacing:.14em}
.stage svg{max-width:100%;height:auto}
"""

def cover():
    big_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">' + corp_a_svg('#13213A') + '</svg>'
    big = '<div class="big">' + svg_sized(big_svg, 150, 150) + '</div>'
    return f'''<div class="cover">{wm_w(230, "a1", WHITE, DK)}{big}
<div class="k">Brand guidelines</div><h1>Cardinal<br>Brand Guidelines</h1><div class="rc">Version 1.0</div>
<div class="meta">17 December 2026<br>Corporate identity approved by the founder, with ochre as the Trade accent. Public rollout is a separate decision.<br>Files, palette and templates: the v1.0 release folder.</div></div>'''

def intro():
    return f'''<section class="chap"><p class="kick">About this document</p><h2>How to use these guidelines</h2>
<p class="lede">Cardinal is the master brand of a family of business software products. These guidelines let anyone, without the design conversations that produced them, draw the mark correctly, choose colours, set type, build a product lockup and know what is not allowed.</p>
<div class="grid g2"><div><h3>What this covers</h3><ul><li>The wordmark and the compact A, with measured clear space and minimum sizes</li><li>Colour for the corporate identity, the products and operational status</li><li>Typography, licences and fallbacks</li><li>Product lockups, app icons and how to extend the family</li><li>Accessibility, correct and prohibited use, applications</li></ul></div>
<div><h3>What this does not cover</h3><ul><li>The full website design and the application design system, each its own workstream</li><li>Public launch and product deployments</li><li>Trademark, domain and social-handle clearance (Strategy owns it; nothing has been cleared)</li></ul></div></div>
<h3>Status of each part</h3>
<table><tr><th>Part</th><th>Status</th><th>Note</th></tr>
<tr><td>Master wordmark, treatment A1 (first A crimson, second A and all other letters Midnight)</td><td>{tag("Approved","ok2")}</td><td>Do not reopen</td></tr>
<tr><td>Compact A: white A on Midnight (app icon), crimson A on white (light avatar)</td><td>{tag("Approved","ok2")}</td><td>16 px favicon uses the small cut</td></tr>
<tr><td>Palette: Midnight Navy and Signature Crimson; product accents; status colours</td><td>{tag("Approved","ok2")}</td><td>Use the exact values in this document</td></tr>
<tr><td>People, Accord, Connect, Trade, Procurement accents</td><td>{tag("Approved","ok2")}</td><td>Trade is ochre {PCOL["trade"].upper()} (founder decision, 17 December 2026). Procurement colour approved, name provisional</td></tr>

<tr><td>Product name \u201cProcurement\u201d</td><td>{tag("Provisional")}</td><td>Working identity CARDINAL PROCUREMENT. Strategy is assessing KenTender recognition.</td></tr>
<tr><td>Shared icon family of twenty</td><td>{tag("Approved","ok2")} / {tag("Illustrative")}</td><td>Five product glyphs approved. The other fifteen show how the family extends and commit to no product.</td></tr>
<tr><td>CMYK and spot values; physical proofs</td><td>{tag("Provisional")}</td><td>Naive conversions only. No physical proof has been checked.</td></tr></table>
<h3>Naming and governance</h3>
<ul><li><b>Cardinal</b> is the public name. <b>Cardinal ICT</b> is reserved for legal contexts (contracts, registration, statutory notices). Verify the exact registered name before a document is released; the sample legal suffixes, people, domains, addresses and contact details in these files are placeholders and must never reach live collateral.</li>
<li><b>Midas</b> is retired. Payments is now <b>Cardinal Connect</b>.</li>
<li>Every product uses the same corporate lettering. Only the descriptor and the accent change.</li>
<li>No trademark, domain or social-handle clearance is established. Known similarity flags are carried forward for Strategy: Cardinal Insurance Management Systems, Cardinal Health, CardinalCommerce, and Adobe\u2019s white A on a red tile.</li></ul>
<h3>Contents</h3><div class="toc"><div><b>1</b>The mark</div><div><b>2</b>Colour</div><div><b>3</b>Typography</div><div><b>4</b>Product lockups and icons</div><div><b>5</b>Extending the family</div><div><b>6</b>Accessibility and status colours</div><div><b>7</b>Correct and prohibited use</div><div><b>8</b>Applications</div><div><b>9</b>Files, reproduction and open items</div></div></section>'''

def mark():
    wd = final_word(); X = wd.H
    var = [('full-colour', wm('a1'), 'light', 'Full colour', 'Default on white, Mist and light photography.'), ('reversed', wm('a1', WHITE, DK), 'mid', 'Reversed', 'On Midnight and dark surfaces. First A #BE2E4B when the cap height is 20 px or more.'),
           ('reversed-small', wm('a1', WHITE, LIFT45), 'mid', 'Reversed, small', 'First A #CD5E74 when the cap height is under 20 px (about 180 px wide).'), ('midnight', wm('mono', MID), 'light', 'One colour, Midnight', 'Working screens: headers, sign-in. One-colour print.'),
           ('black', wm('mono', '#000'), 'light', 'One colour, black', 'Black-only print, stamps, engraving.'), ('white', wm('mono', WHITE), 'mid', 'One colour, white', 'Dark or photographic backgrounds.')]
    vh = ''.join(f'<div class="nb">{stage(svg_sized(s, 190, round(190 / aspect(s), 1)), "mid" if bg == "mid" else "")}<p class="cap"><b>{n}.</b> {u}<br>{lnk("wordmark/svg/cardinal-wordmark-" + f + ".svg", "cardinal-wordmark-" + f + ".svg")}</p></div>' for f, s, bg, n, u in var)
    pad = X
    cs = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad-6} {-pad-6} {f(wd.W+2*pad+12)} {f(wd.H+2*pad+12)}" width="500"><rect x="{-pad-6}" y="{-pad-6}" width="{f(wd.W+2*pad+12)}" height="{f(wd.H+2*pad+12)}" fill="#fff"/>'
          f'<rect x="{-pad}" y="{-pad}" width="{f(wd.W+2*pad)}" height="{f(wd.H+2*pad)}" fill="#EFF8FF" stroke="#175CD3" stroke-width=".5" stroke-dasharray="2 1.4"/><rect x="0" y="0" width="{f(wd.W)}" height="{f(wd.H)}" fill="#fff" stroke="#175CD3" stroke-width=".4"/>'
          f'{treated(wd, "a1", MID, CRIM)}<g font-family="Inter,Arial" font-size="26" fill="#175CD3" font-weight="600"><text x="{-pad/2-8}" y="{wd.H/2+9}">X</text><text x="{wd.W+pad/2-8}" y="{wd.H/2+9}">X</text><text x="{wd.W/2-8}" y="{-pad/2+9}">X</text><text x="{wd.W/2-8}" y="{wd.H+pad/2+9}">X</text></g></svg>')
    return f'''<section class="chap"><p class="kick">1 \u00b7 The mark</p><h2>The wordmark</h2>
<p class="lede">CARDINAL is set in Sora Medium capitals with one drawn change: both As are open (no crossbar), with a flat apex. The first A carries the only accent, in Signature Crimson. The rest of the word is Midnight Navy. The artwork is supplied outlined; never retype it.</p>
{stage(wm_w(560), "", "padding:14mm")}<p class="cap">The master wordmark (treatment A1). {lnk("wordmark/svg/cardinal-wordmark-full-colour.svg")}</p>
<div class="grid g2"><div><h3>Construction</h3><table class="kv"><tr><td>Cap height</td><td>X (73 units; letters are 12 units thick)</td></tr><tr><td>Drawn A</td><td>96% of Sora\u2019s A width; legs 1.06 stems; flat apex 1.2 stems</td></tr><tr><td>Spacing</td><td>Optically equalised: an area gap limited to the top 22% of the cap height, matched to the I\u2013N pair. Closest approach of the A to its neighbour is 38% of the cap height.</td></tr><tr><td>Alignment</td><td>Feet sit on the baseline and the flat apex on the cap line, so no overshoot is needed.</td></tr></table></div>
<div><h3>Clear space and size</h3><table class="kv"><tr><td>Clear space</td><td>X, the cap height, on every side. Compact A: one third of its width.</td></tr><tr><td>Minimum wordmark</td><td>80 px wide on screen (cap height 9 px); 20 mm in print</td></tr><tr><td>With a descriptor</td><td>Wordmark 92 px wide (cap height 10 px); the whole lockup is 138 to 186 px wide</td></tr><tr><td>Compact A</td><td>24 px; 16 px only as the favicon, using the small cut</td></tr></table></div></div>
{stage(svg_sized(cs, 500, round(500 * (wd.H + 2 * pad + 12) / (wd.W + 2 * pad + 12), 1)), "", "padding:5mm")}<p class="cap">Clear space X (dashed) around the cap-height box. {lnk("wordmark/svg/cardinal-wordmark-full-colour-with-clear-space.svg", "The with-clear-space files")} carry it built in.</p>
<h3>Approved variants</h3><div class="grid g2">{vh}</div>
<div class="callout"><b>Crimson on Midnight.</b> Signature Crimson #B51232 on Midnight is only 2.67:1 and the A loses definition. The reversed wordmark uses #BE2E4B (3.17:1) at normal sizes and #CD5E74 (4.70:1) when the cap height is under 20 px. It is the same red lifted, not a second colour. Keep the first-A accent on every corporate application.</div>
<h2 style="margin-top:8mm">The compact A</h2>
<p class="lede">The A alone is the app icon, avatar and favicon. It is the same drawing as the wordmark\u2019s A, not a redraw, except for the small cut at 16 px.</p>
<div class="grid g4">
<div class="nb">{stage(tl("corporate", 70), "", "padding:5mm")}<p class="cap"><b>App icon.</b> White A on a Midnight tile.<br>{lnk("compact-a/svg/cardinal-a-app-icon-midnight-white.svg", "app-icon-midnight-white.svg")}</p></div>
<div class="nb">{stage(svg_sized(tile_svg(corp_a_svg(CRIM, CRIM, "full"), "#fff"), 70, 70), "", "padding:5mm;background:#EEF1F6")}<p class="cap"><b>Light avatar.</b> Crimson A on white.<br>{lnk("compact-a/svg/cardinal-a-avatar-light-crimson-on-white.svg", "avatar-light-crimson-on-white.svg")}</p></div>
<div class="nb">{stage(svg_sized(tile_svg(corp_a_svg(DK, DK, "full"), MID), 70, 70), "", "padding:5mm")}<p class="cap"><b>Crimson on Midnight.</b> #BE2E4B; #CD5E74 below 20 px.<br>{lnk("compact-a/svg/cardinal-a-midnight-crimson.svg", "midnight-crimson.svg")}</p></div>
<div class="nb">{stage(svg_sized(tile_svg(small_a_inner(WHITE), MID), 70, 70), "", "padding:5mm")}<p class="cap"><b>Small cut, 16 px only.</b> Legs 21% heavier, flatter apex, 14% taller.<br>{lnk("compact-a/svg/cardinal-a-favicon-16-small-cut.svg", "favicon-16-small-cut.svg")}</p></div></div>
{fig("compact-sizes.png", "The compact A at 64, 32, 24 and 16 px, rendered natively. At 16 px the standard A anti-aliases to grey, which is why the small cut exists.")}
<p>Keep the corporate A and the Accord icon distinct: their shapes overlap by about a third at most, well below the closest product pair.</p>{fig("a-vs-accord.png")}
</section>'''

def colour():
    c = [('Midnight Navy', MID, 'Primary. Wordmark letters, compact A tile, ordinary actions, selection, chart emphasis.'), ('Signature Crimson', CRIM, 'Sparse. The first A of the wordmark; the crimson A on white.'), ('Crimson on Midnight', DK, 'Reversed first A (3.17:1 on Midnight).'),
         ('Crimson on Midnight, small', LIFT45, 'Reversed first A below 20 px (4.70:1).'), ('Mist', MIST, 'Light panel background.'), ('White', WHITE, 'Light background; the A on Midnight.')]
    cs = ''.join(sw(n, h, specs(h) + [role]) for n, h, role in c)
    prod = ''.join(f'<tr><td><span class="dot" style="background:{col};display:inline-block;width:3.4mm;height:3.4mm;border-radius:.8mm;vertical-align:-.5mm;margin-right:2mm"></span><b>{l.title()}</b> {tag("Provisional") if k in ('procurement',) else ""}</td><td class="mono">{col.upper()}</td><td class="mono">{pcol_dark(k).upper()}</td><td>{contrast(col, WHITE):.2f}</td><td>{contrast(col, MIST):.2f}</td><td>{contrast(pcol_dark(k), MID):.2f}</td><td>{contrast(WHITE, col):.2f}</td></tr>' for k, l, cat, col in PRODUCTS)
    st = ''.join(f'<tr><td>{pill(k)}</td><td class="mono">{v["c"].upper()}</td><td class="mono">{v["bg"].upper()}</td><td class="mono">{v["tx"].upper()}</td><td>{contrast(v["tx"], v["bg"]):.2f}</td></tr>' for k, v in STATUS.items())
    cm = [(n, h, naive_cmyk(h)) for n, h, _ in c[:2]] + [('Mist', MIST, naive_cmyk(MIST))]
    return f'''<section class="chap"><p class="kick">2 \u00b7 Colour</p><h2>Colour</h2>
<p class="lede">Three separate groups that never mix: the corporate identity, the product accents, and operational status. Midnight carries the brand; crimson is a signature, used sparingly.</p>
<h3>Corporate identity</h3><div class="grid g3">{cs}</div>
<p class="small">*CMYK values are naive conversions (RGB to CMYK) and are starting points for a printer\u2019s proof, not specifications. No physical proof has been checked.</p>
<div class="callout"><b>Rules.</b> Midnight is primary. Crimson is the first A and nothing else: never a website panel, hero or button, and never an error colour. Ordinary actions, selection and chart emphasis stay Midnight. Operational red (#D92D20) is for errors and destructive actions only, and a destructive action is always labelled in words.</div>
<h3>Product accents</h3>
<table><tr><th>Product</th><th>On light</th><th>On Midnight</th><th>Text on white</th><th>Text on Mist</th><th>Lifted on Midnight</th><th>White on accent</th></tr>{prod}</table>
<p>Product accents are used on brand surfaces only: descriptors, app icons, switchers, sign-in identity, headers, product cards, collateral and covers. Never for status or for ordinary controls.</p>
<p>The accents are not equally far from the status colours. People and Connect are 26\u00b0 and 32\u00b0 from information blue on the colour wheel and need a check on real screens; Accord is 46\u00b0 from error red, Procurement 47\u00b0 from success green. <b>Trade ochre is the closest to a status colour</b>: 18\u00b0 from warning orange on the colour wheel, and under simulated red-green colour blindness its distance to the warning colour is small. So Trade ochre is never used for a warning or any status; a warning inside a Trade screen keeps its own orange, its icon and its words; and the accent is always paired with the product name. Always pair the accent with the product name and a status with its icon and text.</p>
<h3>Operational status</h3>
<table><tr><th>Status</th><th>Icon</th><th>Background</th><th>Text</th><th>Text on background</th></tr>{st}</table>
<h3>Print guidance</h3>
<ul><li>Supply the vector PDF or SVG; ask the printer for a <b>proof</b> before a run. The release carries RGB artwork: the printer converts to CMYK or maps to a spot colour.</li>
<li>Starting points only: Midnight {" ".join(str(x) for x in naive_cmyk(MID))}, Crimson {" ".join(str(x) for x in naive_cmyk(CRIM))}, Mist {" ".join(str(x) for x in naive_cmyk(MIST))} (C M Y K %). Treat Midnight as a deep navy build, not a rich black; check it beside black text.</li>
<li>One colour on stock: use the black or one-colour Midnight wordmark. Reversed out of a black or dark panel: the white wordmark.</li>
<li>The closest approach of the A to its neighbour is 0.85 mm at the 20 mm minimum width, so no trap is needed (typical registration is 0.1 to 0.2 mm).</li>
<li><b>Status of physical checks:</b> not done. Printer proofs, foil, emboss and signage fabricator proofs are pending.</li></ul>
<h3>Supporting neutrals (provisional)</h3>
<p class="small">Templates use muted text #475467 and hairline rules #D0D5DD. These are working neutrals only; the application design system will define the final scale.</p></section>'''

def typography():
    stack = lambda t: f'<div class="stage left" style="padding:4mm 6mm">{t}</div>'
    return f'''<section class="chap"><p class="kick">3 \u00b7 Typography</p><h2>Typography</h2>
<p class="lede">Two families do the work. Sora is the brand voice: the wordmark letters, descriptors and display headings. Inter is the working typeface for every product screen and document. IBM Plex Mono is for data and code.</p>
<table><tr><th>Family</th><th>Use</th><th>Weights</th><th>Tracking</th><th>Fallback stack</th></tr>
<tr><td><b>Sora</b></td><td>Wordmark (outlined), descriptors, display headings in marketing and documents</td><td>Medium 500 headings; Light 300 descriptors at normal sizes; Regular 400 descriptors under 12 px cap height</td><td>Descriptors +0.2 em, capitals. Headings 0 to \u22120.01 em.</td><td class="mono">Sora, Inter, "Segoe UI", Arial, sans-serif</td></tr>
<tr><td><b>Inter</b></td><td>Product screens, body text, tables, forms, documents</td><td>Regular 400, Medium 500, SemiBold 600</td><td>0 (use the font\u2019s own spacing)</td><td class="mono">Inter, system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif</td></tr>
<tr><td><b>IBM Plex Mono</b></td><td>Amounts in tables, references, code, identifiers</td><td>Regular 400, Medium 500</td><td>0</td><td class="mono">"IBM Plex Mono", ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace</td></tr></table>
<div class="grid g2"><div>{stack(f'<span style="font:500 26pt Sora;color:{MID}">Business software, built to last.</span>')}<p class="cap">Sora Medium, display. The line is a homepage example, not final copy.</p></div>
<div>{stack(f'<span style="font:10pt/1.5 Inter;color:{MID}">Inter Regular for body text. Sample paragraph: names, amounts and dates set in a clear, even rhythm, with the most important figure first.</span>')}<p class="cap">Inter Regular, 10 pt on 15 pt.</p></div></div>
<h3>African-language coverage</h3>
<p>Only Inter, of the three families, contains the Hausa, Yoruba and Akan letters we checked. Sora and IBM Plex Mono do not.</p>
<table><tr><th>Letters checked</th><th>Inter</th><th>Sora</th><th>IBM Plex Mono</th></tr>
<tr><td>Hausa \u0253 \u0257 \u0199 \u0181 \u018a \u0198 \u02bc</td><td>All present</td><td>Missing</td><td>Hooked letters missing</td></tr>
<tr><td>Yoruba \u1eb9 \u1ecd \u1e63 with tone marks</td><td>All present</td><td>Missing</td><td>\u1e63 missing</td></tr>
<tr><td>Akan \u025b \u0254 \u0190 \u0186</td><td>All present</td><td>Missing</td><td>Missing</td></tr></table>
<div class="callout"><b>Rule.</b> Set any text that may carry these letters in Inter, including headings (use Inter Medium where Sora Medium would be used). Sora is for English and Swahili display lines, descriptors and the artwork only. Character presence was checked in the font files; rendering of stacked tone marks has not been user-tested.</div>
<h3>Sources and licensing</h3>
<table><tr><th>Family</th><th>Source</th><th>Licence</th><th>Copyright</th></tr>
<tr><td>Sora</td><td>Google Fonts repository, <span class="mono">ofl/sora</span></td><td>SIL Open Font License 1.1</td><td>2019 The Sora Project Authors</td></tr>
<tr><td>Inter</td><td>Google Fonts repository, <span class="mono">ofl/inter</span></td><td>SIL Open Font License 1.1</td><td>2020 The Inter Project Authors</td></tr>
<tr><td>IBM Plex Mono</td><td>Google Fonts repository, <span class="mono">ofl/ibmplexmono</span></td><td>SIL Open Font License 1.1, Reserved Font Name \u201cPlex\u201d</td><td>2017 IBM Corp.</td></tr></table>
<ul><li><b>Redistribution.</b> The OFL lets us bundle and redistribute the fonts, embed them in PDFs and documents, and self-host them for the web, provided each copy travels with its licence text and copyright line and the fonts are not sold on their own. The release bundles the unmodified upstream files with their licence texts ({lnk("fonts/", "fonts/")}).</li>
<li><b>Modified fonts.</b> The OFL permits modification. A modified Plex may not use the Reserved Font Name \u201cPlex\u201d. The static Sora and Inter files in <span class="mono">fonts/static</span> are instances pinned from the upstream variable fonts with fontTools (axes fixed, outlines untouched), for Word and PowerPoint, which cannot use variable axes. Sora and Inter declare no Reserved Font Name. This is a reading of the licence, not legal advice.</li></ul>
<h3>Outlined artwork or live text</h3>
<table><tr><th>Use outlined artwork</th><th>Use live text</th></tr><tr><td><ul><li>The wordmark and every product lockup, including descriptors (they are drawn paths)</li><li>Print artwork for fabricators and printers</li><li>Anything where the font may not be installed and the lettering is the brand</li></ul></td>
<td><ul><li>Headings and body text in documents, slides and screens (Sora, Inter)</li><li>Email signatures (the clients\u2019 own Arial; the wordmark is an image)</li><li>PDFs for reading: embed fonts. Printers may request outlined PDFs.</li></ul></td></tr></table>
{fig("descriptor-actual-size.png", "Sora Light descriptors at actual size. At a wordmark cap height of 10 px the Light stem is 0.62 px and greys out; at 12 px it is 0.75 px and holds. Under 12 px use Sora Regular; under 10 px use the wordmark alone.")}</section>'''

def products():
    rows = ''.join(f'<tr><td><b>{l}</b></td><td>{cat}</td><td class="mono">{round(W/H,2)} : 1</td><td>{round(10*W/H)} px</td><td>{round(12*W/H)} px</td><td>{tag("Provisional") if k in ('procurement',) else tag("Approved","ok2")}</td></tr>' for k, l, cat, c in PRODUCTS for svg, W, H in [lockup_svg(k)])
    lins = ''.join(f'<div class="nb">{stage(lk_w(k, 250), "", "padding:5mm;justify-content:flex-start")}{stage(lk_w(k, 250, "dark"), "mid", "padding:5mm;margin-top:1.5mm;justify-content:flex-start")}</div>' for k, *_ in PRODUCTS[:4])
    lastrow = f'<div class="nb">{stage(lk_w("procurement", 250), "", "padding:5mm;justify-content:flex-start")}{stage(lk_w("procurement", 250, "dark"), "mid", "padding:5mm;margin-top:1.5mm;justify-content:flex-start")}</div>'
    icons = ''.join(f'<div class="nb" style="text-align:center">{stage(tl(k, 64), "", "padding:4mm")}<p class="cap"><b>{ICONS[k]["name"]}</b>{"<br>" + tag("Provisional") if k in ('procurement',) else ""}</p></div>' for k in ICONS)
    return f'''<section class="chap"><p class="kick">4 \u00b7 Product lockups and icons</p><h2>Product lockups</h2>
<p class="lede">Every product is the same corporate wordmark, a hairline and a descriptor. The corporate lettering is never changed. The descriptor and the app icon carry the product.</p>
<h3>Construction</h3><ul><li>CARDINAL, then a hairline (1.7 units, 28% opacity of the wordmark colour), then the product name in Sora Light capitals, tracked +0.2 em, 60% of the wordmark cap height.</li><li>The gap each side of the hairline is 0.62 of the cap height.</li><li>The descriptor is set in the product accent on light surfaces and the lifted accent on Midnight. The first A stays crimson (lifted on dark).</li><li>On working screens the wordmark may be one colour Midnight and the descriptor keeps the accent where it is legible (the \u201cneutral\u201d files).</li></ul>
<div class="grid g2">{lins}{lastrow}</div><p class="cap">Files: {lnk("products/lockups/svg/", "products/lockups/svg/")}, eleven per product. Procurement is provisional (the name).</p>
<h3>Choosing the file: surface, use and cap height</h3>
<p>Measure the <b>wordmark cap height</b> (the height of the capital letters of CARDINAL, not the whole lockup). Two thresholds apply and they are the same for every product: <b>20 px</b>, below which the reversed first A is lifted from #BE2E4B to #CD5E74, and <b>12 px</b>, below which the descriptor changes from Sora Light to Sora Regular. Light surfaces keep the first A in #B51232 at every size. Below <b>10 px</b> there is no lockup: use the wordmark alone, or the product icon, and name the product in Inter.</p>
<table class="lk"><tr><th>Use</th><th>Surface</th><th>Under 12 px</th><th>12 to 19 px</th><th>20 px and over</th></tr>
<tr><td rowspan="2"><b>Full colour</b><br><span class="small">marketing, documents, covers, anywhere the red A belongs</span></td><td>Light</td><td>{lnk("products/lockups/svg/cardinal-people-lockup-small-light.svg", "small-light")}</td><td colspan="2">{lnk("products/lockups/svg/cardinal-people-lockup-light.svg", "light")}</td></tr>
<tr><td>Midnight or dark</td><td>{lnk("products/lockups/svg/cardinal-people-lockup-small-reversed.svg", "small-reversed")}</td><td>{lnk("products/lockups/svg/cardinal-people-lockup-reversed-lifted.svg", "reversed-lifted")}</td><td>{lnk("products/lockups/svg/cardinal-people-lockup-reversed.svg", "reversed")}</td></tr>
<tr><td rowspan="2"><b>Operational</b><br><span class="small">sign-in, application headers, switchers, working screens: one-colour wordmark, accent descriptor</span></td><td>Light</td><td>{lnk("products/lockups/svg/cardinal-people-lockup-neutral-small-light.svg", "neutral-small-light")}</td><td colspan="2">{lnk("products/lockups/svg/cardinal-people-lockup-neutral-light.svg", "neutral-light")}</td></tr>
<tr><td>Midnight or dark</td><td>{lnk("products/lockups/svg/cardinal-people-lockup-neutral-small-dark.svg", "neutral-small-dark")}</td><td colspan="2">{lnk("products/lockups/svg/cardinal-people-lockup-neutral-dark.svg", "neutral-dark")}</td></tr></table>
<p class="small">File names above use People as the example; every product has all eleven. {lnk("products/lockups/lockup-rules.json", "lockup-rules.json")} states the same rule for code.</p>
<h3>What is in each file</h3>
<table class="lk"><tr><th>File</th><th>First A</th><th>Other letters</th><th>Descriptor colour</th><th>Descriptor weight</th></tr>
<tr><td>light</td><td>#B51232</td><td>Midnight</td><td>accent</td><td>Light</td></tr><tr><td>small-light</td><td>#B51232</td><td>Midnight</td><td>accent</td><td>Regular</td></tr>
<tr><td>reversed</td><td>#BE2E4B</td><td>White</td><td>lifted accent</td><td>Light</td></tr><tr><td>reversed-lifted</td><td>#CD5E74</td><td>White</td><td>lifted accent</td><td>Light</td></tr><tr><td>small-reversed</td><td>#CD5E74</td><td>White</td><td>lifted accent</td><td>Regular</td></tr>
<tr><td>neutral-light</td><td>Midnight</td><td>Midnight</td><td>accent</td><td>Light</td></tr><tr><td>neutral-small-light</td><td>Midnight</td><td>Midnight</td><td>accent</td><td>Regular</td></tr>
<tr><td>neutral-dark</td><td>White</td><td>White</td><td>lifted accent</td><td>Light</td></tr><tr><td>neutral-small-dark</td><td>White</td><td>White</td><td>lifted accent</td><td>Regular</td></tr></table>
<p class="small">The accent is the product colour on light surfaces. The lifted accent is the same hue lightened to 4.5:1 on Midnight (the value is in the palette). The black and white one-colour files carry no accent and are for print, engraving and single-colour reproduction only; do not use them on screens where the product accent is available.</p>
{fig("lockup-proof-connect-full-colour-enlarged.png", "Cardinal Connect, full colour, at wordmark cap heights 11, 12, 16, 19 and 20 px, enlarged 2\u00d7. The reversed A changes at 20 px and the descriptor weight at 12 px; each row is labelled with the file used.")}
{fig("lockup-proof-procurement-operational-enlarged.png", "Cardinal Procurement, operational, the same five cap heights. The wordmark stays all Midnight or all white; only the descriptor carries the accent and its weight changes at 12 px.")}
<p class="small">Both pairs for each product, an actual-size sheet and the machine-readable results of the 100-case boundary check are in the release: {lnk("guidelines/figures/", "guidelines/figures/")} and {lnk("products/lockups/lockup-boundary-checks.csv", "lockup-boundary-checks.csv")}.</p>
<h3>Descriptor exceptions and long names</h3>
<table><tr><th>Product</th><th>Category line</th><th>Lockup aspect</th><th>Min width, cap 10 px</th><th>Width, cap 12 px</th><th>Status</th></tr>{rows}</table>
<ul><li><b>Under 12 px cap height</b> (about 105 px wordmark width): the Sora Regular descriptor, in the small files above. The Light stem is 0.62 px at a 10 px cap height and greys out.</li>
<li><b>Under 10 px cap height:</b> no lockup. Use the wordmark alone (not below 80 px wide) or the product icon, and name the product in Inter beside it.</li>
<li><b>Long names.</b> PROCUREMENT (11 letters) is the longest lockup proven (18.6 : 1). A new name longer than that needs a design review before it is adopted.</li>
<li><b>Headers.</b> The preferred header lockup is the operational file at cap height 14 px. If space is short, step down to 12 px with the same file; below 12 px switch to the neutral-small file; below 10 px replace the lockup with the product icon and the product name as text. At 390 px wide, PEOPLE and PROCUREMENT both fit at cap height 14 px.</li></ul>
<h3>App icons</h3><div class="grid g6">{icons}</div>
<ul><li>Tile 100 units, corner radius 22.4, white glyph on the accent. The corporate icon is a white A on Midnight.</li><li>Glyphs are flat-ended, built from discs, rectangles and polygons at 90\u00b0 and 45\u00b0, and sit inside a 56-unit safe zone.</li><li>Shape carries recognition, colour is secondary: in greyscale the tiles converge, so shapes are kept distinct. The closest pair among the twenty overlaps by 66% (Inventory and Compliance); among the five products and the corporate A it is lower.</li><li>Platform exports are in {lnk("app-icons/", "app-icons/")}: iOS 1024 (opaque square; the system rounds it), Android adaptive foreground and monochrome (glyph inside the 66 dp safe zone), Play 512, PWA any and maskable.</li></ul>
{fig("installed-apps.png", "Installed apps at phone sizes beside the corporate A. The shapes, not only the colours, tell them apart.")}
<h3>One product across its placements: Accord</h3>
{fig("accord-placements.png", "Accord across the descriptor lockup, app icon, product switcher, sign-in identity, application header, website product card and document cover. The same rules apply to People, Connect, Trade and Procurement.")}</section>'''

def extend():
    dom = {}
    for n, k in DOMAIN.items(): dom.setdefault(k, []).append(n)
    dr = ''.join(f'<tr><td><span style="display:inline-block;width:3.4mm;height:3.4mm;border-radius:.8mm;background:{PCOL[k]};vertical-align:-.5mm;margin-right:2mm"></span>{PLABEL[k].title()} family</td><td>{", ".join(v)}</td></tr>' for k, v in dom.items())
    return f'''<section class="chap"><p class="kick">5 \u00b7 Extending the family</p><h2>Growing to twenty products and beyond</h2>
<p class="lede">The identity is designed so that a twentieth product looks as much a Cardinal product as the first. A domain owns a hue, not a single product, so the palette stays calm as the portfolio grows.</p>
{fig("family-growth.png", "Twenty tiles. Five are approved products; the other fifteen are illustrative and commit Cardinal to nothing.")}
<h3>Domains and hues (proposal)</h3><table><tr><th>Domain hue</th><th>Illustrative products</th></tr>{dr}</table>
<h3>Adding a product: the steps</h3>
<ol><li><b>Name.</b> \u201cCardinal\u201d plus one word, set as an uppercase descriptor. Check length against PROCUREMENT (11 letters). Strategy clears the name before design starts.</li>
<li><b>Colour.</b> Use the domain hue. A new domain needs a new hue: text contrast of at least 4.5:1 on white and Mist; a lifted version of at least 4.5:1 on Midnight; at least 25\u00b0 on the colour wheel from every status colour (flag anything under 30\u00b0 for a check on real screens); a visible difference from the nearest sibling in the lineup.</li>
<li><b>Glyph.</b> Flat ends, 90\u00b0 and 45\u00b0, discs, rectangles and polygons only, inside the 56-unit safe zone. Compare its silhouette with the other glyphs and with the corporate A; do not accept a pair more alike than the closest existing one.</li>
<li><b>Lockup and exports.</b> Build the lockup with the unchanged wordmark and a descriptor; export light, reversed, neutral, small and one-colour versions, the app icon, and the platform exports.</li>
<li><b>Review.</b> The design authority and the founder sign off. Update the palette file and the manifest, then announce a minor version.</li></ol>
<div class="callout warn"><b>Never</b> recolour the corporate mark per product, add a symbol to the wordmark, or reuse crimson as a product accent.</div></section>'''

def access():
    rows = [('Midnight on white', MID, WHITE), ('Midnight on Mist', MID, MIST), ('Signature Crimson on white (first A, graphic)', CRIM, WHITE), ('Crimson on Midnight, #BE2E4B (graphic, 3:1 needed)', DK, MID), ('Crimson on Midnight, #CD5E74 (small, 4.5:1)', LIFT45, MID), ('White on Midnight', WHITE, MID)]
    tr = ''.join(f'<tr><td>{n}</td><td class="mono">{a.upper()} on {b.upper()}</td><td>{contrast(a, b):.2f}</td></tr>' for n, a, b in rows)
    return f'''<section class="chap"><p class="kick">6 \u00b7 Accessibility and status colours</p><h2>Accessibility and status</h2>
<p class="lede">Brand colour never carries meaning on its own. Status always has an icon and words, and ordinary actions stay Midnight so that red means something.</p>
<h3>Contrast on the surfaces we use</h3><table><tr><th>Pairing</th><th>Values</th><th>Contrast</th></tr>{tr}</table>
<p class="small">WCAG 2.x contrast ratios computed from the sRGB values. Text needs 4.5:1; graphics and large lettering need 3:1. Product accent figures are in the Colour chapter.</p>
<h3>Review matched, Failed and Reverse payment, together</h3>
<p>A Connect screen has a primary action, a failure and a destructive action in view at once. They must not be confusable with each other or with the brand.</p>
{fig("status-three-together.png", "The same three states in light and dark. The primary action is Midnight; the failure pairs a red icon with the word Failed; the destructive action is labelled in words and outlined in error red.")}
{fig("status-control-contrast.png", "Contrast of the controls on actual surfaces.")}
{fig("status-connect-screen.png", "A Connect operations screen. Sample names and amounts are placeholders. Selection and chart emphasis are Midnight; the product accent appears only in the header identity.")}
<h3>Rules</h3><ul><li>Pair each status with an icon and text; never colour alone.</li><li>Ordinary actions, selection and chart emphasis are Midnight. Operational red is for errors and destructive actions only; label every destructive action.</li><li>Do not use brand crimson, or a product accent, as a status colour, and do not put an error and the brand red side by side.</li><li>Product accents are for brand surfaces; on operational screens keep them to the identity strip.</li></ul>
<h3>Checks done and pending</h3><table><tr><th>Done</th><th>Pending</th></tr><tr><td><ul><li>Contrast ratios computed for all pairings above</li><li>Hue distance from each product accent to each status colour</li><li>A standard colour-vision simulation of the three Trade candidates (a calculation, not user testing)</li><li>Icon silhouettes compared pairwise</li></ul></td><td><ul><li>Testing with colour-blind users and on real devices in sunlight</li><li>A formal accessibility audit of live screens</li><li>Hausa, Yoruba and Akan text on real screens</li></ul></td></tr></table></section>'''

def prohibited():
    wd = final_word(); AR = aspect(wordmark_svg())
    def thumb(inner, bg='#fff', h=19): return f'<div class="stage" style="background:{bg};min-height:{h}mm;padding:2.5mm;overflow:hidden">{inner}</div>'
    def card(ok, inner, text, bg='#fff'): return f'<div class="c nb">{thumb(inner, bg)}<p class="cap"><span class="{"ok2b" if ok else "no2"}">{"Do" if ok else "Do not"}</span>{text}</p></div>'
    pin = '<path d="M0 0c-6-8-9-12-9-17a9 9 0 0118 0c0 5-3 9-9 17z" fill="#B51232" transform="translate(0 0)"/><circle cx="0" cy="-17" r="3.2" fill="#fff"/>'
    stretch = svg_sized(wordmark_svg().replace('<svg ', '<svg preserveAspectRatio="none" '), 150, 40)
    perprod = f'<div>{svg_sized(wordmark_svg("mono", fg=PCOL["people"]), 200, round(200/AR, 1))}</div>'
    pinsvg = f'<div style="position:relative">{svg_sized(wordmark_svg(), 200, round(200/AR, 1))}<svg viewBox="-12 -28 24 30" style="position:absolute;left:33px;top:-18px" width="22">{pin}</svg></div>'
    redhero = f'<div style="width:100%;background:{CRIM};padding:5mm 4mm;text-align:left">{svg_sized(wordmark_svg("mono", fg=WHITE), 150, round(150/AR, 1))}<div style="font:500 12pt Sora;color:#fff;margin-top:3mm">Business software, built to last.</div></div>'
    errbtn = f'<div style="display:flex;gap:3mm;align-items:center"><span class="btn" style="background:{CRIM}">Reverse payment</span><span class="btn" style="background:{CRIM}">Review matched</span></div>'
    lowc = svg_sized(wordmark_svg(), 200, round(200/AR, 1))
    shadow = f'<div style="filter:drop-shadow(1.2mm 1.2mm 0 rgba(0,0,0,.35))">{svg_sized(wordmark_svg(), 200, round(200/AR, 1))}</div>'
    rot = f'<div style="transform:rotate(-8deg)">{svg_sized(wordmark_svg(), 190, round(190/AR, 1))}</div>'
    crimdesc = f'<div>{svg_sized(lockup_svg("people", "a1", fg=MID, acc=CRIM, dcol=CRIM)[0], 220, round(220*lockup_svg("people")[2]/lockup_svg("people")[1], 1))}</div>'
    newacc = f'<div>{svg_sized(wordmark_svg("a2"), 200, round(200/AR, 1))}</div>'
    ok1 = svg_sized(wordmark_svg(), 200, round(200/AR, 1))
    ok2 = lk_w('accord', 230, 'dark'); ok3 = f'<div style="display:flex;gap:3mm;align-items:center"><span class="btn">{ "Review matched" }</span><span class="btn sec">Retry failed</span><span class="btn dng">Reverse payment</span></div>'
    ok4 = f'<div style="width:100%;background:{MID};padding:5mm 4mm;color:#fff">{svg_sized(wm("a1", WHITE, DK), 150, round(150/AR, 1))}<div style="font:500 12pt Sora;margin-top:3mm">Business software, built to last.</div></div>'
    return f'''<section class="chap"><p class="kick">7 \u00b7 Correct and prohibited use</p><h2>Correct and prohibited use</h2>
<p class="lede">The mark is easy to damage because it is simple. These are the mistakes we expect, drawn so they can be recognised.</p>
<div class="dd">
{card(True, ok1, 'Use the supplied artwork, undistorted, with clear space.')}{card(True, ok2, 'Reverse on Midnight with the lifted crimson and the lifted product accent.', MID)}
{card(True, ok4, 'The website opens in Midnight and light. Crimson is only the small signature in the mark.', '#fff')}{card(True, ok3, 'Primary actions Midnight; the destructive action labelled in words.')}
{card(False, stretch, 'Stretch, squash, rotate, outline or add effects.')}{card(False, rot, 'Rotate or set the wordmark on a slant.')}
{card(False, shadow, 'Add shadows, glows, bevels or outlines.')}{card(False, perprod, 'Recolour the corporate mark per product. Only the descriptor and icon change.')}
{card(False, redhero, 'Use red website panels, heroes or buttons.', '#fff')}{card(False, pinsvg, 'Add decorative pins, symbols or taglines to the wordmark.')}
{card(False, errbtn, 'Use brand crimson for actions or errors. Red means error, and only operational red does.')}{card(False, crimdesc, 'Set the descriptor in crimson, or move the accent to another letter.')}
{card(False, newacc, 'Use a different accent treatment (second A, tip, I). Treatment A1 is the only approved one.')}{card(False, f'<div style="background:{CRIM};padding:4mm">{svg_sized(wordmark_svg(), 190, round(190/AR, 1))}</div>', 'Place the master on crimson, or any busy or low-contrast background.', '#fff')}
</div></section>'''

def apps():
    cards = f'''<div class="grid g2"><div class="nb">{fig("print-card-front.png", "", w="100%")}</div><div class="nb">{fig("print-card-back.png", "", w="100%")}</div></div><p class="cap">Business card, 85 \u00d7 55 mm with 3 mm bleed. {lnk("print/cardinal-business-card-85x55-bleed3.pdf")}. All details are placeholders.</p>'''
    return f'''<section class="chap"><p class="kick">8 \u00b7 Applications</p><h2>Applications</h2>
<p class="lede">The same few moves everywhere: a Midnight surface or a light one, the wordmark with its crimson A, generous space, and the product accent only where a product speaks. Proofs below use placeholder names, addresses and amounts.</p>
<h3>Digital</h3>{fig("app-homepage.png", "Homepage opening in the approved restrained direction: Midnight and light, crimson only as the small signature in the mark. The line \u201cBusiness software, built to last.\u201d is an example, not final copy. A separate website brief will follow.")}
{fig("app-laptop.png", "A product screen with the working one-colour wordmark and the product identity in the header.")}
<h3>Stationery and print</h3>{cards}
<div class="grid g2"><div>{fig("print-letterhead.png", "Letterhead, A4. " , w="100%")}<p class="cap">{lnk("print/cardinal-letterhead-A4.pdf")} and {lnk("templates/Cardinal_Letterhead_Template_v1.0.docx", "the Word template")}</p></div>
<div>{fig("print-proposal-cover.png", "Proposal template cover (Word).", w="100%")}<p class="cap">{lnk("templates/Cardinal_Proposal_Template_v1.0.docx", "Proposal template")}; the presentation template is {lnk("templates/Cardinal_Presentation_Template_v1.0.pptx", "here")}.</p></div></div>
<h3>Presentations and email</h3><div class="grid g2"><div>{fig("print-deck-title.png", "Presentation: title slide.")}</div><div>{fig("print-deck-family.png", "Presentation: the family, title-only layout.")}</div></div>
{fig("email-signature.png", "Email signature. Tables and inline styles only, Arial (the client\u2019s own font) and a 150 px wordmark image at 2x; the plain-text fallback is in the email folder. All personal details are placeholders.", w="62%")}
<h3>Signage</h3>{fig("app-reception.png", "Reception wall lettering: dimensional letters with a lacquered crimson A on Midnight. A fabricator takes the outline drawings in print/pdf at the size drawn, with the clear space X.")}
{fig("app-conference.png", "Conference backdrop and lectern.")}
<p class="small">Signage and stationery mockups are drawings, not photographs of produced items. Nothing has been fabricated or printed.</p></section>'''

def files():
    return f'''<section class="chap"><p class="kick">9 \u00b7 Files, reproduction and open items</p><h2>Files and reproduction</h2>
<p class="lede">The release is a versioned folder with a manifest that maps every file to its purpose, background, size, version, approval status and source.</p>
<table><tr><th>Folder</th><th>Contents</th></tr>
<tr><td>{lnk("wordmark/", "wordmark/")}</td><td>Master wordmark, reversed, small reversed, one-colour, clear-space versions: SVG (outlined) and transparent PNG</td></tr>
<tr><td>{lnk("compact-a/", "compact-a/")}</td><td>App icon, avatars, bare A, small cut</td></tr>
<tr><td>{lnk("favicons/", "favicons/")}</td><td>favicon.ico, SVG, PNGs, Apple touch icon, web manifest and head snippet</td></tr>
<tr><td>{lnk("avatars/", "avatars/")}</td><td>Light and dark avatars, product avatars</td></tr>
<tr><td>{lnk("app-icons/", "app-icons/")}</td><td>Per product: SVG master, PNG ladder, iOS, Android adaptive and monochrome, Play, PWA any and maskable</td></tr>
<tr><td>{lnk("products/", "products/")}</td><td>Product lockups (11 variants each), icons, glyphs</td></tr>
<tr><td>{lnk("palette/", "palette/")}</td><td>Palette as JSON, CSS tokens and CSV</td></tr>
<tr><td>{lnk("print/", "print/")}</td><td>Vector PDFs, business card, letterhead</td></tr>
<tr><td>{lnk("templates/", "templates/")}</td><td>Proposal and letterhead (Word), presentation (PowerPoint)</td></tr>
<tr><td>{lnk("email/", "email/")}</td><td>Signature (HTML, plain text) and wordmark images</td></tr>
<tr><td>{lnk("fonts/", "fonts/")}</td><td>Sora, Inter, IBM Plex Mono with licences; static instances for Office</td></tr>
<tr><td>{lnk("MANIFEST.csv", "MANIFEST.csv")}</td><td>Every file with purpose, background, size, version, status and source ({lnk("MANIFEST.json", "JSON")})</td></tr></table>
<h3>Reproducing the release</h3><p>All artwork is drawn by code from one geometry engine, so every file can be rebuilt. From the repository root:</p>
<pre class="mono" style="background:#F2F4F7;padding:3mm;border-radius:1.5mm;font-size:8pt;white-space:pre-wrap">cd brand/cardinal-identity/source
./fetch_fonts.sh &amp;&amp; python3 build/fonts_build.py
cd release &amp;&amp; python3 make_release.py</pre>
<p class="small">Requires Python 3 with uharfbuzz, fontTools, Pillow, python-docx, python-pptx; Node with Playwright (Chromium); LibreOffice for the template previews. Details are in the release README.</p>
<h3>Open items</h3>
<table><tr><th>Item</th><th>Owner</th></tr>
<tr><td>Check Trade ochre beside the warning status on real Trade screens and with colour-blind users</td><td>Design with the Trade team</td></tr>
<tr><td>Trademark, domain and social-handle clearance; the similarity flags</td><td>Strategy</td></tr>
<tr><td>Procurement versus KenTender by Cardinal</td><td>Strategy</td></tr>
<tr><td>Registered legal name for footers and signatures; real addresses and contact details</td><td>Strategy / Founder</td></tr>
<tr><td>Printer proofs, CMYK and spot conversion, signage fabrication proofs</td><td>Design with the printer</td></tr>
<tr><td>Real-device icon checks; accessibility audit of live screens; Word and PowerPoint (not LibreOffice) check of the templates</td><td>Code and QA, as assigned by the owner</td></tr>
<tr><td>Refinement of the People and Trade glyphs as those products near release</td><td>Design</td></tr></table>
<h3>Changelog</h3><table><tr><th>Version</th><th>Date</th><th>Change</th></tr><tr><td>1.0.0</td><td>17 December 2026</td><td>Final release. The founder approved RC2 as the identity direction with ochre #8B6A00 as the only Trade accent; olive is retired and removed from every file. Guidance added for the closeness of Trade ochre to the warning colour. Version names and file names no longer carry rc2. Procurement stays provisional by name.</td></tr><tr><td>1.0.0-rc2</td><td>17 December 2026</td><td>Corrected product lockups after Strategy\u2019s review: eleven variants per product with operational files for dark surfaces and the small sizes, a reversed file for 12 to 19 px cap height, one selection rule (table, JSON), and a 100-case boundary check. The approved identity is unchanged. RC1 is preserved in the repository archive.</td></tr><tr><td>1.0.0-rc1</td><td>17 December 2026</td><td>First release candidate: guidelines, asset library, adoption handoff. Corporate identity approved by the founder (Route 2, Open A, treatment A1).</td></tr></table></section>'''

def page():
    body = cover() + intro() + mark() + colour() + typography() + products() + extend() + access() + prohibited() + apps() + files()
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Cardinal Brand Guidelines v1.0</title><style>{FONTS}{BASE}{CSS}</style></head><body>{body}</body></html>'

def build():
    global LINKMODE
    prepare_figures()
    os.makedirs(os.path.join(R, 'guidelines'), exist_ok=True)
    LINKMODE = 'relative'; write(os.path.join(R, 'guidelines', 'Cardinal_Brand_Guidelines_v1.0.html'), page())
    LINKMODE = 'github'; stage_html = os.path.join(HERE, '_stage', 'guidelines_pdf.html')
    # the PDF page must sit next to figures/: write it into guidelines/ under a scratch name, render, then remove
    tmp = os.path.join(R, 'guidelines', '_pdf_source.html'); write(tmp, page()); LINKMODE = 'relative'
    return tmp

if __name__ == '__main__':
    print(build())
