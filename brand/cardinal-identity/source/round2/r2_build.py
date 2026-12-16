"""Round 2 review document: assembles the single-file HTML and exports SVG assets."""
import sys, os, html, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from r2_portfolio import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
os.makedirs(OUT, exist_ok=True)
BASE = os.path.join(HERE, '..', 'build')
CSS = open(os.path.join(BASE, 'doc.css')).read() + open(os.path.join(HERE, 'r2.css')).read()
FONTCSS = open(os.path.join(BASE, 'fonts.css')).read()
DATE = '16 December 2026'

def nearest(p):
    k = min(STATUS, key=lambda k: hdist(p['sig'], STATUS[k]['c'])); return k, hdist(p['sig'], STATUS[k]['c'])

def build():
    f1, f3, f4, f6 = FAMS[0], FAMS[2], FAMS[3], FAMS[5]
    hd = {p['n']: nearest(p) for p in FAMS}
    sig_dark = RP['sig_dark']
    rec_word = wsvg('W2', RP['pri'], RP['sig'], w=360)
    rec_word_d = wsvg('W2', WHITE, sig_dark, w=360)
    rec_icons = (tile_svg(lambda fg: lam(fg, sig_dark), RP['pri'], WHITE, 84) + tile_svg(lambda fg: lam(fg, WHITE), RP['sig'], WHITE, 84)
                 + tile_svg(lambda fg: lam(fg, RP['sig']), RP['surf'], RP['pri'], 84))
    plk_html, mono20, tinted8, list20 = portfolio_section()
    routes = ''.join(route_card(i) for i in range(3))

    body = f'''
<header class="cover"><div class="wrap">
  <p class="kick">Cardinal \u00b7 Corporate identity \u00b7 Round 2</p>
  <h1>Studies in black and white, then colour.</h1>
  <p class="cover-sub">Design to Strategy and the founder \u00b7 {DATE} \u00b7 Version 1</p>
  <p class="cover-note">Seventeen monochrome studies, six palettes on identical applications, a test of red against operational status, and four products shown under one unchanged identity.</p>
  <div class="banner"><b>Status.</b> These are studies for review. No symbol, typeface or palette is approved. The website, final brand guidelines and application design system have not been started and wait for the founder\u2019s decision. Nothing from the confidential strategy document appears here.</div>
</div>
</header>

<section id="guide"><div class="wrap">
  <div class="g2" style="margin-top:2rem">
   <div class="panel"><p class="cap">How this is ordered</p><p style="margin:0">The studies come first, labelled by ID only, so the shapes can be judged before any explanation. My reading follows in Section 2, then colour, then the portfolio. The recommendation and the questions for the founder are Section 7.</p></div>
   <div class="panel"><p class="cap">What \u201cB\u201d means here</p><p style="margin:0">B is the Compass direction from Round 1, kept only for its lettering: Sora Medium, capitals, generous tracking. The compass itself is retired. Every study that is not B\u2019s lettering sits beside the unmodified B wordmark for comparison.</p></div>
  </div>
</div></section>

<section id="studies" class="chap"><div class="wrap">
  <p class="kick">Section 1</p><h2>Monochrome studies</h2>
  <p class="lede2">One colour on white, then reversed. Same size and background across all studies. Wordmark studies W1\u2013W5 are shown against the unmodified B wordmark. Symbol studies M, R, O and I are shown at five sizes, as an app icon and beside B\u2019s lettering. No rationale yet.</p>
  <h3 class="h2s" style="margin-top:2.4rem;border:0;padding:0">1a \u00b7 Family 1: Bespoke wordmark</h3>
  {sheet_words()}
  <h3 class="h2s" style="margin-top:3rem;border:0;padding:0">1b \u00b7 Families 2 to 5: Symbols</h3>
  {sheet_symbols()}
  <h3 class="h2s" style="margin-top:3rem;border:0;padding:0">1c \u00b7 Compact-size tests</h3>
  <p class="lede2">Every symbol at 64, 32, 24 and 16 pixels on white and on black. Studies that begin as lettering are shown by the compact icon they would produce.</p>
  {small_test()}
  <p class="lede2" style="margin-top:1.6rem">The five wordmarks at four sizes, and reversed.</p>
  {wordmark_small()}
</div></section>

<section id="reading" class="chap"><div class="wrap">
  <p class="kick">Section 2</p><h2>How I read the studies</h2>
  <p class="lede2">Scores are my own design judgement, out of five. They are not founder votes or user tests.</p>
  {score_table()}
  <div class="g2" style="margin-top:1.6rem">
   <div class="panel good"><p class="cap">What the work showed</p>
    <ul class="bl">
     <li><b>Type-only is a serious route.</b> B\u2019s lettering is the strongest asset in the identity so far, and none of the twelve symbols is better than the letters beside it. The one exception is the symbol made from the lettering itself (I1).</li>
     <li><b>One considered detail beats a symbol.</b> A plain tracked Sora wordmark cannot be owned: it is the most common premium-technology look. An open A, a pin in the A, or a dot above the I gives it something to own, and the pin gives colour a place to go.</li>
     <li><b>The name already has a better idea than the bird.</b> \u201cCardinal\u201d comes from the Latin <i>cardo</i>, a hinge. The cardinal points, the cardinal virtues and cardinal numbers are all the thing on which others turn. A hinge pin is a precise, quiet picture of what a master brand does for a portfolio.</li>
     <li><b>The bird is crowded and hard to abstract.</b> Cardinal Health already uses a bird-like emblem. My three abstract attempts (R1\u2013R3) read as a paper plane, a sports mascot and a soft-drink mark.</li>
    </ul></div>
   <div class="panel bad"><p class="cap">Where I differ from the Strategy review</p>
    <ul class="bl">
     <li><b>I withdraw my Round 1 recommendation of Direction C.</b> The founder and Strategy are right that the interlock reads as a broken C. I weighted the portfolio argument over first impression, and first impression matters more.</li>
     <li><b>An unmodified B wordmark is not enough.</b> It is the right benchmark, but it needs one bespoke detail to be ownable. W1\u2013W3 test three.</li>
     <li><b>The six-red shade study matters less than it looks.</b> At the small areas a pin occupies, Cardinal Red, Crimson, Carmine and Ruby sit within 9\u00b0 of hue of each other. The decision that matters is the role red plays, not the shade. Vermilion is not a candidate: it is almost the error colour itself (\u0394E 8).</li>
     <li><b>Product accent colour should not carry differentiation.</b> The accents that make products distinguishable collide with status colours. Section 6 differentiates by descriptor and by icon shape instead.</li>
    </ul></div>
  </div>
</div></section>

<section id="shortlist" class="chap"><div class="wrap">
  <p class="kick">Section 3</p><h2>The shortlist, developed</h2>
  <p class="lede2">Three routes, all built on B\u2019s lettering. Each is shown with a single point of colour, on light, on dark, in one colour, stacked, and as a compact icon down to favicon size. Colour is Midnight with Crimson, provisionally; Section 4 tests that.</p>
  {routes}
  <div class="panel" style="margin-top:1rem"><p class="cap">Small sizes</p>
   <p style="margin:0">The pin is a fine detail. In these renders it is still visible at a cap height of about 16 pixels and is gone by about 12, so below roughly 14 pixels the small-size lettering drops the pin and becomes Route 2\u2019s open A. This is ordinary responsive-logo practice: a full version, and a reduced one for the smallest uses. The compact mark draws the pin larger relative to its size so that it still shows at 24 pixels.</p></div>
</div></section>

<section id="colour" class="chap"><div class="wrap">
  <p class="kick">Section 4</p><h2>Is red right for Cardinal?</h2>
  <p class="lede2">Red is a fair candidate and I test it that way. The same B lettering, the same pin, the same applications and the same content appear in all six palettes. Only colour changes.</p>
  <h3 class="h2s" style="margin-top:2rem;border:0;padding:0">4a \u00b7 Six reds</h3>
  {reds_section()}
  <p class="lede2" style="margin-top:1rem">Each card shows the red as a field, and as the pin in the wordmark on Midnight exactly as drawn. On a dark ground the deeper reds go dark: Carmine reaches 2.4:1 and Oxblood 1.6:1, where graphics need 3:1. So on dark surfaces the signature is lifted a few steps lighter, which is how the pin is drawn everywhere below. \u0394E is the colour distance from the error red used in Section 5. Larger is easier to tell apart.</p>
  <h3 class="h2s" style="margin-top:3rem;border:0;padding:0">4b \u00b7 Six palette families on identical applications</h3>
  {palettes_section()}
  <h3 class="h2s" style="margin-top:3rem;border:0;padding:0">4c \u00b7 The numbers</h3>
  {contrast_table()}
  <div class="g2" style="margin-top:1.4rem">
   <div class="panel good"><p class="cap">What colour does best here</p>
    <ul class="bl"><li><b>Crimson as a point.</b> The pin in crimson on Midnight is the most confident thing in the set and costs almost nothing. Red does its job when it is small and exact.</li>
    <li><b>Substantial areas of red work too.</b> Families 1, 2 and 5 hold a full-bleed field without turning loud, and white text on them passes 4.5:1 (6.4, 7.5 and 9.8).</li>
    <li><b>Teal and jade is the calmest, but weakest on white.</b> Jade is 3.5:1, so white button text on it fails. It would need a darker action green.</li></ul></div>
   <div class="panel bad"><p class="cap">What colour does worst here</p>
    <ul class="bl"><li><b>Cobalt sits 10\u00b0 from an information blue.</b> It is the least differentiated palette in a field of blue software, and it collides with a status colour directly.</li>
    <li><b>Burgundy is nearly black on dark grounds.</b> It needs a heavy lift (1.9:1 raw), so the dark-mode identity is a different colour from the light one.</li>
    <li><b>Crimson, carmine and burgundy sit 13\u201320\u00b0 from the error red.</b> Section 5 is about that.</li></ul></div>
  </div>
</div></section>

<section id="status" class="chap"><div class="wrap">
  <p class="kick">Section 5</p><h2>Red and operational status</h2>
  <p class="lede2">In every product, red may already mean something is wrong: arrears in Cardinal Accord, payroll exceptions in Cardinal People, failed payments in Cardinal Connect, negative margins in Cardinal Trade, overdue activities in Cardinal Procurement. A brand red that also colours the normal actions would be read as an exception.</p>
  <h3 class="h2s" style="margin-top:2rem;border:0;padding:0">5a \u00b7 The status set, with icon and label</h3>
  {status_strip()}
  <p class="lede2" style="margin-top:.8rem">Meaning never rests on colour alone: each state has its own icon and its own word. The error red (#D92D20) is deliberately warmer and lighter than the brand crimson.</p>
  <h3 class="h2s" style="margin-top:2.6rem;border:0;padding:0">5b \u00b7 The same screen under two rules</h3>
  <p class="lede2">Left: the signature colour drives primary buttons, selected states and the chart. Right: the signature stays on identity surfaces and the product uses Midnight for actions. \u201cReview matched\u201d is an ordinary action; \u201cReverse payment\u201d is destructive. In the crimson column on the left they are two reds of nearly the same weight. In the cobalt column, \u201cReview matched\u201d looks like an information element.</p>
  {rules_compare()}
  <div class="panel" style="margin-top:1.4rem"><p class="cap">Rules I recommend, whichever palette is chosen</p>
   <ol class="num">
    <li>The signature colour is an identity colour, not an interface colour. Primary actions, selected states and chart highlights use Midnight.</li>
    <li>Status colours are a separate semantic set that the brand does not borrow. The error red is warmer and lighter than the brand crimson.</li>
    <li>Every status carries an icon and a word. Colour alone never carries meaning.</li>
    <li>Destructive actions are always labelled and always the error red. No brand colour appears on a destructive control.</li>
    <li>Inside a product, the brand colour appears only in the wordmark\u2019s pin and the app icon.</li>
   </ol>
   <p class="small" style="margin-top:.8rem">The same logic applies to every palette: jade sits 18\u00b0 from a success green and cobalt 10\u00b0 from an information blue. Only family 6 (jacaranda, 40\u00b0 from its nearest status colour) avoids the problem by hue. It does so at the cost of an unfamiliar enterprise colour.</p></div>
</div></section>

<section id="portfolio" class="chap"><div class="wrap">
  <p class="kick">Section 6</p><h2>One identity across the portfolio</h2>
  <p class="lede2">The CARDINAL wordmark and its pin never change. A product is named by its descriptor and recognised by its icon. People, Accord, Connect and Trade are shown as examples of how the system behaves; only Connect was named in the founder\u2019s four decisions.</p>
  <h3 class="h2s" style="margin-top:2rem;border:0;padding:0">6a \u00b7 Three descriptor treatments</h3>
  {plk_html}
  <p class="lede2" style="margin-top:1.2rem">I recommend C. Quiet capitals (A) are the most elegant at four products but grow long with names like Procurement, and the accent colour in B brings back the status collision. Sentence case in a readable weight scales to twenty names and keeps the eye on the unchanged wordmark.</p>
  <h3 class="h2s" style="margin-top:2.6rem;border:0;padding:0">6b \u00b7 Twenty product icons on one grid</h3>
  <div class="panel"><div class="g20">{mono20}</div></div>
  <p class="lede2" style="margin-top:.9rem">One tile, one stroke weight, one pin in the corner, Midnight ground. Differentiation is by glyph shape. These twenty glyphs are illustrative: they test whether the grid holds, and are not a plan. Names after the first eight are placeholders.</p>
  <p class="trt">With product accent colour, for comparison</p>
  <div class="panel"><div class="g20">{tinted8}</div></div>
  <h3 class="h2s" style="margin-top:2.6rem;border:0;padding:0">6c \u00b7 Twenty lockups, one master</h3>
  <div class="panel"><div class="l20">{list20}</div></div>
</div></section>

<section id="recommendation" class="chap"><div class="wrap">
  <p class="kick">Section 7</p><h2>Recommendation</h2>
  <div class="rec2">
   <div>
    <p class="cap">My recommendation for the founder\u2019s decision</p>
    <p style="font-size:1.2rem;line-height:1.55"><b>Wordmark and symbol:</b> Route 1, the Pin A. B\u2019s lettering with a bespoke open A that carries a hinge pin, used alone. The compact mark is that same A and pin. Below about 14 pixels the pin drops and the open A stands alone.</p>
    <p style="font-size:1.2rem;line-height:1.55"><b>Palette:</b> Midnight Navy #0B1628 with Crimson #B51232 (family 1; a slightly deeper refinement of the family\u2019s #BC1538, which gives 6.8:1 on white). Crimson is used as a point, not a field, and kept out of product interfaces.</p>
    <p style="font-size:1.2rem;line-height:1.55;margin-bottom:0"><b>Red:</b> it should accent, not lead. It is on the identity as a pin, on a campaign when a full field is wanted, and never as an interface colour.</p>
   </div>
   <div class="vis">{rec_word}<div style="background:{RP['pri']};padding:1.4rem 1.2rem;border-radius:12px">{rec_word_d}</div><div style="display:flex;gap:.8rem">{rec_icons}</div></div>
  </div>
  <div class="g2" style="margin-top:1.4rem">
   <div class="panel good"><p class="cap">Why</p><ul class="bl">
     <li>It uses what the founder already likes, B\u2019s lettering, and adds the one thing it lacked: a detail that can be owned.</li>
     <li>The detail carries a true meaning from the name (the hinge) and one place for colour.</li>
     <li>Wordmark and compact mark share one device, so there is no second idea to learn and nothing to keep in step across twenty products.</li>
     <li>Colour used as a point reads as confident and restrained, which matches the founder\u2019s 80% serious, 80% restrained, 90% timeless.</li></ul></div>
   <div class="panel bad"><p class="cap">Trade-offs</p><ul class="bl">
     <li>A type-only identity has no object to carry the brand on its own. It depends on consistent lettering and spacing.</li>
     <li>The pin vanishes at small sizes, so there are two versions of the wordmark.</li>
     <li>A hinge is a quiet idea. It has to be explained once, and does not announce Africa or the bird.</li>
     <li>Crimson is 13\u201320\u00b0 from error red. The rules in Section 5 are what keep it safe, and they must be kept.</li></ul></div>
  </div>
  <div class="panel" style="margin-top:1rem"><p class="cap">What would change my recommendation</p><ul class="bl">
     <li><b>If clearance blocks the A with a pin or the chevron</b> (a trademark search has not been done), I would move to Route 3, the dotted I, or to Route 2 without the pin.</li>
     <li><b>If the founder wants a symbol with more presence</b>, I would reopen the bird with R2 (faceted head) or the two summits (O1) rather than add a decorative symbol to the lettering.</li>
     <li><b>If Connect testing shows people confuse brand crimson with failure</b>, I would move to family 6 (Ink and Jacaranda) rather than add rules.</li>
     <li><b>If the pin proves invisible in real use</b>, I would choose Route 2 and move the point of colour elsewhere.</li></ul></div>

  <h3 class="h2s">Decisions requested from the founder</h3>
  <ol class="decide">
   <li><b>Which route to develop: Pin A, Open A or Dotted I?</b><span>I recommend the Pin A. Any of the three can go forward; the others are the fallbacks.</span></li>
   <li><b>Should red lead, accent or leave the identity?</b><span>I recommend accent. Leaving it is possible: family 6 is the red-free candidate.</span></li>
   <li><b>Which palette family should Round 3 work from: 1 (Midnight and Crimson) or 6 (Ink and Jacaranda)?</b><span>I recommend 1, with the rules in Section 5.</span></li>
   <li><b>May Strategy commission a trademark and domain search?</b><span>It has not been done, and the name sits near existing Cardinal brands (see Appendix).</span></li>
   <li><b>Is the procurement product Cardinal Procurement or KenTender by Cardinal?</b><span>Still open from Round 1. The portfolio examples here use neither beyond a placeholder label.</span></li>
  </ol>

  <h3 class="h2s">Remaining uncertainties</h3>
  <div class="panel"><ul class="bl">
   <li>No user testing, no trademark clearance and no domain search have been done.</li>
   <li>W1\u2013W3 use Sora\u2019s outlines with one hand-drawn letter, W4 is drawn entirely in code and W5 uses Hanken Grotesk. They are studies, not finished type: the A needs optical spacing and kerning proofing before any final.</li>
   <li>Scores are design judgement. Contrast ratios and hue distances are computed, and are screening measures, not a substitute for testing in real screens.</li>
   <li>The status colours and product icons are illustrative.</li>
  </ul></div>
</div></section>

<section id="appendix" class="chap"><div class="wrap">
  <p class="kick">Appendix</p><h2>Research notes and method</h2>
  <div class="g2">
   <div class="panel"><p class="cap">The name</p>
    <p style="margin:0">Merriam-Webster traces <i>cardinal</i> to Latin <i>cardinalis</i>, \u201cserving as a hinge\u201d, from <i>cardo</i>, \u201chinge\u201d. The sense moved from a physical pivot to the axis on which the heavens turn (hence the cardinal points) and to the cardinal virtues, so called because other virtues hinge on them. Etymonline notes that the deeper origin of <i>cardo</i> is uncertain.</p>
    <p class="small" style="margin:.7rem 0 0">Sources: <a href="https://www.merriam-webster.com/dictionary/Cardinal">Merriam-Webster</a> \u00b7 <a href="https://www.etymonline.com/word/cardinal">Etymonline</a> \u00b7 <a href="https://en.wikipedia.org/wiki/Cardinal_virtues">Cardinal virtues</a></p></div>
   <div class="panel"><p class="cap">Names already in use</p>
    <ul class="bl" style="margin:0"><li><b>Cardinal Health</b> (founded 1971 as a food distributor in Dublin, Ohio) uses a red, bird-like emblem with a sans-serif wordmark. Logo-history sources are design blogs; treat the description as indicative.</li>
    <li><b>CardinalCommerce</b> is a payment-authentication company that Visa agreed to acquire in December 2016. It is close to Cardinal Connect in the same field.</li>
    <li>Several sports teams use a red cardinal bird. This is general knowledge and was not searched.</li></ul>
    <p class="small" style="margin:.7rem 0 0">These are observations to brief a trademark search, not legal advice. Sources: <a href="https://www.ebsco.com/research-starters/consumer-health/cardinal-health-inc">EBSCO on Cardinal Health</a> \u00b7 <a href="https://investor.visa.com/news/news-details/2016/Visa-to-Acquire-CardinalCommerce-to-Secure-and-Accelerate-Digital-Commerce/default.aspx">Visa, December 2016</a></p></div>
   <div class="panel"><p class="cap">Logo practice used to set the tests</p>
    <p style="margin:0">Practitioner guidance (design blogs, not a formal standard) agrees on: test at real output sizes, test in one colour, test the mark alone and the full lockup, and keep a reduced version for the smallest uses. That is the basis of Section 1c and of the two versions of the wordmark. There is no agreed minimum size, so the 14 pixel threshold above is my observation from the renders here.</p></div>
   <div class="panel"><p class="cap">Method</p>
    <p style="margin:0">All shapes are drawn in code as filled outlines, so the wordmarks do not depend on installed fonts. W1\u2013W3 start from Sora Medium and W5 from Hanken Grotesk (both SIL Open Font Licence). Contrast uses the WCAG 2 relative-luminance formula. Hue distance is the shortest angle on the HSL colour wheel. \u0394E is CIE76 in Lab. Sample names, amounts and addresses are placeholders.</p></div>
  </div>
</div></section>
<footer class="foot2"><div class="wrap">Cardinal \u00b7 Corporate identity \u00b7 Round 2 \u00b7 {DATE} \u00b7 Internal. Studies for founder review; not approved.</div></footer>
'''
    nav = ''.join(f'<a href="#{i}">{n}</a>' for i, n in [('studies', '1 Studies'), ('reading', '2 Reading'), ('shortlist', '3 Shortlist'), ('colour', '4 Colour'), ('status', '5 Status'),
                                                       ('portfolio', '6 Portfolio'), ('recommendation', '7 Recommendation'), ('appendix', 'Appendix')])
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>Cardinal \u00b7 Corporate identity, Round 2</title><style>{FONTCSS}{CSS}</style></head><body>'
            f'<nav class="top"><div class="in"><b class="brandmark">Cardinal <i>identity, round 2</i></b>{nav}</div></nav>{body}</body></html>')

# ---------------------------------------------------------------- assets
def svgfile(inner, w, h, bg=None):
    r = f'<rect width="{f(w)}" height="{f(h)}" fill="{bg}"/>' if bg else ''
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}">{r}{inner}</svg>\n'

def export_assets(root):
    n = 0
    def w(path, text):
        nonlocal n; p = os.path.join(root, path); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(text); n += 1
    for wid in ['B', 'W1', 'W2', 'W3', 'W4', 'W5']:
        for tag, fg, acc in (('black', BLK, None), ('white', WHITE, None), ('midnight-crimson', RP['pri'], RP['sig'])):
            inner, ww, hh = WORDFN[wid](fg, acc); w(f'studies/wordmarks/{wid}-{tag}.svg', svgfile(inner, ww, hh))
    for sid in SYM_ORDER:
        fn = SYMS[sid][2]
        w(f'studies/symbols/{sid}-black.svg', svgfile(fn(BLK), 100, 100)); w(f'studies/symbols/{sid}-white.svg', svgfile(fn(WHITE), 100, 100, BLK))
    # recommended (provisional) identity
    for wid, nm in (('W2', 'pin-a'), ('W1', 'open-a')):
        for tag, fg, acc, bg in (('on-light', RP['pri'], RP['sig'], None), ('on-midnight', WHITE, RP['sig_dark'], RP['pri']), ('one-colour', BLK, BLK, None)):
            inner, ww, hh = WORDFN[wid](fg, acc); pad = hh * .3
            w(f'recommended/wordmark-{nm}-{tag}.svg', svgfile(f'<g transform="translate({f(pad)} {f(pad)})">{inner}</g>', ww + 2 * pad, hh + 2 * pad, bg))
    w('recommended/compact-mark-on-light.svg', svgfile(lam(RP['pri'], RP['sig']), 100, 100))
    w('recommended/compact-mark-on-midnight.svg', svgfile(lam(WHITE, RP['sig_dark']), 100, 100, RP['pri']))
    w('recommended/app-icon-midnight.svg', tile_svg(lambda fg: lam(fg, RP['sig_dark']), RP['pri'], WHITE).replace('<svg ', '<svg ', 1))
    w('recommended/app-icon-crimson.svg', tile_svg(lambda fg: lam(fg, WHITE), RP['sig'], WHITE))
    for i in range(20): w(f'portfolio/product-icon-{i+1:02d}-{NAMES20[i].lower().replace(" ", "-")}.svg', ptile(i, RP['pri'], WHITE, None, RP['sig_dark']))
    w('palettes.json', json.dumps({'recommended': RP, 'families': FAMS, 'status': STATUS, 'reds': [dict(name=n, hex=h) for n, h, _ in REDS]}, indent=2))
    return n

if __name__ == '__main__':
    n = export_assets(os.path.join(OUT, 'assets'))
    out = build()
    open(os.path.join(OUT, 'Cardinal_Corporate_Identity_Round_2_Review.html'), 'w').write(out)
    print(f'html {len(out)/1024:.0f} KB; {n} asset files')
