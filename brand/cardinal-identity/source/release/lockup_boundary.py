"""Boundary checks and proofs for the product lockups (RC2).
For every product, at wordmark cap heights 11, 12, 16, 19 and 20 px, on light and dark surfaces, for full-colour and operational use:
choose the file by the documented rule, then read the actual SVG and compare letter fills, descriptor fill and descriptor weight with what the rule expects.
Weight is identified by redrawing the descriptor in Sora Light and Sora Regular and comparing the outlines."""
import re, csv, io
from assets import *
import assets as A
from assets import lockup
import lockup_rules as LR
from r3_mark import final_word
from r3_products import SORA_L, SORA_R, PLABEL, PCOL, pcol_dark
from r2lib import contrast

CAPS = (11, 12, 16, 19, 20)
SURF = {'light': (WHITE, MIST), 'dark': (MID,)}
def sym(k):
    return dict(CRIM=CRIM.upper(), DK=DK.upper(), LIFT=LIFT45.upper(), MID=MID.upper(), WHITE='#FFFFFF', ACC=PCOL[k].upper(), ACCD=pcol_dark(k).upper())

def read(slug, k):
    s = open(os.path.join(R, 'products', 'lockups', 'svg', f'cardinal-{k}-lockup-{slug}.svg')).read()
    body = s[s.index('>', s.index('<svg')) + 1:]
    cut = body.index('<rect')
    wm = re.findall(r'<path d="([^"]+)" fill="(#[0-9A-Fa-f]{6})"', body[:cut])
    desc = re.search(r'<path d="([^"]+)" fill="(#[0-9A-Fa-f]{6})" transform', body[cut:])
    return wm, desc.group(1), desc.group(2).upper()

def a_d(): wd = final_word(); i = [i for i, g in enumerate(wd.gl) if g.ch == 'A'][0]; return wd.parts[i][2]

def weight_of(k, d):
    wd = final_word(); H = wd.H; capH = H * 0.60
    for name, face in (('Light', SORA_L), ('Regular', SORA_R)):
        if face.run(PLABEL[k], capH / face.cap, tracking=0.2, x0=0, y0=0)['d'] == d: return name
    return 'neither'

def fills(slug, k):
    wm, d, dfill = read(slug, k)
    if len(wm) == 1: afill = ofill = wm[0][1].upper()
    else:
        ad = a_d(); m = {dd: f.upper() for dd, f in wm}
        afill = m.get(ad); ofill = [f.upper() for dd, f in wm if dd != ad][0]
    return afill, ofill, dfill, weight_of(k, d)

def evaluate():
    rows = []
    for k, label, *_ in PRODUCTS:
        for usage in ('full-colour', 'operational'):
            for surface in ('light', 'dark'):
                for cap in CAPS:
                    slug = LR.choose(usage, surface, cap)
                    exp = LR.EXPECT[slug]; sy = sym(k)
                    e = (sy[exp[0]], sy[exp[1]], sy[exp[2]], exp[3])
                    got = fills(slug, k)
                    bgs = SURF[LR.SURFACE_OF[slug]]
                    # contrast: A at least 3:1 (4.5:1 under the 20 px lift threshold), descriptor at least 4.5:1, on every surface the file is meant for
                    a_min = min(contrast(got[0], b) for b in bgs); d_min = min(contrast(got[2], b) for b in bgs)
                    a_need = 3.0 if cap >= LR.LIFT_BELOW else 4.5
                    problems = []
                    if got != e: problems.append(f'expected {e}, file has {got}')
                    if LR.SURFACE_OF[slug] != surface: problems.append('file is for the other surface')
                    if got[0] != got[1] and a_min < a_need: problems.append(f'A contrast {a_min:.2f} < {a_need}')
                    if d_min < 4.5: problems.append(f'descriptor contrast {d_min:.2f} < 4.5')
                    rows.append(dict(product=k, usage=usage, surface=surface, cap_px=cap, file=f'cardinal-{k}-lockup-{slug}.svg', slug=slug,
                                     a_fill=got[0], other_letters_fill=got[1], descriptor_fill=got[2], descriptor_weight=got[3],
                                     a_contrast=round(a_min, 2), descriptor_contrast=round(d_min, 2), result='pass' if not problems else 'FAIL', problems='; '.join(problems)))
    return rows

# what RC1 would have done in the same cases (for the comparison only)
def rc1_choice(usage, surface, cap):
    if usage == 'full-colour':
        if surface == 'light': return 'small-light' if cap < 12 else 'light'
        return 'small-reversed' if cap < 12 else 'reversed'
    return 'neutral-light' if surface == 'light' else None   # no neutral file for dark
def rc1_gaps():
    gaps = []
    for usage in ('full-colour', 'operational'):
        for surface in ('light', 'dark'):
            for cap in CAPS:
                s = rc1_choice(usage, surface, cap)
                if s is None: gaps.append((usage, surface, cap, 'no file: only all-white or black one-colour lockups lose the accent'))
                elif usage == 'full-colour' and surface == 'dark' and 12 <= cap < 20: gaps.append((usage, surface, cap, 'reversed carries first A #BE2E4B (3.17:1) under the 20 px lift threshold'))
                elif usage == 'operational' and surface == 'light' and cap < 12: gaps.append((usage, surface, cap, 'neutral-light descriptor stays Sora Light under 12 px'))
    return gaps

def write_outputs(rows):
    G = 'products/lockups'
    buf = io.StringIO(); w = csv.DictWriter(buf, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    put(f'{G}/lockup-boundary-checks.csv', buf.getvalue(), purpose='Result of the RC2 boundary check: every product at wordmark cap heights 11, 12, 16, 19 and 20 px, light and dark, full-colour and operational, with the file chosen and the fills and descriptor weight read from the SVG.', background='n/a', size=f'{len(rows)} rows', status='Check result', source='lockup_boundary.py', note='Regenerated by make_release.py.', group='products')
    rules = dict(version=VERSION, measure='wordmark cap height in px (the capital letters of CARDINAL, not the lockup height)',
                 thresholds=dict(first_a_lifted_below_px=LR.LIFT_BELOW, descriptor_regular_below_px=LR.REGULAR_BELOW, no_lockup_below_px=LR.LOCKUP_MIN, header_preferred_px=LR.HEADER_PREFERRED),
                 choose={f'{u}/{s}': [dict(min_cap_px=lo, file=f'cardinal-<product>-lockup-{slug}.svg') for lo, slug in rr] for (u, s), rr in LR.RULES.items()},
                 contents={slug: dict(first_a=e[0], other_letters=e[1], descriptor=e[2], descriptor_weight=e[3], surface=LR.SURFACE_OF[slug]) for slug, e in LR.EXPECT.items()})
    put(f'{G}/lockup-rules.json', json.dumps(rules, indent=1) + '\n', purpose='Machine-readable rule for choosing a product lockup file by surface, use and wordmark cap height, and what each file contains.', background='n/a', size='json', status='Approved', source='lockup_rules.py', note='ACC is the product accent; ACCD is the accent lifted to 4.5:1 on Midnight (see palette/).', group='products')

# ------------------------------------------------------------------ proofs
def cell(k, usage, surface, cap, z):
    slug = LR.choose(usage, surface, cap); svg, W, H = lockup(k, 'dark' if surface == 'dark' else 'light', small='small' in slug, neutral=slug.startswith('neutral'), lifted=slug == 'reversed-lifted')
    return f'<div class="c {surface}"><div class="l">{svg_sized(svg, round(W / H * cap * z, 1), round(cap * z, 1))}</div><div class="n">{slug}</div></div>'
def sheet(k, usage, z, caps=CAPS):
    rows = ''.join(f'<div class="r"><div class="cap">{cap} px</div>{cell(k, usage, "light", cap, z)}{cell(k, usage, "dark", cap, z)}</div>' for cap in caps)
    return rows
CSS = """body{margin:0;background:#fff;font-family:Inter,sans-serif}.wrap{padding:18px 20px;display:inline-block;background:#fff}
h4{font:500 13px Sora;margin:0 0 10px;color:#0B1628;letter-spacing:.02em}.r{display:flex;align-items:stretch;gap:0;margin-bottom:6px}.cap{width:46px;font:500 12px 'IBM Plex Mono',monospace;color:#475467;padding-top:8px}
.c{padding:8px 18px 4px;min-width:%dpx;border:1px solid #E4E7EC}.c.light{background:#fff}.c.dark{background:#0B1628;border-color:#0B1628}.l{line-height:0}.n{font:10px 'IBM Plex Mono',monospace;margin-top:5px;color:#667085}.dark .n{color:#98A2B3}"""
def proof_jobs(stage):
    jobs = []
    figs = os.path.join(R, 'guidelines', 'figures')
    for k in ('connect', 'procurement'):
        for usage, title in (('full-colour', 'Full-colour lockups'), ('operational', 'Operational lockups (one-colour wordmark)')):
            z = 2; svgW = max(lockup(k)[1] / lockup(k)[2] * c for c in CAPS) * z
            body = f'<div class="wrap"><h4>Cardinal {PLABEL[k].title()} · {title} · wordmark cap height 11, 12, 16, 19, 20 px, enlarged 2×</h4>{sheet(k, usage, z)}</div>'
            nm = f'lockup-proof-{k}-{usage}.html'; hp = os.path.join(stage, nm); write(hp, f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{FONTS_CSS}{CSS % round(svgW + 36)}</style></head><body>{body}</body></html>')
            jobs.append(dict(type='shot', html=hp, out=os.path.join(figs, f'lockup-proof-{k}-{usage}-enlarged.png'), w=1800, h=700, sel='.wrap', dsf=1))
    # actual size: both products, both uses, 1:1
    parts = ''
    for k in ('connect', 'procurement'):
        for usage in ('full-colour', 'operational'):
            parts += f'<div style="display:inline-block;vertical-align:top;margin:0 14px 10px 0"><h4>{PLABEL[k].title()} · {usage}</h4>{sheet(k, usage, 1)}</div>'
    svgW = max(lockup('procurement')[1] / lockup('procurement')[2] * c for c in CAPS)
    hp = os.path.join(stage, 'lockup-proof-actual.html'); write(hp, f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{FONTS_CSS}{CSS % round(svgW + 36)}</style></head><body><div class="wrap" style="width:1800px"><h4>Actual size: 1 CSS pixel per design pixel (a browser at 100% on a standard display)</h4>{parts}</div></body></html>')
    jobs.append(dict(type='shot', html=hp, out=os.path.join(figs, 'lockup-proof-actual-size.png'), w=1900, h=1100, sel='.wrap', dsf=1))
    return jobs

from rel_css import FONTS as FONTS_CSS
