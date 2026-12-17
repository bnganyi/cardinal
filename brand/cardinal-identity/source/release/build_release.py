"""python3 build_release.py  ->  writes brand/cardinal-identity/v1.0/ (artwork, palette, manifest) and renders PNGs/PDFs with Chromium.
Prerequisites: ../fetch_fonts.sh, python3 ../build/fonts_build.py, npm i -g playwright (Chromium). See README in v1.0/."""
import shutil
from assets import *
import assets as A

def clean():
    for d in ('wordmark', 'compact-a', 'favicons', 'avatars', 'app-icons', 'products', 'family-20-illustrative', 'palette', 'masters', 'print'):
        shutil.rmtree(os.path.join(R, d), ignore_errors=True)

def build_wordmarks():
    G = 'wordmark'; src = 'r3_mark.wordmark_svg(treat="a1")'
    V = [  # slug, svg, bg, purpose, status
        ('full-colour', wm('a1'), 'Light', 'Master wordmark: Midnight letters with the first A in Signature Crimson. Default on white, Mist and light photography.'),
        ('reversed', wm('a1', WHITE, DK), 'Midnight or dark', 'Reversed master for Midnight and dark surfaces: white letters, first A in #BE2E4B. Use when the wordmark cap height is 20 px or more.'),
        ('reversed-small', wm('a1', WHITE, LIFT45), 'Midnight or dark', 'Reversed master with the 4.5:1 crimson #CD5E74. Use when the wordmark cap height is under 20 px.'),
        ('midnight', wm('mono', MID), 'Light', 'One-colour Midnight wordmark for working screens (application headers, sign-in) and one-colour print.'),
        ('black', wm('mono', '#000000'), 'Light', 'One-colour black for black-only print, fax, stamps and engraving.'),
        ('white', wm('mono', WHITE), 'Dark or photographic', 'One-colour white for dark surfaces, photography and reversed single-colour print.'),
    ]
    for slug, svg, bg, purpose in V:
        put(f'{G}/svg/cardinal-wordmark-{slug}.svg', svg, purpose=purpose, background=bg, size='vector (outlined)', source=src, group=G)
        sizes = (240, 480) if slug == 'reversed-small' else (240, 480, 960, 1920)
        for w in sizes:
            h = round(w / aspect(svg)); png(svg, f'{G}/png/cardinal-wordmark-{slug}-{w}w.png', w, h, purpose, bg, source=src, group=G)
    # clear-space versions (padding = one cap height on every side)
    pad = final_word().H
    put(f'{G}/svg/cardinal-wordmark-full-colour-with-clear-space.svg', wm('a1', pad=pad), purpose='Master wordmark with the required clear space built in (one cap height X on every side). Place the whole file; do not crop.', background='Light', size='vector (outlined)', source=src, group=G)
    put(f'{G}/svg/cardinal-wordmark-reversed-with-clear-space.svg', wm('a1', WHITE, DK, pad=pad), purpose='Reversed master with the clear space built in.', background='Midnight or dark', size='vector (outlined)', source=src, group=G)

def build_masters():
    """Editable masters: same geometry, one named group per letter so a designer can see how the mark is built."""
    wd = final_word(); G = 'masters'
    parts = ''
    for ch, i, d in wd.parts:
        accent = (i == 1)   # the first A is the second glyph (C A R D I N A L)
        parts += f'<path id="letter-{i+1}-{ch}{"-first-A-accent" if accent else ""}" class="{"accent" if accent else "ink"}" d="{d}"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(wd.W)} {f(wd.H)}" role="img" aria-label="Cardinal">'
           f'<title>Cardinal wordmark master (A1)</title><desc>Outlined letters. Class "ink" is Midnight #0B1628; class "accent" is the first A, Signature Crimson #B51232 on light, #BE2E4B on Midnight. Do not alter proportions or spacing.</desc>'
           f'<style>.ink{{fill:{MID}}}.accent{{fill:{CRIM}}}</style><g id="cardinal-wordmark">{parts}</g></svg>')
    put(f'{G}/cardinal-wordmark-master-editable.svg', svg, purpose='Editable master of the approved wordmark (A1): one named path per letter, colours in a style block. Edit colour classes only.', background='Any', size='vector (outlined)', source='r3_mark.Word.parts', group=G)
    # construction sheet: cap height X, clear space, alignment guides (documentation aid, not artwork)
    H = wd.H; W = wd.W; pad = H
    guides = (f'<g stroke="#175CD3" stroke-width=".35" fill="none"><rect x="{-pad}" y="{-pad}" width="{f(W+2*pad)}" height="{f(H+2*pad)}" stroke-dasharray="2 1.4"/><rect x="0" y="0" width="{f(W)}" height="{f(H)}"/></g>'
              f'<g font-family="Inter,Arial" font-size="5" fill="#175CD3"><text x="{-pad+2}" y="{-pad+7}">clear space = X</text><text x="2" y="{f(H/2)}" fill="#fff" font-size="0"> </text></g>')
    svg2 = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad-4} {-pad-4} {f(W+2*pad+8)} {f(H+2*pad+8)}"><rect x="{-pad-4}" y="{-pad-4}" width="{f(W+2*pad+8)}" height="{f(H+2*pad+8)}" fill="#fff"/>'
            f'{treated(wd, "a1", MID, CRIM)}{guides}</svg>')
    put(f'{G}/cardinal-wordmark-clear-space-construction.svg', svg2, purpose='Construction aid: the master with the clear-space boundary (X, one cap height) and the cap-height box. Documentation only; do not use as artwork.', background='White', size='vector', status='Documentation', source='r3_mark.treated', group=G)

def build_compact():
    G = 'compact-a'
    V = [('app-icon-midnight-white', MID, corp_inner(WHITE), 'Corporate app icon: white A on a Midnight tile (approved).', 'Any'),
         ('avatar-light-crimson-on-white', '#FFFFFF', corp_a_svg(CRIM, CRIM, 'full'), 'Light avatar: crimson A on white (approved). Matches the wordmark\u2019s first A.', 'Light'),
         ('midnight-crimson', MID, corp_a_svg(DK, DK, 'full'), 'Crimson A (#BE2E4B) on a Midnight tile, for dark surfaces where the brand colour is wanted.', 'Dark'),
         ('midnight-crimson-small', MID, corp_a_svg(LIFT45, LIFT45, 'full'), 'As above with #CD5E74 for display below 20 px.', 'Dark')]
    for slug, bg, inner, purpose, back in V:
        svg = tile_svg(inner, bg); put(f'{G}/svg/cardinal-a-{slug}.svg', svg, purpose=purpose, background=back, size='vector (outlined)', source='r3_products.corp_a_svg', group=G)
    for slug, bg, inner, purpose, back in V[:2]:
        svg = tile_svg(inner, bg)
        for s in ((1024, 512, 256, 128, 64, 48, 32, 24) if slug.startswith('app') else (512, 256, 128, 64, 32)):
            png(svg, f'{G}/png/cardinal-a-{slug}-{s}.png', s, s, purpose, back, source='r3_products.corp_a_svg', group=G)
    svg = tile_svg(small_a_inner(WHITE), MID)
    put(f'{G}/svg/cardinal-a-favicon-16-small-cut.svg', svg, purpose='Small cut for the 16 px favicon only: legs 21% heavier, flatter apex, 14% taller. Do not use above 16 px.', background='Any', size='vector (outlined)', source='r3_figs.small_a_svg', group=G, note='Approved exception 1')
    png(svg, f'{G}/png/cardinal-a-small-cut-16.png', 16, 16, 'Small cut at 16 px (favicon).', 'Any', source='r3_figs.small_a_svg', group=G, note='Approved exception 1')
    for slug, fg in (('midnight', MID), ('crimson', CRIM), ('white', WHITE)):
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Cardinal A">{corp_a_svg(fg)}</svg>'
        put(f'{G}/svg/cardinal-a-bare-{slug}.svg', svg, purpose=f'The A alone, no tile, in {slug}. Transparent background. Keep one third of its width clear on every side.', background='Light' if slug != 'white' else 'Dark', size='vector (outlined)', source='r3_products.corp_a_svg', group=G)
        for s in (512, 128): png(svg, f'{G}/png/cardinal-a-bare-{slug}-{s}.png', s, s, f'The A alone in {slug}.', 'Light' if slug != 'white' else 'Dark', source='r3_products.corp_a_svg', group=G)

def build_favicons_avatars():
    G = 'favicons'
    std = tile_svg(corp_inner(WHITE), MID); small = tile_svg(small_a_inner(WHITE), MID)
    put(f'{G}/favicon.svg', std, purpose='SVG favicon (white A on Midnight tile).', background='Any', size='vector', source='r3_products.corp_icon', group=G)
    for s, svg, note in ((16, small, 'Uses the small cut (approved exception 1).'), (32, std, ''), (48, std, ''), (192, std, 'Android Chrome / PWA'), (512, std, 'PWA splash / install')):
        nm = {192: 'android-chrome-192x192', 512: 'android-chrome-512x512'}.get(s, f'favicon-{s}x{s}')
        png(svg, f'{G}/{nm}.png', s, s, f'Favicon / install icon, {s} px.', 'Any', source='r3_products.corp_icon', note=note, group=G)
    png(icon_svg('corporate', bleed=True), f'{G}/apple-touch-icon.png', 180, 180, 'iOS home-screen bookmark icon (full-bleed Midnight, opaque: iOS applies its own corner mask).', 'Opaque', source='r3_products.corp_icon', group=G, opaque=True)
    write(os.path.join(R, G, 'site.webmanifest'), json.dumps(dict(name='Cardinal', short_name='Cardinal', icons=[dict(src='android-chrome-192x192.png', sizes='192x192', type='image/png'), dict(src='android-chrome-512x512.png', sizes='512x512', type='image/png')], theme_color=MID, background_color=WHITE, display='standalone'), indent=2))
    reg(f'{G}/site.webmanifest', 'Web app manifest for the corporate site (replace name and icons per product).', 'n/a', 'text', 'Approved', 'build_release.py', 'Keep theme_color as Midnight on corporate pages; products may set their accent.', G)
    write(os.path.join(R, G, 'favicon-snippet.html'), '<!-- Cardinal favicon set v' + VERSION + ' (copy the files beside your index page) -->\n<link rel="icon" href="/favicon.ico" sizes="48x48">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">\n<meta name="theme-color" content="' + MID + '">\n')
    reg(f'{G}/favicon-snippet.html', 'Head tags that load the favicon set.', 'n/a', 'text', 'Approved', 'build_release.py', '', G)
    A.JOBS.append(dict(type='ico', out=os.path.join(R, G, 'favicon.ico'), parts=[os.path.join(R, G, 'favicon-16x16.png'), os.path.join(R, G, 'favicon-32x32.png'), os.path.join(R, G, 'favicon-48x48.png')], sizes=[16, 32, 48]))
    reg(f'{G}/favicon.ico', 'Multi-size ICO (16 small cut, 32, 48) for legacy browsers.', 'Any', '16, 32, 48 px', 'Approved', 'build_release.py', 'Assembled from the three PNGs above.', G)
    # avatars
    G = 'avatars'
    LIGHT = lambda: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Cardinal">{tile_bg(WHITE)}{scaled(corp_a_svg(CRIM, CRIM, "full"), .84)}</svg>'
    DARK = lambda: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Cardinal">{tile_bg(MID)}{scaled(corp_inner(WHITE), .84)}</svg>'
    for slug, fn, purpose in (('light', LIGHT, 'Light avatar: crimson A on white, full-bleed square with the A inside the circular-crop safe zone.'), ('dark', DARK, 'Dark avatar: white A on Midnight, full-bleed square, circle-safe.')):
        put(f'{G}/cardinal-avatar-{slug}.svg', fn(), purpose=purpose, background='Opaque square', size='vector', source='r3_products.corp_a_svg', group=G)
        for s in (1024, 512, 400, 200): png(fn(), f'{G}/cardinal-avatar-{slug}-{s}.png', s, s, purpose, 'Opaque square', source='r3_products.corp_a_svg', group=G, opaque=True)
    for k, label, _, c in PRODUCTS:
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Cardinal {label.title()}">{tile_bg(c)}{scaled(product_inner(k), .84)}</svg>'
        st = 'Provisional' if k in ('trade', 'procurement') else 'Approved'
        png(svg, f'{G}/cardinal-{k}-avatar-512.png', 512, 512, f'Cardinal {label.title()} avatar: white product glyph on its accent, circle-safe.', 'Opaque square', status=st, source='r3_products.product_icon', note={'trade': PROV_TRADE, 'procurement': PROV_PROC}.get(k, ''), group=G, opaque=True)

def build_app_icons():
    G = 'app-icons'; keys = list(ICONS)
    for key in keys:
        nm = ICONS[key]['name']; st = 'Provisional' if key in ('trade', 'procurement') else 'Approved'; note = {'trade': PROV_TRADE, 'procurement': PROV_PROC}.get(key, '')
        # master vector
        put(f'{G}/{key}/cardinal-{key}-icon.svg', icon_svg(key), purpose=f'{nm} app icon master (rounded tile).', background='Any', size='vector (outlined)', status=st, source='r3_products.product_icon', note=note, group=G)
        # rounded PNG ladder
        for s in (1024, 512, 256, 128, 64, 48):
            png(icon_svg(key), f'{G}/{key}/png/cardinal-{key}-icon-{s}.png', s, s, f'{nm} icon, rounded tile.', 'Transparent corners', status=st, source='r3_products.product_icon', note=note, group=G)
        # iOS: opaque full-bleed 1024
        png(icon_svg(key, bleed=True), f'{G}/{key}/ios/cardinal-{key}-ios-1024.png', 1024, 1024, f'{nm}: iOS and iPadOS App Store icon (opaque square; the system applies the corner mask).', 'Opaque', status=st, source='r3_products.product_icon', note=note, group=G, opaque=True)
        # Android adaptive (foreground inside the 66 dp safe circle) + Play store
        png(icon_foreground(key, 0.8), f'{G}/{key}/android/cardinal-{key}-adaptive-foreground-432.png', 432, 432, f'{nm}: Android adaptive icon foreground (108 dp at 4x), glyph inside the 66 dp safe zone.', 'Transparent', status=st, source='r3_products.product_icon', note=note, group=G)
        png(icon_foreground(key, 0.8, mono=True), f'{G}/{key}/android/cardinal-{key}-monochrome-432.png', 432, 432, f'{nm}: Android 13 themed (monochrome) layer; the system tints it.', 'Transparent', status=st, source='r3_products.product_icon', note=note, group=G)
        png(icon_svg(key, bleed=True), f'{G}/{key}/android/cardinal-{key}-play-store-512.png', 512, 512, f'{nm}: Google Play listing icon (512 px, full square).', 'Opaque', status=st, source='r3_products.product_icon', note=note, group=G, opaque=True)
        write(os.path.join(R, G, key, 'android', f'adaptive-background-{key}.json'), json.dumps(dict(adaptive_icon_background=ICONS[key]['bg'], monochrome_layer=f'cardinal-{key}-monochrome-432.png', foreground=f'cardinal-{key}-adaptive-foreground-432.png'), indent=2))
        reg(f'{G}/{key}/android/adaptive-background-{key}.json', f'{nm}: background colour for the adaptive icon.', 'n/a', 'text', st, 'build_release.py', note, G)
        # PWA
        for s in (192, 512):
            png(icon_svg(key), f'{G}/{key}/pwa/cardinal-{key}-pwa-{s}.png', s, s, f'{nm}: web app icon (purpose: any).', 'Transparent corners', status=st, source='r3_products.product_icon', note=note, group=G)
            png(icon_svg(key, bleed=True, k=0.8), f'{G}/{key}/pwa/cardinal-{key}-maskable-{s}.png', s, s, f'{nm}: maskable web app icon, glyph inside the 80% safe zone.', 'Opaque', status=st, source='r3_products.product_icon', note=note, group=G, opaque=True)
    man = dict(icons=[dict(src=f'cardinal-PRODUCT-pwa-{s}.png', sizes=f'{s}x{s}', type='image/png', purpose='any') for s in (192, 512)] + [dict(src=f'cardinal-PRODUCT-maskable-{s}.png', sizes=f'{s}x{s}', type='image/png', purpose='maskable') for s in (192, 512)])
    put(f'{G}/web-app-manifest-icons-snippet.json', json.dumps(man, indent=2), purpose='Icons block for a product\u2019s web app manifest. Replace PRODUCT with the product key.', background='n/a', size='text', source='build_release.py', group=G)

def build_product_favicons():
    G = 'app-icons'
    for key in ICONS:
        if key == 'corporate': continue
        st = 'Provisional' if key in ('trade', 'procurement') else 'Approved'; note = {'trade': PROV_TRADE, 'procurement': PROV_PROC}.get(key, '') + ' Check the glyph at 16 px in the target browsers; the small cut exists for the corporate A only.'
        nm = ICONS[key]['name']
        put(f'{G}/{key}/favicon/favicon.svg', icon_svg(key), purpose=f'{nm}: SVG favicon for the product application (browser tab).', background='Any', size='vector (outlined)', status=st, source='r3_products.product_icon', note=note, group=G)
        for s_ in (16, 32, 48): png(icon_svg(key), f'{G}/{key}/favicon/favicon-{s_}x{s_}.png', s_, s_, f'{nm}: favicon, {s_} px.', 'Any', status=st, source='r3_products.product_icon', note=note, group=G)
        A.JOBS.append(dict(type='ico', out=os.path.join(R, G, key, 'favicon', 'favicon.ico'), parts=[os.path.join(R, G, key, 'favicon', f'favicon-{s_}x{s_}.png') for s_ in (16, 32, 48)], sizes=[16, 32, 48]))
        reg(f'{G}/{key}/favicon/favicon.ico', f'{nm}: multi-size ICO (16, 32, 48).', 'Any', '16, 32, 48 px', st, 'build_release.py', note, G)

def build_products():
    G = 'products'; S = 'r3_products.lockup_svg'
    for k, label, cat, c in PRODUCTS:
        st = 'Provisional' if k in ('trade', 'procurement') else 'Approved'; note = {'trade': PROV_TRADE, 'procurement': PROV_PROC}.get(k, '')
        for slug, (svg, W, H), bg, purpose, sizes in (
            ('light', lockup(k), 'Light', f'CARDINAL {label} lockup: master wordmark, hairline, descriptor in the product accent.', (480, 960, 1920)),
            ('reversed', lockup(k, 'dark'), 'Midnight or dark', f'CARDINAL {label} lockup reversed for a wordmark cap height of 20 px or more: first A #BE2E4B, descriptor in the lifted accent ({pcol_dark(k).upper()}).', (480, 960, 1920)),
            ('neutral-light', lockup(k, neutral=True), 'Light', f'CARDINAL {label} lockup with a one-colour Midnight wordmark and an accent descriptor, for working screens.', (480, 960)),
            ('reversed-lifted', lockup(k, 'dark', lifted=True), 'Midnight or dark', f'CARDINAL {label} reversed for a wordmark cap height of 12 to 19 px: first A lifted to #CD5E74 (4.5:1), descriptor Sora Light in the lifted accent ({pcol_dark(k).upper()}).', (480, 960)),
            ('neutral-dark', lockup(k, 'dark', neutral=True), 'Midnight or dark', f'CARDINAL {label} for working screens on Midnight or dark: all-white wordmark, descriptor in the lifted accent ({pcol_dark(k).upper()}), Sora Light. Cap height 12 px or more.', (480, 960)),
            ('neutral-small-light', lockup(k, neutral=True, small=True), 'Light', f'CARDINAL {label} for working screens, light, under 12 px cap height: Midnight wordmark, descriptor in the accent, Sora Regular.', (240, 480)),
            ('neutral-small-dark', lockup(k, 'dark', neutral=True, small=True), 'Midnight or dark', f'CARDINAL {label} for working screens, dark, under 12 px cap height: all-white wordmark, descriptor in the lifted accent ({pcol_dark(k).upper()}), Sora Regular.', (240, 480)),
            ('small-light', lockup(k, small=True), 'Light', f'CARDINAL {label} lockup with a Sora Regular descriptor, for a wordmark cap height under 12 px.', (240, 480)),
            ('small-reversed', lockup(k, 'dark', small=True), 'Midnight or dark', f'CARDINAL {label} reversed for a wordmark cap height under 12 px: first A #CD5E74, descriptor Sora Regular in the lifted accent.', (240, 480)),
            ('black', lockup(k, mono='#000000'), 'Light', f'CARDINAL {label} in one colour, black.', (960,)),
            ('white', lockup(k, mono=WHITE), 'Dark', f'CARDINAL {label} in one colour, white.', (960,))):
            put(f'{G}/lockups/svg/cardinal-{k}-lockup-{slug}.svg', svg, purpose=purpose, background=bg, size=f'vector (outlined), aspect {W/H:.2f}:1', status=st, source=S, note=note, group=G)
            for w in sizes:
                png(svg, f'{G}/lockups/png/cardinal-{k}-lockup-{slug}-{w}w.png', w, round(w / (W / H)), purpose, bg, status=st, source=S, note=note, group=G)
        put(f'{G}/icons/svg/cardinal-{k}-icon.svg', icon_svg(k), purpose=f'Cardinal {label.title()} icon tile.', background='Any', size='vector (outlined)', status=st, source='r3_products.product_icon', note=note, group=G)
        png(icon_svg(k), f'{G}/icons/png/cardinal-{k}-icon-256.png', 256, 256, f'Cardinal {label.title()} icon tile.', 'Transparent corners', status=st, source='r3_products.product_icon', note=note, group=G)
        put(f'{G}/icons/svg/cardinal-{k}-glyph-white.svg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{label.title()} glyph">{product_inner(k)}</svg>', purpose=f'The {label.title()} glyph alone in white, for placing on your own accent surface (switcher, header).', background='Accent or dark', size='vector (outlined)', status=st, source='r3_products.GLYPHS', note=note, group=G)
    G2 = 'family-20-illustrative'
    for i, (nm, fn, key) in enumerate(GLYPHS):
        dom = key or None
        from r3_fam import DOMAIN
        col = PCOL[key] if key else PCOL[DOMAIN[nm]]
        put(f'{G2}/{i+1:02d}-{nm.lower()}.svg', tile(glyph_svg(fn(), WHITE), col, None, title=nm), purpose=f'{nm}: ' + ('approved product icon.' if key else 'illustrative tile showing how the family extends to later products. Not a commitment to a product.'), background='Any', size='vector (outlined)', status=('Provisional' if key in ('trade', 'procurement') else 'Approved') if key else 'Illustrative', source='r3_products.GLYPHS', note='Domain colour shown is a proposal.' if not key else {'trade': PROV_TRADE, 'procurement': PROV_PROC}.get(key, ''), group=G2)

def build_palette():
    p = palette(); G = 'palette'
    put(f'{G}/cardinal-palette.json', json.dumps(p, indent=2), purpose='Machine-readable palette: corporate identity, product accents and operational status as separate groups, with hex, RGB, HSL and starting-point CMYK.', background='n/a', size='text', source='assets.palette', group=G)
    put(f'{G}/cardinal-tokens.css', tokens_css(p), purpose='The same values as CSS custom properties.', background='n/a', size='text', source='assets.tokens_css', group=G)
    rows = []
    for g, d in (('corporate_identity', p['corporate_identity']),):
        for k, v in d.items(): rows.append((g, k, v['hex'], v['rgb'], v['cmyk_starting_point'], v.get('role', '')))
    for k, v in p['product_accents'].items():
        rows.append(('product_accent', k, v['on_light']['hex'], v['on_light']['rgb'], v['on_light']['cmyk_starting_point'], v['status']))
        rows.append(('product_accent_on_midnight', k, v['on_midnight']['hex'], v['on_midnight']['rgb'], v['on_midnight']['cmyk_starting_point'], v['status']))
    for k, v in p['operational_status'].items():
        rows.append(('operational_status', k, v['icon']['hex'], v['icon']['rgb'], v['icon']['cmyk_starting_point'], 'icon; text ' + v['text']['hex'] + ', background ' + v['background']['hex']))
    buf = io.StringIO(); w = csv.writer(buf); w.writerow(['group', 'name', 'hex', 'rgb', 'cmyk_starting_point', 'note']); [w.writerow(r) for r in rows]
    put(f'{G}/cardinal-palette.csv', buf.getvalue(), purpose='The palette as a flat table for spreadsheets and print briefs.', background='n/a', size='text', source='assets.palette', group=G)
    return p

if __name__ == '__main__':
    clean()
    build_palette(); build_wordmarks(); build_masters(); build_compact(); build_favicons_avatars(); build_app_icons(); build_products()
    json.dump(dict(manifest=A.MANIFEST, jobs=A.JOBS), open(os.path.join(HERE, '_stage1.json'), 'w'))
    print(len(A.MANIFEST), 'files registered,', len(A.JOBS), 'render jobs')
