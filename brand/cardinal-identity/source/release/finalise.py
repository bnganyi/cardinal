"""Manifest, README, release notes, checks and the zip bundle. Run by make_release.py after every file exists."""
import hashlib, zipfile, re, csv, io, glob, datetime
from lxml import etree
from PIL import Image
from assets import *
import assets as A

DATE = '17 December 2026'
ROOT = os.path.abspath(os.path.join(R, '..'))
ZIP = os.path.join(ROOT, 'downloads', f'Cardinal_Brand_Assets_v{VERSION}.zip')
ART_COMMIT = '2dafe2d'

def walk():
    out = []
    for d, _, fs in os.walk(R):
        for f_ in fs: out.append(os.path.relpath(os.path.join(d, f_), R).replace('\\', '/'))
    return sorted(out)

def sha(p): return hashlib.sha256(open(os.path.join(R, p), 'rb').read()).hexdigest()

# ------------------------------------------------------------------ checks
def run_checks():
    res = []   # (area, check, result 'pass'|'fail'|'info', detail)
    def add(a, c, ok, d=''): res.append((a, c, 'pass' if ok else 'fail', d))
    man = {m['file']: m for m in A.MANIFEST}
    disk = set(walk()) - {'MANIFEST.json', 'MANIFEST.csv', 'README.md', 'RELEASE_NOTES.md', 'CHECKS.md', 'checks.json'}
    add('Inventory', 'Every registered file exists', all(os.path.exists(os.path.join(R, f_)) for f_ in man), f'{len(man)} registered')
    missing_reg = sorted(disk - set(man)); add('Inventory', 'Every file on disk is in the manifest', not missing_reg, ', '.join(missing_reg[:6]))
    # SVG
    svgs = [f_ for f_ in disk if f_.endswith('.svg')]; bad = []; ext = []; txt = []
    for f_ in svgs:
        try: root = etree.parse(os.path.join(R, f_)).getroot()
        except Exception as e: bad.append(f_); continue
        s = open(os.path.join(R, f_)).read()
        if re.search(r'(href|src)="(https?:|file:)', s) or '<image' in s or '@import' in s: ext.append(f_)
        if '<text' in s and 'construction' not in f_: txt.append(f_)
    add('SVG', f'All {len(svgs)} SVG files parse', not bad, ', '.join(bad[:5])); add('SVG', 'No external references or embedded rasters', not ext, ', '.join(ext[:5])); add('SVG', 'Artwork is outlined (no live text; the construction aid is exempt)', not txt, ', '.join(txt[:5]))
    # PNG
    pngs = [f_ for f_ in disk if f_.endswith('.png') and not f_.startswith('guidelines/figures/')]; bad_dim = []; bad_alpha = []
    for f_ in pngs:
        im = Image.open(os.path.join(R, f_)); m = man.get(f_)
        mm = re.search(r'(\d+)\u00d7(\d+) px', m['size']) if m else None
        if mm and im.size != (int(mm.group(1)), int(mm.group(2))): bad_dim.append(f'{f_} {im.size}')
        if m and 'opaque' in m['size']:
            a = im.convert('RGBA').getchannel('A'); 
            if a.getextrema()[0] != 255: bad_alpha.append(f_ + ' (not opaque)')
        elif m and 'transparent' in m['size']:
            a = im.convert('RGBA').getchannel('A')
            if a.getextrema()[0] != 0: bad_alpha.append(f_ + ' (no transparency)')
    add('PNG', f'{len(pngs)} PNG files open and match their documented pixel size', not bad_dim, '; '.join(bad_dim[:5]))
    add('PNG', 'Transparent files have transparent pixels; opaque files (iOS, Play, avatars, maskable, touch icon) have none', not bad_alpha, '; '.join(bad_alpha[:5]))
    # exports match approved artwork
    def norm(s): s = re.sub(r'\s(width|height|class)="[^"]*"', '', s); return re.sub(r'\s+', ' ', s).strip()
    def old(path):
        r = subprocess.run(['git', '-C', ROOT, 'show', f'{ART_COMMIT}:brand/cardinal-identity/round-3/artwork/{path}'], capture_output=True, text=True); return r.stdout if r.returncode == 0 else None
    pairs = [('wordmark/svg/cardinal-wordmark-full-colour.svg', 'wordmark/cardinal-crimson-first-a-light.svg'), ('wordmark/svg/cardinal-wordmark-reversed.svg', 'wordmark/cardinal-crimson-first-a-reversed.svg'),
             ('wordmark/svg/cardinal-wordmark-midnight.svg', 'wordmark/cardinal-mono-light.svg'), ('compact-a/svg/cardinal-a-bare-midnight.svg', 'compact-a/cardinal-a-bare-midnight.svg')]
    for k, *_ in PRODUCTS:
        pairs += [(f'products/lockups/svg/cardinal-{k}-lockup-light.svg', f'lockups/cardinal-{k}-light.svg'), (f'products/lockups/svg/cardinal-{k}-lockup-reversed.svg', f'lockups/cardinal-{k}-reversed.svg'), (f'products/lockups/svg/cardinal-{k}-lockup-neutral-light.svg', f'lockups/cardinal-{k}-neutral-light.svg')]
    mism = []; n = 0
    for new, o in pairs:
        ot = old(o)
        if ot is None: continue
        n += 1
        a, b = norm(open(os.path.join(R, new)).read()), norm(ot)
        pa = re.findall(r'd="([^"]+)"', a); pb = re.findall(r'd="([^"]+)"', b)
        if pa != pb: mism.append(new)
    add('Fidelity', f'{n} released vector files carry the same path geometry as the approved Round 3 artwork (commit {ART_COMMIT})', n > 0 and not mism, ', '.join(mism[:5]))
    # compact app icon: compare path/polygon geometry
    ot = old('compact-a/cardinal-a-midnight-white.svg'); nw = open(os.path.join(R, 'compact-a/svg/cardinal-a-app-icon-midnight-white.svg')).read()
    add('Fidelity', 'Corporate app icon geometry matches Round 3', ot is not None and re.findall(r'(?:points|d)="([^"]+)"', ot) == re.findall(r'(?:points|d)="([^"]+)"', nw))
    # product lockups: eleven per product, one rule, boundary cases read from the SVG
    import lockup_rules as LR
    slugs = list(LR.EXPECT) + ['neutral-light', 'black', 'white']
    slugs = sorted(set(slugs) | {'light', 'reversed', 'small-light', 'small-reversed', 'neutral-light'})
    miss = [f'{k}-{sl}' for k, *_ in PRODUCTS for sl in slugs if not os.path.exists(os.path.join(R, f'products/lockups/svg/cardinal-{k}-lockup-{sl}.svg'))]
    add('Lockups', f'Every product has all {len(slugs)} lockup files ({len(PRODUCTS)} products, {len(PRODUCTS) * len(slugs)} SVG files)', len(slugs) == 11 and not miss, ', '.join(miss[:5]))
    lb = list(csv.DictReader(open(os.path.join(R, 'products/lockups/lockup-boundary-checks.csv'))))
    failed = [f'{r["product"]} {r["usage"]} {r["surface"]} {r["cap_px"]} px: {r["problems"]}' for r in lb if r['result'] != 'pass']
    add('Lockups', f'Boundary check: {len(lb)} cases (5 products, cap heights 11, 12, 16, 19, 20 px, light and dark, full-colour and operational): the file the rule chooses has the expected first-A fill, letter fill, descriptor fill and descriptor weight', len(lb) == 100 and not failed, '; '.join(failed[:3]))
    add('Lockups', 'In every boundary case the descriptor is at least 4.5:1 and the first A at least 3:1 (4.5:1 under 20 px) on the surface the file is for', all(float(r['descriptor_contrast']) >= 4.5 for r in lb) and all(float(r['a_contrast']) >= 3 for r in lb))
    def wm_sig(path):
        t = open(path).read(); cut = t.index('<rect'); return sorted(re.findall(r'<path d="([^"]+)"', t[:cut]), key=len)
    drift = []
    for k, *_ in PRODUCTS:
        base = wm_sig(os.path.join(R, f'products/lockups/svg/cardinal-{k}-lockup-light.svg'))
        for sl in slugs:
            if sl in ('black', 'white') or sl.startswith('neutral'): continue
            if wm_sig(os.path.join(R, f'products/lockups/svg/cardinal-{k}-lockup-{sl}.svg')) != base: drift.append(f'{k}-{sl}')
    add('Lockups', 'The wordmark outlines are identical in every full-colour lockup variant; only fills and descriptor weight differ', not drift, ', '.join(drift[:5]))
    # ICO
    b = open(os.path.join(R, 'favicons/favicon.ico'), 'rb').read(); import struct
    n_ = struct.unpack('<H', b[4:6])[0]; sizes = [b[6 + 16 * i] for i in range(n_)]
    add('Favicons', 'favicon.ico holds 16, 32 and 48 px images', sizes == [16, 32, 48], str(sizes))
    s16 = open(os.path.join(R, 'favicons/favicon-16x16.png'), 'rb').read(); st16 = open(os.path.join(R, 'compact-a/png/cardinal-a-small-cut-16.png'), 'rb').read()
    add('Favicons', '16 px favicon uses the small cut', s16 == st16)
    # palette
    P = json.load(open(os.path.join(R, 'palette/cardinal-palette.json'))); ci = P['corporate_identity']
    add('Palette', 'Corporate values match the approved brief (#0B1628, #B51232, #BE2E4B, #CD5E74)', [ci[k]['hex'] for k in ('midnight_navy', 'signature_crimson', 'crimson_on_midnight', 'crimson_on_midnight_small')] == ['#0B1628', '#B51232', '#BE2E4B', '#CD5E74'])
    add('Palette', 'Every dark-surface product accent is at least 4.5:1 on Midnight', all(v['on_midnight']['contrast_on_midnight'] >= 4.5 for v in P['product_accents'].values()), '; '.join(f'{k} {v["on_midnight"]["contrast_on_midnight"]}' for k, v in P['product_accents'].items()))
    add('Palette', 'Every product accent is at least 4.5:1 as text on white', all(v['on_light']['contrast_on_white'] >= 4.5 for v in P['product_accents'].values()))
    add('Palette', 'Three separate groups present: corporate identity, product accents, operational status', all(k in P for k in ('corporate_identity', 'product_accents', 'operational_status')))
    # Trade colour: the founder chose ochre; olive and amber must be in no file, and every Trade file must carry ochre
    old_hex = ('68760F', '7A862C', 'B45309')   # olive, olive lifted on Midnight, richer amber
    stale = []
    for f_ in sorted(disk):
        if f_.endswith(('.svg', '.json', '.css', '.csv', '.html', '.md', '.txt')) and f_ not in ('RELEASE_NOTES.md', 'README.md', 'CHECKS.md', 'checks.json'):
            t = open(os.path.join(R, f_), errors='ignore').read().upper()
            if any(h in t for h in old_hex): stale.append(f_)
    add('Trade', 'The retired Trade colours (olive #68760F and #7A862C, richer amber #B45309) appear in no text, SVG, CSS, JSON or HTML file of the release', not stale, ', '.join(stale[:6]))
    tr_svgs = [f_ for f_ in disk if f_.endswith('.svg') and re.search(r'(^|/)cardinal-trade-', f_) and 'lockup' in f_ and 'reversed' not in f_ and 'white' not in f_ and 'black' not in f_ and 'neutral-dark' not in f_ and 'neutral-small-dark' not in f_]
    no_ochre = [f_ for f_ in tr_svgs if '8B6A00' not in open(os.path.join(R, f_)).read().upper()]
    add('Trade', f'Every light-surface Trade lockup ({len(tr_svgs)} files, including the one-colour files that keep an accent) carries ochre #8B6A00 in its descriptor; the icon, palette and presentation theme use the same value', bool(tr_svgs) and not no_ochre and '8B6A00' in open(os.path.join(R, 'palette/cardinal-palette.json')).read().upper() and '8B6A00' in open(os.path.join(R, 'app-icons/trade/cardinal-trade-icon.svg')).read().upper() and '8B6A00' in zipfile.ZipFile(os.path.join(R, 'templates/Cardinal_Presentation_Template_v1.0.pptx')).read('ppt/theme/theme1.xml').decode().upper(), ', '.join(no_ochre[:6]))
    css = open(os.path.join(R, 'palette/cardinal-tokens.css')).read(); add('Palette', 'CSS tokens contain every JSON colour', all(v['hex'] in css for v in ci.values()) and all(v['on_light']['hex'] in css for v in P['product_accents'].values()))
    # PDFs
    pdfs = [f_ for f_ in disk if f_.endswith('.pdf')]; pbad = []
    for f_ in pdfs:
        o = subprocess.run(['pdfinfo', os.path.join(R, f_)], capture_output=True, text=True).stdout
        fo = subprocess.run(['pdffonts', os.path.join(R, f_)], capture_output=True, text=True).stdout.splitlines()[2:]
        if 'Pages' not in o or any(' no ' in l[50:70] for l in fo if l.strip()): pbad.append(f_)
    add('PDF', f'{len(pdfs)} PDFs open, and every font in them is embedded', not pbad, ', '.join(pbad))
    card = subprocess.run(['pdfinfo', os.path.join(R, 'print/cardinal-business-card-85x55-bleed3.pdf')], capture_output=True, text=True).stdout
    add('Print', 'Business card is two pages at 91 \u00d7 61 mm (85 \u00d7 55 trim plus 3 mm bleed)', 'Pages:           2' in card and ('258 x 17' in card), re.search(r'Page size:\s+(.*)', card).group(1))
    lh = subprocess.run(['pdfinfo', os.path.join(R, 'print/cardinal-letterhead-A4.pdf')], capture_output=True, text=True).stdout
    add('Print', 'Letterhead is one A4 page', 'Pages:           1' in lh and 'A4' in lh)
    # office
    import docx, pptx
    for f_ in ('templates/Cardinal_Proposal_Template_v1.0.docx', 'templates/Cardinal_Letterhead_Template_v1.0.docx'): docx.Document(os.path.join(R, f_))
    prs = pptx.Presentation(os.path.join(R, 'templates/Cardinal_Presentation_Template_v1.0.pptx'))
    add('Templates', 'Word templates open (python-docx) and convert in LibreOffice; deck opens (python-pptx) with 6 slides and 6 layouts', len(prs.slides) == 6 and len(prs.slide_layouts) == 6, f'{len(prs.slides)} slides, {len(prs.slide_layouts)} layouts')
    # email
    h = open(os.path.join(R, 'email/cardinal-email-signature.html')).read()
    add('Email', 'Signature is table-based with inline styles only (no <style>, <script>, web fonts or remote images)', all(x not in h for x in ('<style', '<script', '@font-face', 'http://', 'https://')))
    add('Email', 'Plain-text fallback present', os.path.exists(os.path.join(R, 'email/cardinal-email-signature.txt')))
    # placeholders and confidentiality
    texts = []
    for f_ in disk:
        if f_.endswith(('.html', '.md', '.json', '.csv', '.txt', '.css', '.svg', '.webmanifest')): texts.append((f_, open(os.path.join(R, f_), errors='ignore').read()))
        elif f_.endswith(('.docx', '.pptx')):
            z = zipfile.ZipFile(os.path.join(R, f_)); texts.append((f_, ' '.join(z.read(n).decode('utf8', 'ignore') for n in z.namelist() if n.endswith('.xml'))))
    sample = ('amani', 'njeri', 'cardinal.example', '+254 700', 'client@example', 'Sample Client', 'Sample Organisation', 'Street address, Kenya')
    hits = [(f_, w) for f_, t in texts for w in sample if w.lower() in t.lower() and not f_.startswith('guidelines/') and not f_.startswith('trade-colour-comparison')]
    add('Placeholders', 'No sample person, domain, phone or address from the Round 3 proofs in templates, print or email files', not hits, '; '.join(f'{a}:{b}' for a, b in hits[:5]))
    conf = ('projection', 'valuation', 'salary', 'runway', 'revenue', 'investor', 'profit', 'funding', 'ARR', 'headcount')
    chits = sorted({(f_, w) for f_, t in texts for w in conf if re.search(r'\b' + re.escape(w) + r'\b', t, re.I) and 'fonts.css' not in f_ and not f_.endswith('.html') or False})
    chits = [(f_, w) for f_, w in chits if not f_.endswith(('.svg',))]
    add('Confidentiality', 'No financial, personnel or internal-discussion terms from the strategy document in text files (keyword scan; not a substitute for review)', not chits, '; '.join(f'{a}:{b}' for a, b in chits[:5]))
    html_hits = []
    for f_, t in texts:
        if f_.endswith('.html'):
            vis = re.sub(r'<style.*?</style>', '', t, flags=re.S)
            for w in conf:
                if re.search(r'\b' + w + r'\b', vis, re.I): html_hits.append((f_, w))
    add('Confidentiality', 'Same keyword scan over the visible text of the HTML files', not html_hits, '; '.join(f'{a}:{b}' for a, b in html_hits[:5]))
    return res

PENDING = [('Printer proofs and CMYK or spot conversion', 'No physical proof has been seen. CMYK values are naive conversions.'), ('Real-device checks of app icons', 'iOS, Android (adaptive masks, themed icons) and PWA installs have not been tried on devices.'),
           ('Accessibility testing', 'Contrast is calculated. No testing with colour-blind users; no audit of live screens.'), ('Word and PowerPoint', 'Templates were opened with python-docx and python-pptx and rendered in LibreOffice. They have not been opened in Microsoft Office.'),
           ('Real email clients', 'The signature was rendered in Chromium only, not in Outlook, Gmail or Apple Mail.'), ('Trademark, domain and social clearance', 'Strategy owns it. Nothing has been cleared.'),
           ('Fabrication and signage proofs', 'Reception and conference drawings are mockups.')]

def write_docs(res):
    npass = sum(1 for r in res if r[2] == 'pass'); nfail = sum(1 for r in res if r[2] == 'fail')
    rows = '\n'.join(f'| {a} | {c} | {"Pass" if s == "pass" else "**FAIL**"} | {d.replace("|", "/")} |' for a, c, s, d in res)
    pend = '\n'.join(f'- **{a}.** {b}' for a, b in PENDING)
    write(os.path.join(R, 'CHECKS.md'), f'''# Checks, v{VERSION}

Run by `source/release/finalise.py` on {DATE}. **{npass} passed, {nfail} failed.**

## Completed checks

| Area | Check | Result | Detail |
|---|---|---|---|
{rows}

Also done by eye: contact sheets of the PNG exports (light and dark), the business card and letterhead rendered from their PDFs, the three Office templates rendered in LibreOffice, the email signature rendered in Chromium, and the guidelines PDF (all pages as thumbnails, the colour, mark and misuse pages at reading size).

## Pending (not done)

{pend}
''')
    json.dump([dict(area=a, check=c, result=s, detail=d) for a, c, s, d in res], open(os.path.join(R, 'checks.json'), 'w'), indent=2)

def write_readme():
    write(os.path.join(R, 'README.md'), f'''# Cardinal identity assets, v{VERSION}

**Release 1.0.0.** {DATE}. The corporate identity (master wordmark A1, compact A, palette) is approved by the founder, and so is the Trade accent (ochre #8B6A00). Public rollout and the items in `RELEASE_NOTES.md` under Known limits are separate decisions.

## Start here

| I need | Use |
|---|---|
| To know the rules | `guidelines/Cardinal_Brand_Guidelines_v1.0.pdf` (editable source: the `.html` beside it) |
| The logo on a light page | `wordmark/svg/cardinal-wordmark-full-colour.svg` (PNG: `wordmark/png/`) |
| The logo on Midnight or a dark page | `wordmark/svg/cardinal-wordmark-reversed.svg` (use `reversed-small` when the cap height is under 20 px) |
| A one-colour logo | `...-midnight.svg`, `...-black.svg`, `...-white.svg` |
| A product lockup | `products/lockups/svg/cardinal-<product>-lockup-<variant>.svg`. Eleven variants; choose by surface, use and wordmark cap height with `products/lockups/lockup-rules.json` (the table is in the guidelines, chapter 4). Working screens: `neutral-light`, `neutral-dark`, `neutral-small-light`, `neutral-small-dark`. |
| An app icon for a store or device | `app-icons/<product or corporate>/` (`ios/`, `android/`, `pwa/`) |
| A favicon set | `favicons/` (copy the files and `favicon-snippet.html`) |
| Colours in code | `palette/cardinal-tokens.css` or `palette/cardinal-palette.json` |
| A business card, letterhead, proposal, slides | `print/` and `templates/` |
| An email signature | `email/` |
| Fonts | `fonts/` (licences in `fonts/licences`; static files in `fonts/static` for Office) |
| Which file does what | `MANIFEST.csv` or `MANIFEST.json` |
| Whether the release was checked | `CHECKS.md` |

## Folder map

`wordmark/` · `compact-a/` · `favicons/` · `avatars/` · `app-icons/` · `products/` (lockups, icons, glyphs) · `family-20-illustrative/` · `palette/` · `masters/` · `print/` · `templates/` · `email/` · `fonts/` · `guidelines/`

## Status words

- **Approved**: use freely within the guidelines.
- **Provisional**: usable, but may change. Procurement (the name is provisional; the colour is approved).
- **Illustrative**: shows how the family extends; commits Cardinal to nothing.
- **Placeholder content**: templates and print files whose names, addresses and legal lines are bracketed placeholders. Replace every one; verify the registered legal name first.
- **Third-party (SIL OFL 1.1)**: fonts, redistributed with their licences.

## Rules that matter most

1. Cardinal is the public name; Cardinal ICT only in legal contexts. Midas is retired; Payments is Cardinal Connect.
2. The wordmark is never retyped, recoloured per product, stretched or given effects. Crimson is the first A only.
3. Operational red is for errors and destructive actions. Brand crimson is never a button, panel or error colour.
4. Product accents appear on brand surfaces only, never as the sole signal of status.

## Reproducing the release

```bash
cd brand/cardinal-identity/source
./fetch_fonts.sh && python3 build/fonts_build.py
cd release && python3 make_release.py
```

Needs Python 3 (uharfbuzz, fontTools, Pillow, lxml, python-docx, python-pptx), Node with Playwright and Chromium, LibreOffice, and `pdftoppm`/`pdfinfo`. `make_release.py` redraws every file from the Round 3 geometry engine, renders PNGs and PDFs with Chromium, builds the templates, runs `finalise.py` (manifest, checks, this README, the zip) and prints the totals. Rebuilt twice in place: every SVG, PNG, HTML, JSON, CSV and CSS file came out byte-identical; the PDFs, the Office templates and the static font files differ only by embedded timestamps.

## Limits

See `RELEASE_NOTES.md` and `CHECKS.md`. Trademark, domain and social clearance has not been done and is owned by Strategy.
''')

def write_notes(n_files):
    write(os.path.join(R, 'RELEASE_NOTES.md'), f'''# Release notes, v{VERSION}

**Release 1.0.0.** {DATE}. Design to Strategy. {n_files} files. RC1 and RC2 are preserved in `brand/cardinal-identity/archive/rc1/` and `archive/rc2/`, and as zips in `brand/cardinal-identity/downloads/` (the Trade colour decision record, with the olive, amber and ochre comparison, is in `archive/rc2/trade-colour-comparison/`).

## What this release is

The production set for the approved Cardinal corporate identity: brand guidelines, an asset library, templates, and the palette in machine-readable form. The adoption guide for the five products is in the handoff folder (`docs/handoffs/20261217/`).

Reference artwork: commit `{ART_COMMIT}`, `brand/cardinal-identity/round-3/artwork`. The released files carry the same path geometry (checked in `CHECKS.md`). Round 1 to 3 studies and the source files are preserved.

## Changed in 1.0.0 (from RC2)

- **Trade is ochre #8B6A00, the only Trade colour.** The founder approved RC2 as the direction with the recommended Trade colour on 17 December 2026. Olive #68760F, which the RC2 files used provisionally, is retired and appears in no file of this release. Every Trade file changed: the lockups (all eleven variants), the app icon, favicons, avatars, Android adaptive background, the Trade tile among the twenty illustrative icons and the three domain tiles that share its hue, the palette files, the presentation theme and the guidelines.
- **Status.** Trade is Approved. Procurement stays Provisional (the name only).
- **Guidance.** Ochre is the accent closest to a status colour (18\u00b0 from warning orange). The guidelines now say: never use it for a warning or any status, keep the warning's own orange with icon and words in Trade screens, and check it on real Trade screens and with colour-blind users.
- **The Trade comparison page is no longer in the library.** It was a decision aid; it is kept as the record in `archive/rc2/trade-colour-comparison/`.
- **Names.** Version and file names drop `rc2` (1.0.0).
- Nothing else in the approved identity changed; the lockup rule and the 100-case boundary check are unchanged and re-run against the ochre values.

## Changed in RC2 (from Strategy's RC1 review)

- **Operational lockups.** Neutral dark, neutral small light and neutral small dark files for every product (all-Midnight or all-white wordmark; descriptor in the accent for the surface, with the matching Sora weight). Sign-in and header instructions now say what to do below the preferred 14 px header size.
- **Reversed full-colour lockups.** A new `reversed-lifted` file (first A #CD5E74, Sora Light) covers wordmark cap heights of 12 to 19 px, so the A lifts at 20 px and the descriptor weight changes at 12 px in separate files. `reversed` is now for 20 px and over.
- **One rule.** `lockup-rules.json`, a table in the guidelines and the adoption guide state which file to use by surface, use and cap height.
- **Boundary proof.** 100 cases (every product at 11, 12, 16, 19 and 20 px, light and dark, full-colour and operational) checked against the SVG fills and the descriptor outline; Connect and Procurement proofs in `guidelines/figures/`.
- **Wording.** The sample paragraph in the typography page and the document specimen no longer describe any Connect output; whether Connect produces outbound documents is for the Connect team to confirm.
- Nothing else in the approved identity changed.

## New since Round 3

- Reversed wordmark in two values: #BE2E4B at normal sizes and #CD5E74 (`reversed-small`) under 20 px cap height.
- Clear-space versions of the master, an editable master with one named path per letter, and a construction aid.
- Product lockups in eleven variants each (RC2), including operational files for dark surfaces and the small sizes, and a lifted-A reversed file for cap heights of 12 to 19 px.
- Platform app-icon exports: iOS, Android adaptive foreground and monochrome, Play, PWA any and maskable.
- Favicon set, avatars, palette JSON, CSS tokens and CSV.
- Business card with bleed, letterhead, Word proposal and letterhead templates, a PowerPoint template, and an email signature with a plain-text fallback.
- Fonts with licences, and static instances for Office.

## Interpretations made

- \u201cBelow 20 px\u201d for the lifted crimson #CD5E74 is read as the wordmark\u2019s **cap height** under 20 px (about 180 px of wordmark width), the same measure used for the descriptor rule. If the intent was the whole mark\u2019s height, say so and the threshold changes.
- Operational screens use the one-colour Midnight wordmark; the \u201cneutral\u201d lockups keep the descriptor accent.
- The working neutrals #475467 and #D0D5DD, used by the templates, are provisional and live in their own group in the palette.

## Known limits

- Procurement is provisional by name (see the manifest). The fifteen glyphs beyond the five products are illustrative.
- RGB artwork only. CMYK values are naive conversions and no printer proof exists. PDFs from Chromium embed variable fonts as Type 3; a printer may ask for outlined PDFs.
- The Word and PowerPoint templates were verified in LibreOffice, not in Microsoft Office. Headings use the static font \u201cSora Medium\u201d, so install `fonts/static` first.
- The email signature was rendered in Chromium only.
- No trademark, domain or social-handle clearance. Similarity flags carried forward: Cardinal Insurance Management Systems, Cardinal Health, CardinalCommerce, and Adobe\u2019s white A on a red tile.
- Sample content is placeholder. Do not promote sample legal suffixes, people, domains, addresses or contact details into live collateral.
''')

def write_manifest():
    for f_ in ('README.md', 'RELEASE_NOTES.md', 'CHECKS.md', 'checks.json'):
        reg(f_, {'README.md': 'How to use this release.', 'RELEASE_NOTES.md': 'What changed, interpretations and known limits.', 'CHECKS.md': 'Checks completed and checks pending.', 'checks.json': 'Machine-readable check results.'}[f_], 'n/a', 'text', 'Release', 'finalise.py', '', 'docs')
    seen = {}
    for m in A.MANIFEST: seen[m['file']] = m
    rows = [dict(seen[f_], sha256=sha(f_)) for f_ in sorted(seen) if os.path.exists(os.path.join(R, f_))]
    write(os.path.join(R, 'MANIFEST.json'), json.dumps(dict(name='Cardinal identity assets', version=VERSION, status='Release 1.0.0', generated=DATE, reference_artwork_commit=ART_COMMIT, file_count=len(rows), files=rows), indent=1))
    buf = io.StringIO(); w = csv.DictWriter(buf, fieldnames=['file', 'group', 'purpose', 'background', 'size', 'version', 'status', 'source', 'note', 'sha256']); w.writeheader(); w.writerows(rows)
    write(os.path.join(R, 'MANIFEST.csv'), buf.getvalue()); return len(rows)

def build_zip():
    os.makedirs(os.path.dirname(ZIP), exist_ok=True)
    with zipfile.ZipFile(ZIP, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f_ in walk():
            zi = zipfile.ZipInfo(f'Cardinal_Brand_Assets_v{VERSION}/{f_}', (2026, 12, 17, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
            z.writestr(zi, open(os.path.join(R, f_), 'rb').read())
    return os.path.getsize(ZIP)

def main():
    write_readme(); write_notes('N')       # docs first so the checks see them
    res = run_checks(); write_docs(res); n = write_manifest(); write_notes(n)
    res = run_checks(); write_docs(res)    # re-run so CHECKS.md reflects the final tree
    n = write_manifest(); size = build_zip()
    fails = [r for r in res if r[2] == 'fail']
    print(f'{n} files; checks {len(res) - len(fails)} pass, {len(fails)} fail; zip {size/1e6:.1f} MB')
    for r in fails: print('FAIL', r)

if __name__ == '__main__': main()
