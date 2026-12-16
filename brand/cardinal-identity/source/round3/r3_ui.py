"""Round 3: product interface proofs (Connect) and shared UI atoms. Midnight drives actions; status colours stay independent."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from r3_products import *

MIST = '#F3F6FA'; GREY = '#475467'; LINE = '#E4E7EC'
ERR = STATUS['error']['c']

def st_icon(kind, c, s=12):
    p = {
        'success': '<path d="M3.2 8.4l3 3 6.6-6.8" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
        'warning': '<path d="M8 2.6l6 10.6H2z" fill="none" stroke="{c}" stroke-width="1.8" stroke-linejoin="round"/><path d="M8 6.8v2.8M8 11.3v.2" stroke="{c}" stroke-width="1.8" stroke-linecap="round"/>',
        'error': '<circle cx="8" cy="8" r="6.2" fill="none" stroke="{c}" stroke-width="1.8"/><path d="M5.6 5.6l4.8 4.8M10.4 5.6l-4.8 4.8" stroke="{c}" stroke-width="1.8" stroke-linecap="round"/>',
        'info': '<circle cx="8" cy="8" r="6.2" fill="none" stroke="{c}" stroke-width="1.8"/><path d="M8 7.2v4M8 4.8v.2" stroke="{c}" stroke-width="1.9" stroke-linecap="round"/>',
    }[kind].format(c=c)
    return f'<svg viewBox="0 0 16 16" width="{s}" height="{s}" aria-hidden="true">{p}</svg>'

def pill(kind, label=None, s=12):
    st = STATUS[kind]
    return f'<span class="pill" style="background:{st["bg"]};color:{st["tx"]}">{st_icon(kind, st["c"], s)}{label or st["label"]}</span>'

UNDO = '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M3.5 6.5h6a3 3 0 010 6H6M3.5 6.5L6 4M3.5 6.5L6 9" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK = '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M3.2 8.4l3 3 6.6-6.8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def btn_primary(label='Review matched', dark=False):
    return f'<b class="btn p{" d" if dark else ""}">{CHECK}{label}</b>'
def btn_secondary(label='Retry failed', dark=False):
    return f'<b class="btn s{" d" if dark else ""}">{label}</b>'
def btn_destructive(label='Reverse payment', dark=False):
    return f'<b class="btn x{" d" if dark else ""}">{UNDO}{label}</b>'

def control_contrast():
    """Computed numbers for the control strip (light and dark)."""
    rows = []
    rows.append(('Primary button, light', WHITE, MID, contrast(WHITE, MID)))
    rows.append(('Primary button, dark (Midnight text on white)', MID, WHITE, contrast(MID, WHITE)))
    rows.append(('Destructive label, light', '#B42318', '#FEF3F2', contrast('#B42318', '#FEF3F2')))
    dx = lift(ERR, MID, 4.5)
    rows.append(('Destructive label, dark', dx, MID, contrast(dx, MID)))
    for k in ('success', 'warning', 'error', 'info'):
        rows.append((f'{STATUS[k]["label"]} pill text, light', STATUS[k]['tx'], STATUS[k]['bg'], contrast(STATUS[k]['tx'], STATUS[k]['bg'])))
    return rows

def chart(dark=False):
    bars = [38, 52, 44, 64, 58, 72, 66]
    base = '#667085' if dark else '#98A2B3'
    em = WHITE if dark else MID
    return '<div class="ch">' + ''.join(f'<i style="height:{h}%;background:{em if i == 6 else base}"></i>' for i, h in enumerate(bars)) + '</div>'

def connect_app(w=1120):
    """The Connect reconciliation screen as shipped: one-colour master wordmark in the header, coloured descriptor, Midnight actions."""
    lk, _, _ = lockup_svg('connect', treat='mono', fg='#fff', dcol=pcol_dark('connect'), h=22)
    rows = [('PAY-20418', 'Sample Supplies Ltd', 'KES 12,400.00', 'success'), ('PAY-20419', 'Example Traders', 'KES 3,150.00', 'warning'),
            ('PAY-20421', 'Placeholder Co', 'KES 860.00', 'error'), ('PAY-20422', 'Sample Supplies Ltd', 'KES 5,000.00', 'info'),
            ('PAY-20423', 'Example Traders', 'KES 1,275.00', 'success')]
    trs = ''
    for r, n, a, k in rows:
        act = {'error': btn_secondary('Retry'), 'warning': '<span class="lnk">Review</span>'}.get(k, '')
        trs += f'<div class="tr"><span class="mono">{r}</span><span>{n}</span><span class="num">{a}</span><span>{pill(k)}</span><span class="act">{act}</span></div>'
    kp = ''.join(f'<div class="kpi"><small>{lab}</small><b>{n}</b>{pill(k)}</div>' for k, lab, n in (('success', 'Today', 128), ('warning', 'Today', 7), ('error', 'Today', 3)))
    nav = ''.join(f'<span class="{"on" if i == 1 else ""}">{t}</span>' for i, t in enumerate(['Overview', 'Reconciliation', 'Payments', 'Reports', 'Settings']))
    sw = tile(glyph_svg(transfer(), WHITE), PCOL['connect'], 26, rx=22.4)
    return f'''<div class="app" style="width:{w}px">
<div class="app-top"><div class="app-lock">{lk}</div><span class="grow"></span><span class="who">AN</span></div>
<div class="app-main"><aside class="app-side"><div class="sw">{sw}<b>Connect</b><svg viewBox="0 0 16 16" width="12" height="12"><path d="M4 6l4 4 4-4" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></svg></div>{nav}</aside>
<div class="app-body"><div class="app-h"><h6>Reconciliation<small>Sample organisation \u00b7 today</small></h6><span class="grow"></span>{btn_primary()}</div>
<div class="kpis">{kp}<div class="kpi wide"><small>Last 7 days</small>{chart()}</div></div>
<div class="tb"><div class="tr hd"><span>Reference</span><span>Counterparty</span><span class="num">Amount</span><span>Status</span><span></span></div>{trs}</div>
<div class="acts">{btn_primary('Review matched')}{btn_secondary('Retry failed')}<span class="grow"></span>{btn_destructive()}</div></div></div></div>'''

def three_together(dark=False):
    """Review matched, Failed and Reverse payment side by side, light and dark."""
    bg = MID if dark else '#fff'; fgc = '#fff' if dark else '#101828'
    return (f'<div class="trio{" dk" if dark else ""}" style="background:{bg};color:{fgc}">'
            f'<div><small>Ordinary action</small>{btn_primary("Review matched", dark)}</div>'
            f'<div><small>Status</small>{pill("error") if not dark else dark_pill("error")}</div>'
            f'<div><small>Destructive action</small>{btn_destructive("Reverse payment", dark)}</div></div>')

def dark_pill(kind):
    st = STATUS[kind]; c = lift(st['c'], MID, 4.5)
    return f'<span class="pill" style="background:{mix(MID, st["c"], .18)};color:{c}">{st_icon(kind, c, 12)}{st["label"]}</span>'

def phone_signin(key='accord', w=300):
    lk, _, _ = lockup_svg(key, treat='a1', h=18)
    return f'<div class="signin" style="width:{w}px"><div class="si-top">{tile(glyph_svg(GLYPHS[[g[2] for g in GLYPHS].index(key)][1](), WHITE), PCOL[key], 44)}{lk}</div><h6>Sign in</h6><div class="fld">Email address</div><div class="fld">Password</div><b class="btn p wide">Sign in</b><small>Forgot your password?</small></div>'
