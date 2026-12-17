"""DECISION RECORD ONLY (not part of the v1.0 release build; the founder chose ochre on 17 December 2026). Trade colour comparison: olive (Round 3 reference), richer amber, ochre. Run: python3 trade_compare.py <out_dir>"""
import sys, json, html
from rel_common import *
from r2lib import dE
from r3_ui import pill, st_icon
from cvd import dE_cvd
from rel_css import FONTS, BASE

CANDS = [
    dict(key='olive', name='Olive', hex='#68760F', role='Round 3 reference (provisional)'),
    dict(key='amber', name='Richer amber', hex='#B45309', role='Candidate'),
    dict(key='ochre', name='Ochre', hex='#8B6A00', role='Candidate and recommendation'),
]
RECOMMENDED = 'ochre'
OTHERS = ['people', 'accord', 'connect', 'procurement']
W = STATUS['warning']

def measures(c):
    h = c['hex']; d = lift(h, MID, 4.5)
    return dict(hex=h, on_midnight=d, hue=round(hue(h)), white=round(contrast(h, WHITE), 2), mist=round(contrast(h, MIST), 2), midnight_lifted=round(contrast(d, MID), 2),
        hue_gap_warning=round(hdist(h, W['c'])), dE_warning_icon=round(dE(h, W['c'])), dE_warning_text=round(dE(h, W['tx'])),
        hue_gap_nearest_product=min((round(hdist(h, PCOL[o])), o) for o in OTHERS), dE_nearest_product=min((round(dE(h, PCOL[o])), o) for o in OTHERS),
        deuteranopia_dE_procurement=round(dE_cvd(h, PCOL['procurement'], 'deuteranopia')), protanopia_dE_procurement=round(dE_cvd(h, PCOL['procurement'], 'protanopia')),
        deuteranopia_dE_warning=round(dE_cvd(h, W['c'], 'deuteranopia')), protanopia_dE_warning=round(dE_cvd(h, W['c'], 'protanopia')))

def trade_tile(hexv, size=None):
    return tile(glyph_svg(steps(), WHITE), hexv, size, title='Trade')
def lock(key, dark, h=26, dcol=None):
    if dark: return lockup_svg(key, 'a1', fg=WHITE, acc=DK, dcol=dcol or pcol_dark(key), h=h)[0]
    return lockup_svg(key, 'a1', fg=MID, acc=CRIM, dcol=dcol or PCOL[key], h=h)[0]

def other_tiles(size=44):
    return {o: product_icon({g[2]: i for i, g in enumerate(GLYPHS) if g[2]}[o], size) for o in OTHERS}

def candidate_block(c):
    h = c['hex']; m = measures(c); dk = m['on_midnight']; O = other_tiles(40)

    row_l = ''.join([O['people'], O['accord'], O['connect'], trade_tile(h, 40), O['procurement']])
    head_l = (f'<div style="display:flex;align-items:center;justify-content:space-between;width:100%;gap:6mm">{lock("trade", False, 22, h)}'
              f'<span style="display:flex;gap:2.4mm;align-items:center">{pill("warning")}{trade_tile(h, 26)}</span></div>')
    head_d = (f'<div style="display:flex;align-items:center;justify-content:space-between;width:100%;gap:6mm">{lock("trade", True, 22, dk)}'
              f'<span style="display:flex;gap:2.4mm;align-items:center"><span class="pill" style="background:#3A2A06;color:#FEC84B">{st_icon("warning", "#FEC84B", 12)}Needs review</span>{trade_tile(dk, 26)}</span></div>')
    accent_beside = (f'<div style="display:flex;align-items:center;gap:4mm;width:100%">{trade_tile(h, 34)}'
                     f'<div><div style="font:500 7.6pt Sora;letter-spacing:.2em;color:{h}">TRADE</div>'
                     f'<div style="margin-top:1.6mm;display:flex;gap:2mm;align-items:center">{pill("warning")}<span class="small">warning, with icon and text</span></div></div></div>')
    pal = lambda lab, v, tx: f'<div class="sw"><i style="background:{v}"></i><b>{lab}</b><span>{v.upper()} · {tx}</span></div>'
    return f'''<div class="cand nb {"rec" if c["key"] == RECOMMENDED else ""}">
<div class="chead"><div><h3>{c["name"]}</h3><span class="mono">{h.upper()}</span> <span class="tag {"ok2" if c["key"] == RECOMMENDED else ("pend" if c["key"] == "olive" else "")}">{c["role"]}</span></div></div>
<div class="grid g3" style="margin:3mm 0">
 <div><div class="stage left">{lock("trade", False, 26, h)}</div><p class="cap">Light lockup</p></div>
 <div><div class="stage mid left">{lock("trade", True, 26, dk)}</div><p class="cap">Dark lockup, lifted to {dk.upper()}</p></div>
 <div><div class="stage mist" style="gap:5mm">{trade_tile(h, 56)}<span style="display:block;line-height:0">{trade_tile(dk, 56)}</span></div><p class="cap">App tile, light and dark-surface values</p></div>
</div>
<div class="grid g2" style="margin:0 0 3mm">
 <div><div class="stage mist">{head_l}</div><p class="cap">Light header with a warning status and the avatar</p></div>
 <div><div class="stage mid">{head_d}</div><p class="cap">Dark header, same content</p></div>
</div>
<div class="grid g2" style="margin:0 0 3mm">
 <div><div class="stage" style="gap:3mm">{row_l}</div><p class="cap">Five-product lineup, light. Trade is fourth.</p></div>
 <div><div class="stage left">{accent_beside}</div><p class="cap">Identity accent beside a warning (the warning keeps its own orange, icon and text)</p></div>
</div></div>'''

def table(ms):
    rows = [('Hue (degrees)', lambda m: m['hue']),
            ('Text on white, 4.5 needed', lambda m: f"{m['white']:.2f}"),
            ('Text on Mist, 4.5 needed', lambda m: f"{m['mist']:.2f}"),
            ('Dark-surface value, contrast on Midnight', lambda m: f"{m['on_midnight'].upper()} · {m['midnight_lifted']:.2f}"),
            ('Hue gap to the warning orange (#DC6803)', lambda m: f"{m['hue_gap_warning']}°"),
            ('Colour distance to warning icon · warning text', lambda m: f"{m['dE_warning_icon']} · {m['dE_warning_text']}"),
            ('Nearest sibling product, hue gap', lambda m: f"{m['hue_gap_nearest_product'][0]}° ({m['hue_gap_nearest_product'][1].title()})"),
            ('Colour distance to Procurement', lambda m: m['dE_nearest_product'][0] if m['dE_nearest_product'][1] == 'procurement' else '—'),
            ('Simulated deuteranopia: distance to Procurement · warning', lambda m: f"{m['deuteranopia_dE_procurement']} · {m['deuteranopia_dE_warning']}"),
            ('Simulated protanopia: distance to Procurement · warning', lambda m: f"{m['protanopia_dE_procurement']} · {m['protanopia_dE_warning']}")]
    head = '<tr><th></th>' + ''.join(f'<th>{c["name"]}<br><span class="mono" style="text-transform:none;letter-spacing:0">{c["hex"].upper()}</span></th>' for c in CANDS) + '</tr>'
    body = ''.join(f'<tr><td>{lab}</td>' + ''.join(f'<td>{fn(m)}</td>' for m in ms) + '</tr>' for lab, fn in rows)
    return f'<table>{head}{body}</table>'

def benchmark():
    pr = [(round(dE(PCOL[a], PCOL[b])), a, b) for i, a in enumerate(list(PCOL)) for b in list(PCOL)[i+1:] if 'trade' not in (a, b)]
    return min(pr), pr

def section():
    ms = [measures(c) for c in CANDS]; (bm, ba, bb), _ = benchmark()
    blocks = ''.join(candidate_block(c) for c in CANDS)
    rec = next(c for c in CANDS if c['key'] == RECOMMENDED); rm = ms[CANDS.index(rec)]
    return f'''<style>.cand{{border-top:.5mm solid var(--mid);padding-top:3mm;margin-bottom:7mm}}.cand.rec{{border-top-color:#8B6A00}}.chead h3{{margin:0 0 1mm}}</style>
<div class="callout"><b>Recommendation: Ochre {rec["hex"].upper()}</b> (on Midnight: {rm["on_midnight"].upper()}). Olive stays the provisional reference until the founder chooses.
<br>Olive is the best colour against the warning orange ({ms[0]["hue_gap_warning"]}° apart) but it sits only {ms[0]["dE_nearest_product"][0]} colour-distance units from Procurement green, where the closest pair already in the family (Accord and Connect) is {bm}. Richer amber separates from Procurement well, but it is {ms[1]["hue_gap_warning"]}° from the warning orange, so Trade branding and a warning would read as the same colour. Ochre keeps {rm["hue_gap_warning"]}° from the warning, with {rm["dE_warning_icon"]} units of colour distance, and is {rm["dE_nearest_product"][0]} units from Procurement.</div>
{blocks}
<h3>Measured, side by side</h3>{table(ms)}
<p class="small">Colour distance is CIELAB ΔE76. The family's closest existing pair, Accord and Connect, is {bm} apart. The colour-blindness figures use a standard simulation (Machado et al. 2009, full severity). They are a calculation, not testing with people. Under both red-green simulations every candidate sits close to Procurement green, so the product name must always accompany the accent. Product accents are for brand surfaces. They are never the only signal for a status, and the warning keeps its own orange with an icon and text.</p>'''

def page():
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cardinal Trade colour comparison, v1.0 release candidate</title>
<style>{FONTS}{BASE}
body{{font-size:11pt}}.wrap{{max-width:1120px;margin:0 auto;padding:10mm 8mm 16mm}}
@media (max-width:760px){{.g2,.g3,.g5{{grid-template-columns:1fr}}.stage{{overflow:auto}}}}
@media print{{.wrap{{max-width:none;padding:0}}}}</style></head><body><div class="wrap">
<p class="kick">Cardinal · Identity v1.0 release candidate</p><h1>Trade colour comparison</h1>
<p class="lede">One decision is still open from the identity approval: the hue for Cardinal Trade. This page shows the existing olive, a richer amber and an ochre in the same light and dark lockups, app tile, header and five-product lineup, with a warning beside each.</p>
{section()}
<p class="small">Placeholders: the sample warning label is an illustration. This is a proof for the founder's selection, not a rollout.</p></div></body></html>'''

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    os.makedirs(out, exist_ok=True)
    write(os.path.join(out, 'Cardinal_Trade_Colour_Comparison_v1.0-rc2.html'), page())
    write(os.path.join(out, 'trade-colour-comparison.json'), json.dumps(dict(candidates=[dict(c, **measures(c)) for c in CANDS], recommended=RECOMMENDED,
        closest_existing_pair_dE=benchmark()[0], method='CIELAB dE76; CVD via Machado et al. 2009 severity 1.0'), indent=2, default=str))
    print('ok')
