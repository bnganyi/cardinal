"""Round 2, part 2: colour. Red shades, six palette families on identical applications, operational status."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from r2_logo import *

LEAD = 'W2'   # every colour comparison uses the same lettering (B's Sora, with the pin A) so that only colour changes

def st_icon(kind, c, s=10):
    p = {
        'success': '<path d="M3.2 8.4l3 3 6.6-6.8" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
        'warning': '<path d="M8 2.6l6 10.6H2z" fill="none" stroke="{c}" stroke-width="1.8" stroke-linejoin="round"/><path d="M8 6.8v2.8M8 11.3v.2" stroke="{c}" stroke-width="1.8" stroke-linecap="round"/>',
        'error': '<circle cx="8" cy="8" r="6.2" fill="none" stroke="{c}" stroke-width="1.8"/><path d="M5.6 5.6l4.8 4.8M10.4 5.6l-4.8 4.8" stroke="{c}" stroke-width="1.8" stroke-linecap="round"/>',
        'info': '<circle cx="8" cy="8" r="6.2" fill="none" stroke="{c}" stroke-width="1.8"/><path d="M8 7.2v4M8 4.8v.2" stroke="{c}" stroke-width="1.9" stroke-linecap="round"/>',
    }[kind].format(c=c)
    return f'<svg viewBox="0 0 16 16" width="{s}" height="{s}" aria-hidden="true">{p}</svg>'

def pill(kind, label=None):
    s = STATUS[kind]
    return f'<span class="pill" style="background:{s["bg"]};color:{s["tx"]}">{st_icon(kind, s["c"])}{label or s["label"]}</span>'

# ---------------------------------------------------------------- red shades
def reds_section():
    out = '<div class="reds">'
    for name, hx, note in REDS:
        pin = wsvg(LEAD, WHITE, hx, h=15)
        out += (f'<div class="red"><div class="a" style="background:{hx};display:grid;place-items:center;color:#fff;font:600 1.4rem Sora">Aa</div>'
                f'<div class="b">{pin}</div><div class="c"><b>{name}</b><code>{hx}</code><dl>'
                f'<dt>Hue</dt><dd>{hue(hx):.0f}\u00b0</dd><dt>On white</dt><dd>{contrast(hx, WHITE):.2f}:1</dd><dt>On Midnight</dt><dd>{contrast(hx, "#0B1628"):.2f}:1</dd>'
                f'<dt>\u0394E from error red</dt><dd>{dE(hx, STATUS["error"]["c"]):.0f}</dd></dl><p class="small" style="margin:.5rem 0 0">{note}</p></div></div>')
    return out + '</div>'

# ---------------------------------------------------------------- applications
def logo_tiles(p):
    lt = wsvg(LEAD, p['pri'], p['sig'], w=250)
    dk = wsvg(LEAD, WHITE, p['sig_dark'], w=250)
    ic1 = tile_svg(lambda fg: lam(fg, p['sig_dark']), p['pri'], WHITE, 58)
    ic2 = tile_svg(lambda fg: lam(fg, WHITE), p['sig'], WHITE, 58)
    ic3 = tile_svg(lambda fg: lam(fg, p['sig']), p['surf'], p['pri'], 58)
    return (f'<div class="lg2"><div class="lgt" style="background:{p["surf"]}">{lt}</div><div class="lgt" style="background:{p["pri"]}">{dk}</div></div>'
            f'<div class="iconrow">{ic1}{ic2}{ic3}<span class="small">Compact mark on primary, on signature, on surface</span></div>')

def web_pair(p):
    nav_l = lambda bg, fg, acc, cta_bg, cta_fg: (
        f'<div class="nav" style="background:{bg};color:{fg};--sec:{p["sec"] if bg != p["sig"] else "#fff"}">{wsvg(LEAD, fg, acc, h=10)}<span style="margin-left:.8rem">Products</span><span>Solutions</span><span>Resources</span><span>Company</span><i class="sp"></i>'
        f'<b style="background:{cta_bg};color:{cta_fg}">Book a demonstration</b></div>')
    # restrained: signature only as the pin, one kicker and a rule
    a = (f'<div class="web">{nav_l(WHITE, p["pri"], p["sig"], p["pri"], WHITE)}'
         f'<div class="hero" style="background:{p["surf"]};color:{p["pri"]}"><small style="color:{p["sig"] if contrast(p["sig"], p["surf"]) >= 4.5 else p["pri"]}">Software for African organisations</small>'
         f'<h5>Run with confidence.</h5><p>Software for the people, money and operations of African organisations, built around the way you work.</p>'
         f'<div class="btns"><b style="background:{p["pri"]};color:#fff">Explore the products</b><b class="ln">Talk to us</b></div></div></div>')
    # bold: signature as the field
    b = (f'<div class="web">{nav_l(p["sig"], WHITE, p["pri"], WHITE, p["sig"] if contrast(p["sig"], WHITE) >= 4.5 else p["pri"])}'
         f'<div class="hero" style="background:{p["sig"]};color:#fff"><small style="opacity:.85">Software for African organisations</small>'
         f'<h5>Run with confidence.</h5><p>Software for the people, money and operations of African organisations, built around the way you work.</p>'
         f'<div class="btns"><b style="background:#fff;color:{p["pri"]}">Explore the products</b><b class="ln">Talk to us</b></div></div></div>')
    return f'<p class="mode">Website: restrained accent</p>{a}<p class="mode" style="margin-top:.7rem">Website: substantial signature colour</p>{b}'

def stationery(p):
    front = (f'<div class="bcard" style="background:{p["pri"]}">{wsvg(LEAD, WHITE, p["sig_dark"], w=108)}</div>')
    back = (f'<div class="bcard back" style="background:#fff;color:{p["pri"]}"><div>{wsvg(LEAD, p["pri"], p["sig"], w=62)}</div>'
            f'<p><b>Amani Njeri</b><br>Customer Partnerships<br><span style="color:{p["sec"]}">amani@cardinal.example<br>+254 700 000 000</span></p><i class="ln" style="background:{p["sig"]}"></i></div>')
    lh = (f'<div class="lhd">{wsvg(LEAD, p["pri"], p["sig"], w=70)}<i style="margin-top:.5rem;width:70%"></i><i style="width:90%"></i><i style="width:84%"></i><i style="width:92%"></i><i style="width:40%"></i>'
          f'<span class="ft" style="background:{p["sig"]}"></span></div>')
    return f'<div class="card2">{front}{back}</div>', f'<p class="mode">Letterhead</p><div style="width:50%">{lh}</div>'

def ui(p, mode='X'):
    """Product screen. X: the signature drives buttons, selection and charts. Y: signature stays out of the product."""
    act = p['sig'] if mode == 'X' else p['pri']
    sel = p['sig_dark'] if mode == 'X' else WHITE
    bars = [38, 52, 44, 64, 58, 72, 66]
    chart = ''.join(f'<i style="height:{h}%;background:{act if i == 6 else p["sec"]}"></i>' for i, h in enumerate(bars)) if mode == 'X' else \
            ''.join(f'<i style="height:{h}%;background:{p["pri"] if i == 6 else "#98A2B3"}"></i>' for i, h in enumerate(bars))
    s = STATUS
    kp = ''.join(f'<div style="background:{s[k]["bg"]};border-color:{s[k]["c"]}33;color:{s[k]["tx"]}"><b>{n}</b><small style="display:flex;gap:.25rem;align-items:center">{st_icon(k, s[k]["c"], 9)}{s[k]["label"]}</small></div>'
                 for k, n in (('success', 128), ('warning', 7), ('error', 3)))
    rows = ''.join(f'<div class="tr"><span>{r}</span><span>{a}</span><span>{pill(k)}</span></div>' for r, a, k in
                   (('PAY-20418', '12,400.00', 'success'), ('PAY-20419', '3,150.00', 'warning'), ('PAY-20421', '860.00', 'error'), ('PAY-20422', '5,000.00', 'info')))
    return (f'<div class="ui"><div class="top2" style="background:{p["pri"]};color:#fff">{wsvg(LEAD, WHITE, p["sig_dark"], h=9)}<nav><span>Payments</span><span class="on" style="border-color:{sel}">Reconciliation</span><span>Reports</span></nav></div>'
            f'<div class="body"><h6>Reconciliation <em>Connect \u00b7 today</em><i class="sp"></i><b style="background:{act};color:#fff;font:600 .6rem Inter;padding:.34rem .7rem;border-radius:6px">Review matched</b></h6>'
            f'<div class="kp">{kp}</div><div class="ch2">{chart}</div><div class="tb"><div class="tr"><span>Reference</span><span>Amount</span><span>Status</span></div>{rows}</div>'
            f'<div class="acts"><b style="background:{act};color:#fff">Review matched</b><b class="sec">Retry failed</b><b style="background:{s["error"]["c"]};color:#fff">Reverse payment</b></div></div></div>')

def pal_card(p):
    chips = ''.join(f'<span class="chip"><i style="background:{p[k]}"></i>{lab}</span>' for k, lab in (('pri', 'Primary'), ('sig', 'Signature'), ('sec', 'Secondary'), ('surf', 'Surface')))
    return (f'<article class="pal" id="pal-{p["n"]}"><header><b>{p["n"]} \u00b7 {p["name"]}</b><span>{p["note"]}</span><div class="chips">{chips}</div></header>'
            f'<div class="pg"><div class="col">{logo_tiles(p)}<p class="mode">Business cards</p>{stationery(p)[0]}<div><p class="mode">Product screen, signature used for actions</p>{ui(p, "X")}</div></div><div class="col">{web_pair(p)}{stationery(p)[1]}</div></div></article>')

def palettes_section(): return '<div class="pals">' + ''.join(pal_card(p) for p in FAMS) + '</div>'

# ---------------------------------------------------------------- numbers
def pc(v, lim, large=False):
    cls = 'pass' if v >= lim else ('mid' if v >= 3 else 'fail')
    return f'<td class="num {cls}">{v:.2f}</td>'

def contrast_table():
    rows = ''
    for p in FAMS:
        nearest = min(STATUS, key=lambda k: hdist(p['sig'], STATUS[k]['c']))
        hd = hdist(p['sig'], STATUS[nearest]['c'])
        rows += (f'<tr><td><span class="sw2" style="background:{p["pri"]}"><i style="background:{p["sig"]}"></i></span>{p["n"]} \u00b7 {p["name"]}</td>'
                 + pc(contrast(p['sig'], WHITE), 4.5) + pc(contrast(WHITE, p['sig']), 4.5)
                 + f'<td class="num"><span class="{"pass" if contrast(p["sig"], p["pri"]) >= 3 else "fail"}">{contrast(p["sig"], p["pri"]):.2f}</span> \u2192 <span class="pass">{contrast(p["sig_dark"], p["pri"]):.2f}</span><small>lifted to {p["sig_dark"]}</small></td>'
                 + f'<td class="num">{hue(p["sig"]):.0f}\u00b0</td><td class="num {"fail" if hd < 25 else ("mid" if hd < 45 else "pass")}">{hd:.0f}\u00b0<small>nearest: {nearest}</small></td></tr>')
    return ('<div class="tblw"><table class="tbl ctr"><thead><tr><th>Palette</th><th>Signature on white<small>text and graphics, needs 4.5 / 3</small></th><th>White on signature<small>button text, needs 4.5</small></th>'
            '<th>Signature on primary<small>graphics, needs 3: as drawn \u2192 lifted</small></th><th>Hue</th><th>Hue distance to the nearest status colour<small>under 25\u00b0 is a collision risk</small></th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')

def status_strip():
    s = STATUS
    desc = {'error': 'Failed payment, arrears, rejected request', 'warning': 'Needs a person to look', 'success': 'Matched, paid, complete', 'info': 'Pending, informational'}
    out = ''
    for k in ('error', 'warning', 'success', 'info'):
        out += (f'<div class="stc" style="background:{s[k]["bg"]};border-color:{s[k]["c"]}55;color:{s[k]["tx"]}"><b>{st_icon(k, s[k]["c"], 15)}{s[k]["label"]}</b><small>{desc[k]}</small>'
                f'<small style="margin-top:.5rem"><code style="background:none;padding:0;color:inherit">{s[k]["c"]}</code></small></div>')
    return f'<div class="sts">{out}</div>'

def rules_compare():
    """Same screen, rule X (signature in the product) against rule Y (signature stays on identity surfaces), for the red and the cobalt palette."""
    out = ''
    for n in (1, 3):
        p = FAMS[n - 1]
        out += (f'<div class="g2"><div><p class="mode">{p["name"]}: signature drives the product</p>{ui(p, "X")}</div>'
                f'<div><p class="mode">{p["name"]}: signature stays on identity surfaces</p>{ui(p, "Y")}</div></div>')
    return out
