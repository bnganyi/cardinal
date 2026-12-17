"""One self-contained page for the owner to review the v1.0.0 release and the website study without opening GitHub.
python3 review_hub.py <out.html>  (run after make_release.py). Reads the v1.0 folder and the handoffs; writes one HTML file."""
import base64, io, re, glob, subprocess, shutil, tempfile
import markdown
from PIL import Image
from rel_common import *
from rel_css import FONTS
import html as _html

R = RELEASE_DIR
DOCS = os.path.abspath(os.path.join(R, '..', '..', '..', 'docs', 'handoffs'))
def b64(data, mime): return f'data:{mime};base64,' + base64.b64encode(data).decode()
def img(path, maxw=None, jpeg=False, q=80):
    im = Image.open(path)
    if maxw and im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    if jpeg: im.convert('RGB').save(buf, 'JPEG', quality=q, optimize=True); return b64(buf.getvalue(), 'image/jpeg')
    im.save(buf, 'PNG', optimize=True); return b64(buf.getvalue(), 'image/png')
def svg_uri(path): return b64(open(path, 'rb').read(), 'image/svg+xml')
def V(p): return os.path.join(R, p)

# ------------------------------------------------------------------ handoffs
HANDOFFS = [(1, '16 Dec', 'Strategy \u2192 Design', 'Round 2 brief', '20261216/Cardinal_Handoff_To_Design_Corporate_Identity_Round_2.md'),
            (2, '16 Dec', 'Design \u2192 Strategy', 'Round 2 response', '20261216/Cardinal_Handoff_To_Strategy_Corporate_Identity_Round_2_Response.md'),
            (3, '16 Dec', 'Strategy \u2192 Design', 'Round 3 brief', '20261216/Cardinal_Handoff_To_Design_Corporate_Identity_Round_3.md'),
            (4, '16 Dec', 'Design \u2192 Strategy', 'Round 3 response', '20261216/Cardinal_Handoff_To_Strategy_Corporate_Identity_Round_3_Response.md'),
            (5, '17 Dec', 'Strategy \u2192 Design', 'Identity approved; v1.0 brief', '20261217/Cardinal_Handoff_To_Design_Identity_Approval_and_Production_v1_0.md'),
            (6, '17 Dec', 'Design \u2192 Strategy', 'v1.0 response (RC1)', '20261217/Cardinal_Handoff_To_Strategy_Identity_Production_v1_0_Response.md'),
            (7, '17 Dec', 'Design \u2192 the five products', 'Adoption guide (updated for 1.0.0)', '20261217/Cardinal_Handoff_To_Products_Identity_Adoption_v1_0.md'),
            (8, '17 Dec', 'Strategy \u2192 Design', 'RC1 review', '20261217/Cardinal_Handoff_To_Design_Identity_v1_0_RC1_Review.md'),
            (9, '17 Dec', 'Design \u2192 Strategy', 'RC2 response', '20261217/Cardinal_Handoff_To_Strategy_Identity_v1_0_RC2_Response.md'),
            (10, '17 Dec', 'Strategy \u2192 Design', 'Website Round 1 brief', '20261217/Cardinal_Handoff_To_Design_Website_Round_1.md'),
            (11, '17 Dec', 'Design \u2192 Strategy', 'Website Round 1 response', '20261217/Cardinal_Handoff_To_Strategy_Website_Round_1_Response.md'),
            (12, '17 Dec', 'Strategy \u2192 Design', 'Website Round 1 review', '20261217/Cardinal_Handoff_To_Design_Website_Round_1_Review.md'),
            (13, '17 Dec', 'Design \u2192 Strategy', 'Website Round 2 response', '20261217/Cardinal_Handoff_To_Strategy_Website_Round_2_Response.md'),
            (14, '17 Dec', 'Design \u2192 Strategy', 'Identity v1.0.0 release note (current)', '20261217/Cardinal_Handoff_To_Strategy_Identity_v1_0_Final_Release.md')]
LINKMAP = [('Brand_Guidelines', '#guidelines'), ('trade-colour', '#trade'), ('v1.0/', '#assets'), ('downloads/', '#assets'), ('images-v1', '#handoff-7'), ('images-rc2', '#handoff-9'), ('images-web2', '#handoff-13'), ('website/design', '#website')]
def render_handoff(n, rel):
    path = os.path.join(DOCS, rel); d = os.path.dirname(path); md = open(path).read()
    html = markdown.markdown(md, extensions=['tables', 'fenced_code', 'sane_lists'])
    def fix_img(m):
        src = m.group(1); p = os.path.normpath(os.path.join(d, src))
        if os.path.exists(p) and n in (7, 9, 13): return f'src="{img(p, 1100 if n != 13 else 720, q=80 if n != 13 else 68, jpeg=p.endswith(".jpg") or (p.endswith(".png") and os.path.getsize(p) > 400_000))}"'
        return 'src="" alt="(picture omitted in this view)"'
    html = re.sub(r'src="([^"]+\.(?:png|jpg))"', fix_img, html)
    html = re.sub(r'<img alt="([^"]*)" src="" alt="[^"]*" ?/?>', r'<span class="small">[picture: \1]</span>', html)
    html = re.sub(r'<img[^>]*src=""[^>]*>', '<span class="small">[picture omitted in this view]</span>', html)
    def fix_a(m):
        href = m.group(1)
        if href.startswith(('http', '#')): return m.group(0)
        for k, tgt in LINKMAP:
            if k in href: return f'<a href="{tgt}" data-go="1"'
        if href.endswith('.md'):
            for i, _, _, _, r in HANDOFFS:
                if os.path.basename(r) == os.path.basename(href): return f'<a href="#handoff-{i}" data-go="1"'
        return f'<a class="path" title="{href}" href="#files" data-go="1"'
    html = re.sub(r'<a href="([^"]+)"', fix_a, html)
    return html

# ------------------------------------------------------------------ assets
def cell(src, cap, path='', dark=False, w=None):
    return f'<figure class="as{" dk" if dark else ""}"><div class="box"><img src="{src}" alt="{cap}"{f" width={w}" if w else ""}></div><figcaption><b>{cap}</b>{f"<code>{path}</code>" if path else ""}</figcaption></figure>'
def assets_html():
    S = []
    def sec(t, note, cells): S.append(f'<h3>{t}</h3><p class="muted">{note}</p><div class="agrid">{"".join(cells)}</div>')
    wm = [('full-colour', 'Full colour', False), ('reversed', 'Reversed', True), ('reversed-small', 'Reversed, small', True), ('midnight', 'One colour, Midnight', False), ('black', 'One colour, black', False), ('white', 'One colour, white', True)]
    sec('Wordmark', 'The approved master (treatment A1) and its variants. SVG and PNG of each are in <code>wordmark/</code>.', [cell(img(V(f'wordmark/png/cardinal-wordmark-{s}-480w.png')), n, f'wordmark/svg/cardinal-wordmark-{s}.svg', d) for s, n, d in wm])
    sec('Compact A', 'App icon, light avatar, small cut (16 px only).', [cell(img(V('compact-a/png/cardinal-a-app-icon-midnight-white-256.png'), 128), 'App icon', 'compact-a/svg/cardinal-a-app-icon-midnight-white.svg'), cell(img(V('compact-a/png/cardinal-a-avatar-light-crimson-on-white-256.png'), 128), 'Light avatar', 'compact-a/svg/'), cell(svg_uri(V('compact-a/svg/cardinal-a-midnight-crimson.svg')), 'Crimson on Midnight', 'compact-a/svg/', True, w=128), cell(img(V('compact-a/png/cardinal-a-small-cut-16.png')).replace('image/png', 'image/png'), 'Small cut, 16 px (shown actual size)', 'compact-a/svg/cardinal-a-favicon-16-small-cut.svg')])
    lk = []
    for k, l, *_ in PRODUCTS:
        k = k
        tag = ' (name provisional)' if k == 'procurement' else ''
        lk += [cell(img(V(f'products/lockups/png/cardinal-{k}-lockup-light-480w.png')), l.title() + tag, f'products/lockups/svg/cardinal-{k}-lockup-*.svg'), cell(img(V(f'products/lockups/png/cardinal-{k}-lockup-reversed-480w.png')), l.title() + ' reversed', '', True)]
    sec('Product lockups', 'Eleven variants per product in the library; light and reversed shown. Trade is ochre. Procurement is provisional (its name).', lk)
    pf = lambda n: img(V(f'guidelines/figures/{n}'), 1500, jpeg=True, q=85)
    sec('Product lockups: boundary proofs', 'Each row is the file the rule chooses at that wordmark cap height. Enlarged 2&times;.', [cell(pf('lockup-proof-connect-full-colour-enlarged.png'), 'Connect, full colour', 'guidelines/figures/'), cell(pf('lockup-proof-connect-operational-enlarged.png'), 'Connect, operational', ''), cell(pf('lockup-proof-procurement-full-colour-enlarged.png'), 'Procurement, full colour', ''), cell(pf('lockup-proof-procurement-operational-enlarged.png'), 'Procurement, operational', '')])
    S[-1] = S[-1].replace('class="agrid"', 'class="agrid wide"')
    variants = [('light', False), ('small-light', False), ('reversed', True), ('reversed-lifted', True), ('small-reversed', True), ('neutral-light', False), ('neutral-small-light', False), ('neutral-dark', True), ('neutral-small-dark', True), ('black', False), ('white', True)]
    NEW = ('reversed-lifted', 'neutral-dark', 'neutral-small-light', 'neutral-small-dark')
    sec('Connect: all eleven lockup variants', 'Every product has the same eleven.', [cell(img(V('products/lockups/png/cardinal-connect-lockup-%s-%dw.png' % (v, 240 if 'small' in v else (960 if v in ('black', 'white') else 480)))), v, 'products/lockups/svg/cardinal-connect-lockup-%s.svg' % v, d) for v, d in variants])
    ic = []
    for k in ('corporate', 'people', 'accord', 'connect', 'trade', 'procurement'):
        ic.append(cell(img(V(f'app-icons/{k}/png/cardinal-{k}-icon-256.png'), 112), 'Corporate' if k == 'corporate' else k.title(), f'app-icons/{k}/ (ios, android, pwa, favicon)'))
    sec('App icons', 'Each product folder holds the iOS 1024, Android adaptive and monochrome, Play 512, PWA any and maskable, and favicon files.', ic)
    fam = sorted(glob.glob(V('family-20-illustrative/*.svg')))
    sec('Icon family of twenty', 'Five are approved products; the other fifteen are illustrative.', [cell(svg_uri(f), os.path.basename(f)[3:-4].title(), '', w=96) for f in fam])
    fg = lambda n: img(V(f'guidelines/figures/{n}'), 900, jpeg=True)
    sec('Stationery, templates and email', 'Previews. The editable files are in <code>print/</code>, <code>templates/</code> and <code>email/</code>.', [cell(fg('print-card-front.png'), 'Business card, front', 'print/cardinal-business-card-85x55-bleed3.pdf'), cell(fg('print-card-back.png'), 'Business card, back', ''), cell(fg('print-letterhead.png'), 'Letterhead, A4', 'print/cardinal-letterhead-A4.pdf'), cell(fg('print-proposal-cover.png'), 'Proposal template (Word)', 'templates/'), cell(fg('print-deck-title.png'), 'Presentation template: title', ''), cell(fg('print-deck-family.png'), 'Presentation template: family', ''), cell(fg('email-signature.png'), 'Email signature', 'email/')])
    return ''.join(S)

def trade_tab():
    c = lambda p, w=None: img(V(p), w)
    cells = [cell(c('products/lockups/png/cardinal-trade-lockup-light-480w.png'), 'Trade lockup, light', 'products/lockups/svg/cardinal-trade-lockup-light.svg'),
             cell(c('products/lockups/png/cardinal-trade-lockup-neutral-dark-480w.png'), 'Trade lockup, working screens on Midnight', 'products/lockups/svg/cardinal-trade-lockup-neutral-dark.svg', True),
             cell(c('app-icons/trade/png/cardinal-trade-icon-256.png', 128), 'Trade app icon', 'app-icons/trade/'),
             cell(c('products/lockups/png/cardinal-trade-lockup-reversed-480w.png'), 'Trade lockup, reversed', '', True)]
    return (f'<div class="card"><p><b>Decided.</b> On 17 December 2026 the founder approved RC2 as the identity direction with the recommended Trade colour. Trade is <b>ochre #8B6A00</b> (lifted to #997C1F on Midnight). Olive and richer amber are retired and appear in no file of the release; the comparison that led to the choice is kept in <code>archive/rc2/trade-colour-comparison/</code>.</p></div>'
            f'<div class="agrid">{"".join(cells)}</div>'
            '<h3>The one thing to watch</h3><div class="callout"><b>Ochre is the accent closest to a status colour.</b> It is 18&deg; from the warning orange on the colour wheel, and under simulated red-green colour blindness its distance to the warning colour is small. The guidelines say: never use ochre for a warning or any status; in Trade screens a warning keeps its own orange, its icon and its words; always pair the accent with the product name. The contrast is calculated (5.05:1 on white, 4.66:1 on Mist, 4.53:1 lifted on Midnight). It has <b>not</b> been checked on real Trade screens or with colour-blind users.</div>')

def website_tab():
    p = os.path.join(R, '..', '..', '..', 'website', 'design', 'round-2', 'index.html')
    src = open(p, encoding='utf-8').read()
    # inside a srcdoc frame, '#route' links would resolve against the hub page and reload it; route them to the frame's own hash instead
    fix = '<script>document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href^=\\"#\\"]");if(a){e.preventDefault();location.hash=a.getAttribute("href")}});</script></body>'
    assert src.count('</body>') == 1; src = src.replace('</body>', fix, 1)
    return ('<h1>Website study, Round 2</h1><p class="muted">A clickable study, not a website. Nothing is deployed or collected, and no person has tested it. Use the dark &ldquo;Study controls&rdquo; pill inside it (bottom left): phone layout, review notes, the Accord example, the contact result and the four options to compare. Strategy&rsquo;s review and my answer are handoffs 12 and 13.</p>'
            f'<iframe title="Cardinal website study, Round 2" class="study" srcdoc="{_html.escape(src, quote=True)}"></iframe>')

def guideline_pages():
    tmp = tempfile.mkdtemp(); subprocess.run(['pdftoppm', '-r', '75', '-jpeg', '-jpegopt', 'quality=78', V('guidelines/Cardinal_Brand_Guidelines_v1.0.pdf'), os.path.join(tmp, 'p')], check=True)
    fs = sorted(glob.glob(os.path.join(tmp, 'p-*.jpg'))); out = ''.join(f'<img class="gp" loading="lazy" src="{b64(open(f, "rb").read(), "image/jpeg")}" alt="Guidelines page {i+1}">' for i, f in enumerate(fs))
    shutil.rmtree(tmp); return out, len(fs)

CSS = """
*{box-sizing:border-box}body{margin:0;font:16px/1.6 Inter,system-ui,sans-serif;color:#101828;background:#F6F7F9}
header.top{position:sticky;top:0;z-index:9;background:#0B1628;color:#fff;display:flex;gap:6px;align-items:center;padding:0 20px;flex-wrap:wrap}
header.top b{font:500 13px Sora;letter-spacing:.2em;margin-right:18px;padding:14px 0}
header.top a{color:#C7D0DD;text-decoration:none;font-size:14px;padding:15px 12px;border-bottom:3px solid transparent}header.top a.on{color:#fff;border-color:#BE2E4B}
main{max-width:1180px;margin:0 auto;padding:28px 20px 80px}.tab{display:none}.tab.on{display:block}
h1,h2,h3,h4{font-family:Sora,Inter,sans-serif;font-weight:500;color:#0B1628;line-height:1.25}h1{font-size:32px;margin:0 0 6px}h2{font-size:24px;margin:34px 0 10px}h3{font-size:18px;margin:30px 0 4px}
.muted,.small{color:#475467}.small{font-size:13px}code{font:12.5px "Plex Mono",monospace;background:#EEF1F6;padding:1px 5px;border-radius:4px}
.card{background:#fff;border:1px solid #E4E7EC;border-radius:12px;padding:18px 22px;margin:14px 0}.chips span{display:inline-block;font:500 11px Sora;letter-spacing:.1em;text-transform:uppercase;padding:3px 9px;border-radius:99px;margin:0 6px 6px 0}
.c-ok{background:#ECFDF3;color:#067647}.c-wait{background:#FFFAEB;color:#93370D}.c-no{background:#EFF8FF;color:#175CD3}
.dec{display:grid;grid-template-columns:36px 1fr;gap:6px 14px;align-items:start}.dec .n{font:500 14px Sora;background:#0B1628;color:#fff;width:30px;height:30px;border-radius:50%;display:flex;align-items:center;justify-content:center}
.dec h4{margin:2px 0 4px;font-size:16px}.dec p{margin:0 0 6px}
a{color:#175CD3}a.path{color:inherit;text-decoration:underline dotted}
.gp{display:block;width:100%;max-width:820px;margin:0 auto 14px;border:1px solid #D0D5DD;border-radius:6px;background:#fff}
.agrid.wide{grid-template-columns:repeat(auto-fill,minmax(520px,1fr))}.agrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:14px;margin-top:10px}.as{margin:0}.as .box{background:#fff;border:1px solid #E4E7EC;border-radius:10px;min-height:96px;display:flex;align-items:center;justify-content:center;padding:14px}.as.dk .box{background:#0B1628;border-color:#0B1628}
.as img{max-width:100%;height:auto;display:block}.as figcaption{font-size:12.5px;margin-top:6px;color:#344054}.as figcaption code{display:block;margin-top:3px;font-size:10.5px;word-break:break-all;color:#667085;background:none;padding:0}
.hl{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 18px}.hl a{background:#fff;border:1px solid #D0D5DD;border-radius:8px;padding:6px 12px;font-size:13px;text-decoration:none;color:#0B1628}.hl a.on{background:#0B1628;color:#fff;border-color:#0B1628}
.doc{background:#fff;border:1px solid #E4E7EC;border-radius:12px;padding:10px 30px 30px;display:none}.doc.on{display:block}.doc img{max-width:100%;height:auto;border:1px solid #E4E7EC;border-radius:6px}.doc table{border-collapse:collapse;width:100%;font-size:14px;display:block;overflow-x:auto}.doc th,.doc td{border-bottom:1px solid #E4E7EC;padding:7px 9px;text-align:left;vertical-align:top}.doc th{font-size:12px;letter-spacing:.04em;color:#475467}
.doc blockquote{border-left:4px solid #0B1628;background:#F3F6FA;margin:12px 0;padding:6px 16px}
@media(max-width:700px){.doc{padding:6px 14px 20px}.dec{grid-template-columns:30px 1fr}}
.stage{display:flex;align-items:center;justify-content:center;background:#fff;border:1px solid #D0D5DD;border-radius:8px;padding:16px;min-height:60px}.stage.mid{background:#0B1628;border-color:#0B1628}.stage.mist{background:#F3F6FA}.stage.left{justify-content:flex-start}
.grid{display:grid;gap:14px}.g2{grid-template-columns:1fr 1fr}.g3{grid-template-columns:repeat(3,1fr)}.g5{grid-template-columns:repeat(5,1fr)}@media(max-width:800px){.g2,.g3,.g5{grid-template-columns:1fr}}
.sw{display:flex;flex-direction:column;border:1px solid #D0D5DD;border-radius:8px;overflow:hidden;font-size:12px;background:#fff}.sw i{display:block;height:40px}.sw b,.sw span{padding:2px 8px}
.cap,.pill{font-size:12px}.pill{display:inline-flex;gap:6px;align-items:center;padding:2px 9px;border-radius:99px;font-weight:500}.cap{color:#475467;margin:4px 0 0}
.tag{display:inline-block;font:500 10px Sora;letter-spacing:.1em;text-transform:uppercase;padding:2px 7px;border-radius:5px;background:#FFFAEB;color:#93370D}.tag.ok2{background:#ECFDF3;color:#067647}.tag.pend{background:#EFF8FF;color:#175CD3}
.callout{border-left:4px solid #0B1628;background:#F3F6FA;padding:10px 16px;border-radius:0 8px 8px 0;margin:12px 0}
table{border-collapse:collapse}.mono{font-family:"Plex Mono",monospace}
iframe.study{width:100%;height:calc(100vh - 150px);min-height:620px;border:1px solid #D0D5DD;border-radius:10px;background:#fff;margin-top:10px}
.tbl table{width:100%;font-size:13px}.tbl th,.tbl td{border-bottom:1px solid #E4E7EC;padding:6px 8px;text-align:left}
"""

def build(out):
    pages, npages = guideline_pages(); first = True
    doc_tabs = ''.join(f'<div class="doc{" on" if i == 14 else ""}" id="handoff-{i}"><p class="small"><b>#{i} · {d} · {dr}</b></p>{render_handoff(i, r)}</div>' for i, d, dr, t, r in HANDOFFS)
    hl = ''.join(f'<a href="#handoff-{i}" data-doc="{i}" class="{"on" if i == 14 else ""}">{i}. {t}</a>' for i, d, dr, t, r in HANDOFFS)
    tr = trade_tab(); web = website_tab()
    start = f'''<h1>Cardinal identity v1.0.0: review</h1><p class="muted">Final release · 17 December 2026 · everything on this page is in one file; nothing here needs GitHub.</p>
<div class="chips"><span class="c-ok">Identity approved</span><span class="c-ok">RC2 approved as the direction</span><span class="c-ok">Trade is ochre</span><span class="c-ok">Released as 1.0.0</span><span class="c-wait">Procurement name provisional</span><span class="c-wait">Ochre not yet tested on real screens</span></div>
<h2>What changed since RC2</h2>
<div class="card"><p>You approved RC2 with the recommended Trade colour and asked for the final release. <b>The approved identity is unchanged.</b></p>
<ul><li><b>Trade is ochre #8B6A00</b> in every Trade file; olive is retired and appears in no file. Trade is now Approved; Procurement stays Provisional by name only.</li><li><b>New guidance:</b> ochre is the accent closest to a status colour, so it is never used for a warning, and a warning in a Trade screen keeps its own orange, icon and words.</li><li>Version 1.0.0; file names no longer say rc2. RC1 and RC2 are kept in the archive. The Trade comparison is now a decision record in the archive.</li><li><b>31 automated checks pass</b> (29 from RC2 plus two for Trade), including the 100-case lockup boundary check.</li></ul></div>
<h2>Still open</h2>
<div class="card dec"><div class="n">1</div><div><h4>Rollout</h4><p>Public rollout is a separate decision. Strategy to say who owns the sequence and when the five products take 1.0.0.</p></div>
<div class="n">2</div><div><h4>Ochre on real screens</h4><p>Check it beside the warning status on real Trade screens and with colour-blind users. Calculated only so far.</p></div>
<div class="n">3</div><div><h4>Midas HCM &rarr; Cardinal People</h4><p>My assumption in the adoption guide; Strategy to confirm or correct.</p></div>
<div class="n">4</div><div><h4>Website Round 2</h4><p>Awaiting Strategy&rsquo;s review. See the <a href="#website" data-go="1">Website</a> tab. Testing with people is to be done later.</p></div></div>
<h2>Ten-minute review</h2><ol><li><a href="#trade" data-go="1">Trade colour</a>: the decision and the one thing to watch.</li><li><a href="#assets" data-go="1">Assets</a>: the lockup proofs and the eleven variants.</li><li><a href="#guidelines" data-go="1">Guidelines</a>: pages 2 and 8 (status and the ochre guidance) and 12 and 13 (which file to use).</li><li><a href="#website" data-go="1">Website</a>: the Round 2 study.</li></ol>
<h2>Done and not done</h2><div class="card tbl"><table><tr><th>Done</th><th>Not done</th></tr><tr><td>31 of 31 automated checks pass: files, sizes, transparency, geometry identical to the approved artwork, palette contrast, PDFs, templates, Trade colour, placeholder and confidentiality scans. Rebuilt twice with the same result apart from timestamps. Trade lockup and icon and the guidelines pages looked at by eye.</td><td>Printer proofs and CMYK; real phones; Microsoft Office and real email clients; testing with colour-blind users; trademark and domain clearance (Strategy).</td></tr></table></div>
<p class="small">The five product repositories have not been changed. Rollout is not authorised by this release.</p>'''
    files = '''<h2>Where each file lives</h2><p class="muted">For the record, if you ever need the repository. Repository <code>bnganyi/cardinal</code>, branch <code>claude/confident-pascal-8v1gga</code>.</p>
<div class="card tbl"><table><tr><th>What</th><th>Path</th></tr><tr><td>Release 1.0.0 (assets, templates, palette, manifest, checks)</td><td><code>brand/cardinal-identity/v1.0/</code></td></tr><tr><td>Guidelines PDF and editable HTML</td><td><code>brand/cardinal-identity/v1.0/guidelines/</code></td></tr><tr><td>One-file download of the library</td><td><code>brand/cardinal-identity/downloads/Cardinal_Brand_Assets_v1.0.0.zip</code></td></tr><tr><td>Trade colour decision record, RC1 and RC2</td><td><code>brand/cardinal-identity/archive/</code></td></tr><tr><td>Website study, Round 2 (and Round 1)</td><td><code>website/design/round-2/index.html</code></td></tr><tr><td>Handoffs, in order</td><td><code>docs/handoffs/README.md</code> (index), folders <code>20261216/</code> and <code>20261217/</code></td></tr><tr><td>RC1, kept for comparison</td><td><code>brand/cardinal-identity/archive/rc1/</code> and <code>downloads/Cardinal_Brand_Assets_v1.0.0-rc1.zip</code></td></tr><tr><td>Earlier rounds</td><td><code>brand/cardinal-identity/round-2/</code>, <code>round-3/</code>, and the Round 1 review</td></tr><tr><td>Rebuild everything</td><td><code>brand/cardinal-identity/source/release/make_release.py</code></td></tr></table></div>'''
    page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cardinal identity v1.0.0: review</title><style>{FONTS}{CSS}</style></head><body>
<header class="top"><b>CARDINAL</b><a href="#start" class="on">Start here</a><a href="#trade">Trade colour</a><a href="#guidelines">Guidelines</a><a href="#assets">Assets</a><a href="#website">Website</a><a href="#handoffs">Handoffs</a><a href="#files">Files</a></header>
<main><section class="tab on" id="t-start">{start}</section>
<section class="tab" id="t-trade"><h1>Trade colour</h1><p class="muted">Decided: ochre.</p>{tr}</section>
<section class="tab" id="t-guidelines"><h1>Brand guidelines v1.0</h1><p class="muted">{npages} pages, shown as pictures. The searchable PDF was sent to you separately and is in the library.</p>{pages}</section>
<section class="tab" id="t-assets"><h1>Assets</h1><p class="muted">Previews of what is in the library (478 files). The one provisional item, the Procurement name, is marked.</p>{assets_html()}</section>
<section class="tab" id="t-website">{web}</section>
<section class="tab" id="t-handoffs"><h1>Handoffs, in order</h1><p class="muted">Fourteen messages between Strategy, Design and the owner. 14 is the current identity state; 13 is the current website state. Pictures appear in 7, 9 and 13.</p><div class="hl">{hl}</div>{doc_tabs}</section>
<section class="tab" id="t-files">{files}</section></main>
<script>
const tabs=['start','trade','guidelines','assets','website','handoffs','files'];
function show(h){{h=(h||'#start').slice(1);let doc=null;if(h.startsWith('handoff-')){{doc=h.slice(8);h='handoffs'}}if(!tabs.includes(h))h='start';
 document.querySelectorAll('.tab').forEach(e=>e.classList.toggle('on',e.id==='t-'+h));document.querySelectorAll('header.top a').forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+h));
 if(doc){{document.querySelectorAll('.doc').forEach(e=>e.classList.toggle('on',e.id==='handoff-'+doc));document.querySelectorAll('.hl a').forEach(a=>a.classList.toggle('on',a.dataset.doc===doc))}}window.scrollTo(0,0)}}
document.addEventListener('click',e=>{{const a=e.target.closest('a[href^="#"]');if(!a)return;e.preventDefault();history.replaceState(null,'',a.getAttribute('href'));show(a.getAttribute('href'))}});
window.addEventListener('hashchange',()=>show(location.hash));
show(location.hash);
</script></body></html>'''
    write(out, page); print(f'{os.path.getsize(out)/1e6:.1f} MB')

if __name__ == '__main__': build(sys.argv[1])
