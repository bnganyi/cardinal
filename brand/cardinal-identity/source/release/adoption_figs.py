"""Before and after specimens for the adoption guide. Run after the release is built:  python3 adoption_figs.py
The 'before' side redraws the retired Midas Payments identity (read from the Payments repository, read-only) as an illustrative reconstruction, not a screenshot."""
import re, shutil
from assets import *
import assets as A
from assets import lockup, icon_svg, svg_sized
from rel_css import FONTS, BASE
from r3_ui import phone_signin

OUT = os.path.abspath(os.path.join(R, '..', '..', '..', 'docs', 'handoffs', '20261217', 'images-v1'))
LEG = '/home/user/midas_payments/client/src/ds/bundle.js'
WM_D = re.search(r"var WM_D = '([^']+)'", open(LEG).read()).group(1)
def legacy_logo(h=26, color='#14181F'):
    mark = f'<svg viewBox="0 0 64 64" height="{h}" style="display:block"><polyline points="12,46 12,10 32,32 52,10 52,46" fill="none" stroke="{color}" stroke-width="6" stroke-miterlimit="10"/><rect x="5" y="53" width="54" height="6" fill="#0B5FFF"/></svg>'
    name = f'<svg viewBox="80 0 157.6 64" height="{h}" style="display:block"><path d="{WM_D}" fill="{color}"/></svg>'
    return f'<span style="display:inline-flex;gap:{h*0.25:.0f}px;align-items:center">{mark}{name}</span>'
def legacy_fav(s=16): return f'<svg viewBox="0 0 64 64" width="{s}" height="{s}"><polyline points="12,46 12,10 32,32 52,10 52,46" fill="none" stroke="#14181F" stroke-width="7"/><rect x="5" y="53" width="54" height="6" fill="#0B5FFF"/></svg>'
def lk(k, h=22, dark=False, neutral=True):
    svg, W, H = lockup(k, 'dark' if dark else 'light', neutral=neutral); return svg_sized(svg, round(h * W / H), h)
def tab(fav, title): return f'<div class="tabs"><div class="tab">{fav}<span>{title}</span></div></div>'
def header(logo): return f'<div class="hd">{logo}<span class="grow"></span><span class="av">[AB]</span></div>'
def skeleton(): return '<div class="sk"><i style="width:34%"></i><i style="width:92%"></i><i style="width:80%"></i><i style="width:86%"></i></div>'
CSS = """
body{margin:0;background:#fff;font-family:Inter,sans-serif;color:#101828} .wrap{padding:24px;width:1240px}
.row{display:grid;grid-template-columns:1fr 1fr;gap:24px} .pn{border:1px solid #D0D5DD;border-radius:10px;overflow:hidden;background:#fff}
.lab{font:600 11px Sora;letter-spacing:.16em;text-transform:uppercase;padding:10px 14px;background:#F2F4F7;color:#475467;display:flex;justify-content:space-between}.lab b{color:#B42318}.lab.a b{color:#067647}
.tabs{background:#DDE1E7;padding:8px 10px 0}.tab{display:inline-flex;gap:8px;align-items:center;background:#fff;padding:7px 14px;border-radius:8px 8px 0 0;font:12px Inter}
.hd{display:flex;align-items:center;padding:14px 18px;border-bottom:1px solid #E4E7EC}.grow{flex:1}.av{font:600 11px Inter;width:30px;height:30px;border-radius:50%;background:#EEF1F6;display:flex;align-items:center;justify-content:center;color:#0B1628}
.sk{padding:22px 18px}.sk i{display:block;height:11px;border-radius:5px;background:#EEF1F6;margin-bottom:12px}
.card{margin:22px auto;width:340px;border:1px solid #E4E7EC;border-radius:12px;padding:26px 26px 22px;box-shadow:0 6px 18px rgba(16,24,40,.06)} .card h4{font:500 20px Sora;margin:20px 0 14px;color:#0B1628}
.fld{border:1px solid #D0D5DD;border-radius:8px;padding:10px 12px;font-size:13px;color:#667085;margin-bottom:10px}.btnp{background:#0B1628;color:#fff;text-align:center;padding:11px;border-radius:8px;font:500 13px Inter;margin-top:6px}
.small{font-size:11px;color:#667085;margin-top:12px;text-align:center}
.doc{padding:26px 28px;min-height:330px;position:relative} .doc h5{font:500 22px Sora;margin:34px 0 4px;color:#0B1628} .doc p{margin:0;color:#475467;font-size:12px}
.tbl{margin-top:18px;border-top:1px solid #D0D5DD;font-size:11.5px}.tbl div{display:flex;justify-content:space-between;padding:7px 0;border-bottom:1px solid #EEF1F6}
.foot{position:absolute;left:28px;right:28px;bottom:16px;font-size:10px;color:#667085;border-top:1px solid #D0D5DD;padding-top:8px}
.mail{padding:20px 24px;font-size:13px;line-height:1.55}.mail .sub{color:#475467;font-size:11.5px;margin-bottom:14px}
"""
def page(body): return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{FONTS}{CSS}</style></head><body><div class="wrap">{body}</div></body></html>'
def panel(label, tone, inner, sel=''): return f'<div class="pn"><div class="lab {"a" if tone == "a" else ""}"><span>{label}</span><b>{"AFTER" if tone == "a" else "BEFORE"}</b></div>{inner}</div>'

def f1():
    b = panel('Legacy, retired', 'b', tab(legacy_fav(), 'Midas Payments') + header(legacy_logo(24)) + skeleton())
    a = panel('Cardinal Connect', 'a', tab(svg_sized(icon_svg('connect'), 16, 16), 'Cardinal Connect') + header(lk("connect", 15)) + skeleton())
    return page(f'<div class="row">{b}{a}</div>'), '<p></p>'
def f2():
    fld = '<div class="fld">[Email address]</div><div class="fld">[Password]</div>'
    b = panel('Legacy, retired', 'b', f'<div class="card">{legacy_logo(30)}<h4>Sign in</h4>{fld}<div class="btnp" style="background:#0B7D4F">Sign in</div><div class="small">Midas Payments</div></div>')
    a = panel('Cardinal Connect', 'a', f'<div class="card">{lk("connect", 16)}<h4>Sign in</h4>{fld}<div class="btnp">Sign in</div><div class="small">Cardinal Connect</div></div>')
    return page(f'<div class="row">{b}{a}</div>')
def f3():
    rows = '<div><span>[Reference]</span><span>[Amount]</span></div>' * 3
    bd = f'<div class="doc">{legacy_logo(22)}<h5>[Document title]</h5><p>[Organisation name] \u00b7 [Period]</p><div class="tbl">{rows}</div><div class="foot">Midas Payments</div></div>'
    ad = f'<div class="doc"><div style="display:flex;align-items:center;gap:12px">{lk("connect", 16, neutral=False)}</div><div style="height:3px;background:#4F3FC9;width:44px;margin-top:18px"></div><h5 style="margin-top:14px">[Document title]</h5><p>[Organisation name] \u00b7 [Period]</p><div class="tbl">{rows}</div><div class="foot">[Registered legal name \u2013 confirm before use] \u00b7 [website]</div></div>'
    mb = f'<div class="mail"><div class="sub">From: Midas Payments</div><div>{legacy_logo(20)}</div><p>[Notification text. The content of Connect’s outbound messages is for the Connect team to confirm.]</p></div>'
    ma = f'<div class="mail"><div class="sub">From: Cardinal Connect</div><div>{lk("connect", 14, neutral=False)}</div><p>[Notification text. The content of Connect’s outbound messages is for the Connect team to confirm.]</p></div>'
    return page(f'<div class="row">{panel("Outbound document, legacy", "b", bd)}{panel("Outbound document, Cardinal Connect", "a", ad)}</div><div class="row" style="margin-top:24px">{panel("Email notification, legacy", "b", mb)}{panel("Email notification, Cardinal Connect", "a", ma)}</div>')

def main():
    os.makedirs(OUT, exist_ok=True); st = os.path.join(HERE, '_stage'); jobs = []
    for nm, html, h in (('01-browser-tab-and-header-before-after', f1()[0], 330), ('02-sign-in-before-after', f2(), 470), ('03-document-and-email-before-after', f3(), 880)):
        hp = os.path.join(st, nm + '.html'); write(hp, html); jobs.append(dict(type='shot', html=hp, out=os.path.join(OUT, nm + '.png'), w=1290, h=h, sel='.wrap'))
    json.dump(jobs, open(os.path.join(HERE, '_jobs_adopt.json'), 'w'))
    r = subprocess.run(['node', os.path.join(HERE, 'render.js'), os.path.join(HERE, '_jobs_adopt.json')], env=NODE_ENV, capture_output=True, text=True); print(r.stdout, r.stderr[-400:]); os.remove(os.path.join(HERE, '_jobs_adopt.json'))
    g = os.path.join(R, 'guidelines', 'figures')
    for src, dst in (('accord-placements.png', '04-accord-across-its-placements.png'), ('status-three-together.png', '05-connect-review-matched-failed-reverse-payment.png'), ('installed-apps.png', '06-installed-apps-beside-the-corporate-a.png')):
        shutil.copy(os.path.join(g, src), os.path.join(OUT, dst))
    print(os.listdir(OUT))
if __name__ == '__main__': main()
