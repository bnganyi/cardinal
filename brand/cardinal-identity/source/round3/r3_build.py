"""Round 3 build: python3 r3_build.py <outdir>  ->  review html + artwork svgs"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from r3_fam import *

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'out')
BASE = os.path.join(HERE, '..', 'build')
CSS = open(os.path.join(BASE, 'doc.css')).read() + open(os.path.join(HERE, 'r3.css')).read()
FONTCSS = open(os.path.join(BASE, 'fonts.css')).read()
JS = '''<script>function fitAll(){document.querySelectorAll('.fitbox').forEach(function(b){var w=+b.dataset.w,s=Math.min(b.clientWidth/w,+b.dataset.max||9),i=b.firstElementChild;i.style.transform='scale('+s+')';b.style.height=(i.offsetHeight*s)+'px'})}
addEventListener('load',fitAll);addEventListener('resize',fitAll);if(document.fonts)document.fonts.ready.then(fitAll)</script>'''

def sec(id, kick, title, lede='', body=''):
    return f'<section id="{id}" class="chap"><div class="wrap"><p class="kick">{kick}</p><h2>{title}</h2>{"<p class=lede2>"+lede+"</p>" if lede else ""}{body}</div></section>'
def cell(lab, inner, note=''):
    return f'<div class="cellx"><p class="lab">{lab}</p>{inner}{"<p class=n>"+note+"</p>" if note else ""}</div>'
def h4(t): return f'<h4 style="margin:30px 0 10px">{t}</h4>'

def build():
    hero_l = wordmark_svg('a1', w=560); hero_d = wordmark_svg('a1', fg='#fff', acc=DK, w=560)
    cover = f'''<header class="cover"><div class="wrap"><p class="kick">Cardinal corporate identity \u00b7 Round 3 \u00b7 16 December 2026</p>
<h1>Route 2, developed.</h1>
<p class="cover-sub">The open A, refined, with its accent, its family and its applications.</p>
<p class="cover-note">Studies and proofs for founder review, not final artwork and not a rollout. Route 2, the palette (Midnight Navy and Crimson) and the website without red are treated as settled. The full website and the application design system have not started. Names, people, amounts and addresses in the mockups are placeholders.</p>
<div class="gx c2" style="margin-top:2.2rem"><div class="stage" style="padding:46px">{hero_l}</div><div class="stage mid" style="padding:46px">{hero_d}</div></div></div></header>'''
    summary = f'''<section class="chap" id="answer"><div class="wrap"><p class="kick">The short answer</p><h2>What I recommend</h2>
<div class="gx c2"><div class="panel"><p class="cap">Recommended</p><ul class="bl">
<li><b>Letter treatment:</b> the first A in Crimson, everything else Midnight (A1). It keeps CARDINAL one word, gives the A the leading role, and prints without any trapping.</li>
<li><b>Compact A:</b> the wordmark\u2019s A, unchanged. Midnight tile with a white A as the app icon and default favicon; a crimson A on white as the light avatar.</li>
<li><b>Descriptors:</b> Sora Light capitals as in 23a, in five deep product colours: People teal, Accord plum, Connect indigo, Trade olive, Procurement moss.</li>
<li><b>Icons:</b> one tile, one 56-unit safe zone, flat ends and 90\u00b0 or 45\u00b0 angles, a distinct silhouette each. Colour belongs to a domain, shape to a product, so twenty products need five hues.</li>
<li><b>Website and product screens:</b> white, mist and Midnight with Midnight actions. Crimson appears only as the A in the wordmark.</li></ul></div>
<div class="panel"><p class="cap">Exceptions and open points</p><ul class="bl">
<li><b>Two reproduction exceptions:</b> a heavier \u201csmall cut\u201d of the A for the 16 px favicon only, and Sora Regular for the descriptor when the wordmark cap height is under 12 px.</li>
<li><b>Dense operational screens:</b> I show the one-colour wordmark in the Connect header so the only crimson near a \u201cFailed\u201d row is not a brand letter. This needs the founder\u2019s agreement (decision 3).</li>
<li><b>Weakest point:</b> People and Connect sit 26\u00b0 and 32\u00b0 from the information blue. See section 4.</li>
<li><b>Fallback:</b> if the crimson A feels too loud beside a coloured descriptor, the subtle tip (C3) or the one-colour wordmark with colour only in the descriptor.</li>
<li><b>Not done:</b> trademark and domain search, user testing, press proofs. See section 5.</li></ul></div></div></div></section>'''

    apps = sec('apps', 'Section 1', 'Cardinal as a working company',
        'Eight finished applications built from one proposed identity. Everything is drawn in code from the same artwork, with no stock imagery.',
        h4('1 \u00b7 Corporate homepage, desktop and mobile') +
        f'<div class="gx hm" style="grid-template-columns:minmax(0,1fr) 390px;align-items:start">{fit(home_desktop(), 1280)}{phonefit(home_mobile())}</div>'
        '<p class="small">No red panel, banner or button. Midnight carries every action; the crimson A in the wordmark is the only red on the page. Navigation is deliberately short. Product lines are category labels for Strategy to confirm, not capability claims.</p>' +
        h4('2 \u00b7 Business card, front and back') + business_card() +
        '<p class="small">Front: the full wordmark alone, reversed on Midnight with the lifted crimson A. Back: details with a blind-embossed corporate A and the wordmark; the compact A is not repeated above the name.</p>' +
        '<div class="gx c3" style="margin-top:28px;align-items:start"><div>' + h4('3 \u00b7 Proposal cover') + proposal_cover() + '</div><div>' + h4('8 \u00b7 Email signature') + f'<div class="stage gry" style="align-items:start">{email_signature()}</div><p class="small">Delivered as a 2\u00d7 PNG with alt text, in Arial for the text, because mail clients do not render SVG or web fonts.</p></div><div>' + h4('7 \u00b7 Phone home screen') + phonefit(phone_home()) + '</div></div>' +
        h4('4 \u00b7 Reception wall lettering') + f'<div class="stage" style="padding:0;overflow:hidden">{reception()}</div><p class="small">Dimensional letters in brushed steel with a lacquered crimson A, on a Midnight wall. A fabricator would take the outline drawings (artwork folder) at the sizes above.</p>' +
        h4('5 \u00b7 Conference backdrop and lectern') + conference() +
        h4('6 \u00b7 Laptop with a Cardinal application') + laptop() +
        '<p class="small">Cardinal Connect, reconciliation screen. The product colour (indigo) appears in the descriptor and the product icon only.</p>')

    wm = sec('wordmark', 'Section 2', 'The wordmark and the A',
        'Route 2 kept both crossbar-free As and the restraint of B. No pin, dot or extra emblem. Construction notes follow the finished work.',
        h4('2a \u00b7 Refining the A') + fig_ladder() +
        '<p class="small">Four small steps from the Route 2 artwork. Width, leg weight and apex are each changed once and the result kept only if it improved the A at small size and beside Sora\u2019s own letters. Alignment: feet sit on the baseline and the flat apex on the cap line, so no overshoot is needed.</p>' +
        h4('2b \u00b7 Spacing: CA, AR, NA, AL and the I\u2013N rhythm') + fig_spacing() +
        h4('2c \u00b7 Where the crimson goes') + fig_accent() +
        '<div class="panel" style="margin-top:14px"><p class="cap">Recommendation: A1, the first A</p><ul class="bl"><li><b>One word.</b> The crimson letter is the same height and weight as its neighbours; the squint test shows a single block with one warm note, not two words. The I and both As each split the word more.</li>'
        '<li><b>Leadership.</b> It is the A the founder reads as first letter and ambition, and it is the first accent the eye meets, left to right.</li>'
        '<li><b>Reproduction.</b> A whole letter in one colour needs no trapping and survives embroidery, foil and engraving. The tip and the half-leg need two colours inside one letter.</li>'
        '<li><b>Fallback.</b> C3 (the tip) is the quietest signature. Choose it if the founder finds a full crimson letter too loud. The one-colour wordmark is always permitted.</li></ul></div>' +
        h4('2d \u00b7 Reversed on Midnight') + fig_reversed() +
        '<p class="small">Crimson on Midnight is 2.7:1 and the A loses definition. The reversed wordmark uses a lifted crimson of 3:1 for the wordmark and 4.5:1 below 20 px. It reads as the same red; it is not a second colour.</p>' +
        h4('2e \u00b7 Light, reversed, one colour and print') + fig_print() +
        h4('2f \u00b7 The compact A, at 64, 32, 24 and 16 px') + fig_compact() +
        h4('2g \u00b7 Minimum size and clear space') + fig_clear() +
        h4('2h \u00b7 The corporate A beside the Accord icon') + fig_accord_pair())

    rules = '''<div class="panel" style="margin-top:14px"><p class="cap">Rules, replacing Round 2 rule 5</p><ol class="num">
<li>Crimson is an identity colour, not an interface colour. Actions, selection and chart emphasis use Midnight.</li>
<li>Status colours are a separate set that no brand or product colour borrows or imitates.</li>
<li>Every status carries an icon and a word. Colour alone never carries meaning.</li>
<li>Destructive actions are labelled and always error red. No brand or product colour appears on a destructive control.</li>
<li><b>Identity placements.</b> Brand and product colour may appear in: the wordmark\u2019s accent A, the product descriptor, the app icon, the product switcher, the sign-in identity, the header rule, website product cards and document covers. Never in buttons, status, data or charts. A brand accent must not imply transaction status, urgency or permission to act.</li></ol></div>'''
    rows = ''.join(f'<tr><td>{a}</td><td><span class="swatch" style="background:{fg}"></span>{fg}</td><td><span class="swatch" style="background:{bg}"></span>{bg}</td><td>{r:.1f}:1</td></tr>' for a, fg, bg, r in control_contrast())
    colour = sec('colour', 'Section 3', 'Colour in use',
        'The red website treatment is removed. The homepage in section 1 is white, mist and Midnight. In products, Midnight acts and status speaks.',
        h4('3a \u00b7 Review matched, Failed and Reverse payment together') +
        f'<div class="gx c2">{three_together()}{three_together(True)}</div>' +
        h4('3b \u00b7 The Connect screen') + f'<div class="stage gry" style="padding:18px">{fit(connect_app(1120), 1120)}</div>' + rules +
        h4('3c \u00b7 Contrast of the controls') + f'<div class="cellx"><table class="tbl3"><tr><th>Pair</th><th>Text</th><th>Ground</th><th>Contrast</th></tr>{rows}</table></div>')

    fam = sec('family', 'Section 4', 'The product family',
        'One unchanged master wordmark. Each product adds a coloured descriptor, a coloured icon and a shared set of placements. Procurement is proofed as CARDINAL PROCUREMENT.',
        h4('4a \u00b7 Five lockups, light and dark') + fig_lockups() +
        '<p class="small">Descriptor: Sora Light capitals, 0.2 em tracking, 60% of the wordmark\u2019s cap height, a hairline at 28% opacity, a gap of 0.62 cap heights. The Round 2 treatment 23a with the colour added and nothing else changed.</p>' +
        h4('4b \u00b7 Product colours') + fig_colours() +
        h4('4c \u00b7 The accent A against a coloured descriptor') + fig_balance() +
        '<p class="small">They are far apart (the A is at the left, the descriptor at the right) and the A is a single letter, so they do not fight at normal sizes. The neutral wordmark is calmest but gives up the signature. I keep A1 and use the one-colour wordmark only where status colours share the screen.</p>' +
        h4('4d \u00b7 One product across its placements: Accord') + fig_accord_continuity() +
        h4('4e \u00b7 Four installed apps beside the corporate A') + fig_apps() +
        h4('4f \u00b7 Growing to twenty') + fig_growth() +
        h4('4g \u00b7 Sora Light at actual size') + fig_light())

    checks = [
        ('Spacing measured', 'Depth-limited area gap for all seven pairs; Round 2 A-pairs were 10\u201315% looser than I\u2013N.', 'Done'),
        ('Compact sizes', 'A and Accord icon rendered natively at 64, 32, 24, 16 px (and 29, 40, 60) and inspected at 100%.', 'Done'),
        ('Contrast', 'WCAG 2 ratios for product colours on white, mist and lifted on Midnight; controls and pills in light and dark.', 'Done'),
        ('Status separation', 'Hue distance of the five product colours to the four status colours; People and Connect are the closest at 26\u00b0 and 32\u00b0.', 'Done, with a flagged margin'),
        ('Shape alone', 'Silhouette overlap for the five products, the corporate A and all twenty glyphs.', 'Done (crude measure)'),
        ('Print', 'One colour, reversed, on stock, at 20 mm; closest letter approach against registration tolerance.', 'Done on screen only'),
        ('Responsive', 'This document at 390, 820 and 1440 px.', 'Done'),
        ('Confidentiality', 'Text scanned for strategy-document material; none present.', 'Done'),
        ('Rebuild', 'Source rebuilt from a clean copy.', 'Done'),
        ('Trademark, domain, social', 'Not done. Strategy owns it. See appendix for visual similarities I noticed.', 'Not done'),
        ('User testing, device testing, press proof, colour-vision simulation', 'Not done.', 'Not done'),
    ]
    ct = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td class="{"ok" if c.startswith("Done") else "no"}">{c}</td></tr>' for a, b, c in checks)
    decisions = '''<ol class="decide"><li><b>Approve the first A in Crimson (A1) as the master wordmark?</b><span>Fallbacks: the subtle tip (C3), or the one-colour wordmark.</span></li>
<li><b>Approve the five product colours?</b><span>Teal, plum, indigo, olive, moss. If People and Connect feel too close to information blue, I would move them.</span></li>
<li><b>May operational screens use the one-colour wordmark?</b><span>It is already an approved reproduction. It keeps brand crimson away from \u201cFailed\u201d rows.</span></li>
<li><b>Compact A: Midnight tile with white A as the app icon, crimson A on white as the light avatar?</b><span>Both are shown in 2f.</span></li>
<li><b>Accept the two small-size exceptions?</b><span>Heavier A at 16 px; Regular descriptor under 12 px wordmark height.</span></li>
<li><b>Procurement name.</b><span>Proofs use CARDINAL PROCUREMENT. The design reads equally well with KENTENDER; brand value is for Strategy to assess.</span></li></ol>'''
    close = sec('checks', 'Section 5', 'Checks, decisions and what is still open', '',
        f'<div class="cellx"><table class="tbl3"><tr><th>Check</th><th>What I did</th><th>Status</th></tr>{ct}</table></div>' + h4('Decisions for the founder') + decisions +
        '''<h4 style="margin:30px 0 10px">Remaining uncertainties</h4><div class="panel"><ul class="bl">
<li>The wordmark is Sora Medium outlines with one drawn letter. The A needs optical proofing on a real press and screen before it is final.</li>
<li>Scores, squint tests and the \u201cone word\u201d reading are my judgement. They have not been tested with people.</li>
<li>Product colours and glyphs for People, Accord, Connect, Trade and Procurement are proposals. Every other product name and glyph is illustrative.</li>
<li>Mockups are identity proofs. No website or application has been built.</li></ul></div>''')
    appendix = '''<section id="appendix" class="chap"><div class="wrap"><p class="kick">Appendix</p><h2>Visual similarities to flag</h2><div class="panel"><ul class="bl">
<li><b>Cardinal Insurance Management Systems.</b> A South African insurance-software company that directory listings call \u201cCardinal\u201d (they give 1998 or 2000 as its start). Same name, software, same continent. I could not see its logo. <a href="https://village.do/company/cardinal-insurance-management-systems">village.do</a> \u00b7 <a href="https://directory.africa-business.com/business/caec17700c/Cardinal-Insurance-Management-Systems">Africa Business Directory</a></li>
<li><b>Adobe.</b> Its logo is a white stylised A on a red tile (<a href="https://blog.adobe.com/en/publish/2020/05/28/evolving-our-brand-identity-uk">Adobe</a>). A crimson A on a white tile, as in the light avatar, sits closer to it than the Midnight tile with a white A. That is why the Midnight tile is the default.</li>
<li><b>Cardinal Health and CardinalCommerce</b> (from Round 2): a red, bird-like emblem, and a payments company close to Cardinal Connect.</li>
<li>Crossbar-free A marks (\u039b) are common. The wordmark protects it with the full letters; the compact A alone is the weakest to defend.</li></ul>
<p class="small" style="margin:.8rem 0 0">Not legal advice. Searches were on the open web only and no register was consulted.</p></div></div></section>'''
    nav = ''.join(f'<a href="#{i}">{t}</a>' for i, t in (('answer', 'Answer'), ('apps', 'Applications'), ('wordmark', 'Wordmark'), ('colour', 'Colour'), ('family', 'Family'), ('checks', 'Checks'), ('appendix', 'Appendix')))
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cardinal corporate identity, Round 3</title>'
            f'<style>{FONTCSS}{CSS}</style></head><body><div class="top"><div class="in"><span class="brandmark">Cardinal <i>Round 3</i></span>{nav}</div></div>{cover}{summary}{apps}{wm}{colour}{fam}{close}{appendix}{JS}</body></html>')

# ============================================================ artwork export
def export():
    A = os.path.join(OUT, 'artwork'); n = 0
    for sub in ('wordmark', 'compact-a', 'app-icons', 'lockups', 'family-20'): os.makedirs(os.path.join(A, sub), exist_ok=True)
    def w(p, s):
        nonlocal n; open(os.path.join(A, p), 'w').write(s); n += 1
    for t, nm in (('mono', 'mono'), ('a1', 'crimson-first-a'), ('a2', 'crimson-second-a'), ('tip1', 'crimson-tip')):
        w(f'wordmark/cardinal-{nm}-light.svg', wordmark_svg(t, pad=0)); w(f'wordmark/cardinal-{nm}-reversed.svg', wordmark_svg(t, fg='#FFFFFF', acc=DK, pad=0))
    w('wordmark/cardinal-one-colour-black.svg', wordmark_svg('mono', fg='#000000')); w('wordmark/cardinal-one-colour-white.svg', wordmark_svg('mono', fg='#FFFFFF'))
    w('compact-a/cardinal-a-midnight-white.svg', corp_icon(512)); w('compact-a/cardinal-a-white-crimson.svg', tile(corp_a_svg(CRIM, CRIM, 'full'), '#fff', 512)); w('compact-a/cardinal-a-midnight-crimson.svg', tile(corp_a_svg(DK, DK, 'full'), MID, 512))
    w('compact-a/cardinal-a-bare-midnight.svg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{corp_a_svg(MID)}</svg>')
    w('compact-a/cardinal-a-favicon-16-small-cut.svg', tile(small_a_svg('#fff'), MID, 64))
    for k, l, cat, c in PRODUCTS:
        w(f'app-icons/cardinal-{k}-icon.svg', product_icon(KEYGI[k], 512))
        w(f'lockups/cardinal-{k}-light.svg', lockup_svg(k, h=None)[0]); w(f'lockups/cardinal-{k}-reversed.svg', lk(k, dark=True, h=None))
        w(f'lockups/cardinal-{k}-neutral-light.svg', lockup_svg(k, wm_neutral=True)[0])
    for i, (nm, fn, key) in enumerate(GLYPHS):
        w(f'family-20/{i+1:02d}-{nm.lower()}.svg', tile(glyph_svg(fn(), '#FFFFFF'), PCOL[DOMAIN[nm]], 512, title=nm))
    pal = dict(midnight=MID, crimson=CRIM, crimson_on_midnight=DK, mist=MIST, products={k: dict(colour=PCOL[k], on_midnight=pcol_dark(k)) for k, *_ in PRODUCTS}, status={k: v['c'] for k, v in STATUS.items()})
    open(os.path.join(A, 'palette.json'), 'w').write(json.dumps(pal, indent=2)); n += 1
    return n

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    out = build(); open(os.path.join(OUT, 'Cardinal_Corporate_Identity_Round_3_Review.html'), 'w').write(out)
    print(f'html {len(out)/1024:.0f} KB; {export()} artwork files')
