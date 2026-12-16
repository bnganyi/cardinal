"""Print artwork PDFs, business card, letterhead and email signature. Imported by make_release.py after the stage-1 build."""
from assets import *
import assets as A
from rel_css import FONTS

def html_page(body, css, title='Cardinal'):
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><style>{FONTS}\n*{{box-sizing:border-box}}html,body{{margin:0;padding:0}}body{{font-family:Inter,sans-serif;color:{MID};-webkit-print-color-adjust:exact;print-color-adjust:exact}}{css}</style></head><body>{body}</body></html>'

def pdf_job(html_path, out):
    A.JOBS.append(dict(type='pdf', html=html_path, out=out))

STAGE = os.path.join(HERE, '_stage')   # scratch HTML for PDF rendering (git-ignored)

def build_print():
    G = 'print'; os.makedirs(STAGE, exist_ok=True)
    X = final_word().H
    items = []
    items.append(('wordmark-full-colour', wm('a1', pad=X), '#FFFFFF', 'Wordmark, full colour on white'))
    items.append(('wordmark-midnight', wm('mono', MID, pad=X), '#FFFFFF', 'Wordmark, one colour Midnight'))
    items.append(('wordmark-black', wm('mono', '#000000', pad=X), '#FFFFFF', 'Wordmark, one colour black (black-only print)'))
    items.append(('wordmark-reversed-on-midnight', wm('a1', WHITE, DK, pad=X), MID, 'Wordmark reversed on Midnight (shown with its Midnight panel)'))
    for k, label, cat, c in PRODUCTS:
        svg, W, H = lockup(k)
        st = 'Provisional' if k in ('trade', 'procurement') else 'Approved'
        wide = svg.replace(f'viewBox="0 0 {f(W)} {f(H)}"', f'viewBox="{-X:.2f} {-X:.2f} {f(W+2*X)} {f(H+2*X)}"')
        items.append((f'lockup-{k}-full-colour', wide, '#FFFFFF', f'CARDINAL {label} lockup, full colour', st))
    for it in items:
        slug, svg, bg, purpose = it[:4]; st = it[4] if len(it) > 4 else 'Approved'
        ar = aspect(svg); wmm = 120; hmm = wmm / ar
        html = html_page(f'<div class="p"><div class="s">{svg}</div></div>', f'@page{{size:{wmm}mm {hmm:.2f}mm;margin:0}}.p{{width:{wmm}mm;height:{hmm:.2f}mm;background:{bg}}}.s,.s svg{{display:block;width:100%;height:100%}}')
        hp = os.path.join(STAGE, f'{slug}.html'); write(hp, html)
        out = os.path.join(R, G, 'pdf', f'cardinal-{slug}.pdf'); pdf_job(hp, out)
        reg(f'{G}/pdf/cardinal-{slug}.pdf', f'{purpose}. Vector PDF with the clear space (X) built in; scale freely. RGB values: a printer converts to CMYK or spot.', 'White page' if bg == '#FFFFFF' else 'Midnight panel', 'vector, 120 mm artboard', st, 'print_email.build_print', 'No physical proof checked. CMYK conversion pending the printer.' + (' ' + PROV_TRADE if 'trade' in slug else '') + (' ' + PROV_PROC if 'procurement' in slug else ''), G)
    # business card: 85 x 55 trim, 3 mm bleed -> 91 x 61
    B = 3; TW, TH = 85, 55; PW, PH = TW + 2 * B, TH + 2 * B
    front = (f'<div class="pg" style="background:{MID}"><div class="fw">{wm("a1", WHITE, DK)}</div></div>')
    mk = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{corp_a_svg("#EEF1F6", None, "mono", 1.0)}</svg>'
    back = (f'<div class="pg" style="background:#fff"><div class="mk">{mk}</div>'
            f'<div class="bd"><b>[Full name]</b><span>[Job title]</span><p>[name@your-domain]<br>[+country code number]<br>[Street address, city, country]</p></div>'
            f'<div class="bw">{wm("a1")}</div></div>')
    css = (f'@page{{size:{PW}mm {PH}mm;margin:0}}.pg{{width:{PW}mm;height:{PH}mm;position:relative;overflow:hidden;break-after:page}}.pg:last-child{{break-after:auto}}'
           f'.fw{{position:absolute;left:{B+TW*0.27:.2f}mm;top:{B+TH/2-3.2:.2f}mm;width:{TW*0.46:.2f}mm}}.fw svg,.bw svg{{display:block;width:100%;height:auto}}'
           f'.mk{{position:absolute;right:{B-6}mm;top:{B+2}mm;width:{TH*0.9:.1f}mm;opacity:1}}.mk svg{{display:block;width:100%}}'
           f'.bd{{position:absolute;left:{B+6}mm;top:{B+7}mm;font-size:6.2pt;line-height:1.5;color:#475467}}.bd b{{display:block;font:500 9pt Sora,sans-serif;color:{MID};margin-bottom:.6mm}}.bd span{{display:block;font-size:6.6pt;color:{MID};margin-bottom:3.2mm}}.bd p{{margin:0}}'
           f'.bw{{position:absolute;left:{B+6}mm;bottom:{B+6}mm;width:22mm}}')
    hp = os.path.join(STAGE, 'business-card.html'); write(hp, html_page(front + back, css, 'Cardinal business card'))
    pdf_job(hp, os.path.join(R, G, 'cardinal-business-card-85x55-bleed3.pdf'))
    reg(f'{G}/cardinal-business-card-85x55-bleed3.pdf', 'Business card, 85 \u00d7 55 mm trim with 3 mm bleed (91 \u00d7 61 mm page). Page 1 front, page 2 back.', 'Print', '91 \u00d7 61 mm with bleed', 'Placeholder content', 'print_email.build_print', 'All personal and contact details are bracketed placeholders. Fonts embedded. No crop marks (the printer\u2019s imposition adds them). RGB source; CMYK conversion and a physical proof are pending.', G)
    # letterhead A4
    foot = '[Registered legal name \u2013 confirm before use] \u00b7 [Registration number] \u00b7 [Registered address] \u00b7 [website]'
    lh = (f'<div class="a4"><div class="h">{wm("a1")}</div><div class="rule"></div><div class="body"><p class="d">[Date]</p><p>[Recipient name]<br>[Recipient organisation]<br>[Address]</p><p><b>[Subject line]</b></p><p>Dear [name],</p><p>[Body text. Inter Regular, 10 pt on 15 pt, Midnight on white. Keep the first-A crimson to the wordmark; letters carry no other red.]</p><p>Yours sincerely,</p><p style="margin-top:14mm">[Signatory]<br>[Title]</p></div><div class="ft">{foot}</div></div>')
    css = (f'@page{{size:A4;margin:0}}.a4{{width:210mm;height:297mm;position:relative;background:#fff}}.h{{position:absolute;left:25mm;top:20mm;width:44mm}}.h svg{{display:block;width:100%;height:auto}}'
           f'.rule{{position:absolute;left:25mm;right:25mm;top:34mm;border-top:.25mm solid #D0D5DD}}.body{{position:absolute;left:25mm;right:25mm;top:44mm;font-size:10pt;line-height:1.5}}.body p{{margin:0 0 5mm}}.d{{color:#475467}}'
           f'.ft{{position:absolute;left:25mm;right:25mm;bottom:14mm;font-size:6.8pt;color:#475467;border-top:.25mm solid #D0D5DD;padding-top:2.4mm}}')
    hp = os.path.join(STAGE, 'letterhead.html'); write(hp, html_page(lh, css, 'Cardinal letterhead'))
    pdf_job(hp, os.path.join(R, G, 'cardinal-letterhead-A4.pdf'))
    reg(f'{G}/cardinal-letterhead-A4.pdf', 'Letterhead, A4, with a sample letter body. Wordmark 44 mm wide, top left at 25 mm margins.', 'Print or PDF', 'A4', 'Placeholder content', 'print_email.build_print', 'Footer legal line is a placeholder: verify the exact registered name before use; Cardinal ICT is reserved for legal contexts. No physical proof checked.', G)

def build_email():
    G = 'email'; S = 'print_email.build_email'
    wmsvg = wm('a1')
    for scale, w in ((2, 300), (3, 450)):
        png(wmsvg, f'{G}/images/cardinal-email-wordmark@{scale}x.png', w, round(w / aspect(wmsvg)), f'Wordmark for the email signature, displayed at 150 px wide (@{scale}x). Transparent.', 'Light', source=S, group=G)
    # on-white version: opaque background so it also survives dark-mode inversion
    w = 300; h = round(w / aspect(wmsvg)); pad = 14
    onw = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#fff"/><g transform="scale({w/ (final_word().W):.5f})">{treated(final_word(), "a1", MID, CRIM)}</g></svg>'
    png(onw, f'{G}/images/cardinal-email-wordmark-on-white@2x.png', w, h, 'Wordmark on an opaque white background for the email signature (readable if a client inverts colours).', 'White (opaque)', source=S, group=G, opaque=True)
    ph = dict(name='[Full name]', title='[Job title]', phone='[+country code number]', mail='[name@your-domain]', web='[website]', legal='[Registered legal name \u2013 confirm before use]')
    td = 'style="padding:0;font-family:Arial,Helvetica,sans-serif;"'
    html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Cardinal email signature (release candidate)</title></head>
<body style="margin:16px;font-family:Arial,Helvetica,sans-serif;">
<!-- Cardinal email signature v{VERSION}. Placeholders are in [square brackets]. Replace every one before use. Host the image on your own server or let your mail client upload it. -->
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;font-family:Arial,Helvetica,sans-serif;color:{MID};">
 <tr><td width="3" style="width:3px;background:{MID};padding:0;font-size:0;line-height:0;">&nbsp;</td>
  <td style="padding:0 0 0 14px;">
   <div style="font-family:Arial,Helvetica,sans-serif;font-size:15px;line-height:20px;font-weight:bold;color:{MID};">{ph['name']}</div>
   <div style="font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:18px;color:#475467;">{ph['title']}</div>
   <div style="padding:10px 0 9px 0;"><img src="images/cardinal-email-wordmark-on-white@2x.png" width="150" alt="Cardinal" style="display:block;border:0;outline:none;height:auto;width:150px;"></div>
   <div style="font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:18px;color:{MID};">{ph['phone']} &nbsp;|&nbsp; <a href="mailto:{ph['mail']}" style="color:{MID};text-decoration:none;">{ph['mail']}</a><br>{ph['web']}</div>
   <div style="font-family:Arial,Helvetica,sans-serif;font-size:10px;line-height:15px;color:#667085;padding-top:6px;">{ph['legal']}</div>
  </td></tr></table>
</body></html>'''
    put(f'{G}/cardinal-email-signature.html', html, purpose='Email signature: tables and inline styles only, Arial/Helvetica (the clients\u2019 own font), wordmark image 150 px wide at 2x. Open in a browser, copy, paste into the mail client\u2019s signature editor.', background='White', size='html', status='Placeholder content', source=S, note='Every [bracketed] item is a placeholder. The legal line must carry the verified registered name.', group=G)
    txt = f"{ph['name']}\n{ph['title']}\nCardinal\n{ph['phone']} | {ph['mail']}\n{ph['web']}\n{ph['legal']}\n"
    put(f'{G}/cardinal-email-signature.txt', txt, purpose='Plain-text fallback for clients and replies that strip images and HTML.', background='n/a', size='text', status='Placeholder content', source=S, note='Placeholders in [square brackets].', group=G)
    A.JOBS.append(dict(type='shot', html=os.path.join(R, G, 'cardinal-email-signature.html'), out=os.path.join(STAGE, 'email-preview.png'), w=520, h=240))
