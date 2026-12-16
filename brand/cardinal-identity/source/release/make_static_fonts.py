"""Pin the upstream variable fonts to static instances for Office documents (Word and PowerPoint cannot use variable axes).
Outlines are untouched; only the axes are pinned and the names set. Writes to <out>/static/. Run: python3 make_static_fonts.py <out>"""
import os, sys, shutil
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from rel_common import SRC
OUT = sys.argv[1]
FD = os.path.join(SRC, 'fonts')
JOBS = [('Sora', 'Sora.ttf', {'wght': w}, n) for w, n in ((300, 'Light'), (400, 'Regular'), (500, 'Medium'))] + \
       [('Inter', 'Inter.ttf', {'wght': w, 'opsz': 14}, n) for w, n in ((400, 'Regular'), (500, 'Medium'), (600, 'SemiBold'))]
os.makedirs(os.path.join(OUT, 'static'), exist_ok=True)
for fam, src, loc, style in JOBS:
    f = TTFont(os.path.join(FD, src))
    inst = instancer.instantiateVariableFont(f, loc, inplace=False)
    nm = inst['name']
    full = f'{fam} {style}'; ps = f'{fam}-{style}'
    for rec in list(nm.names):
        if rec.nameID in (16, 17, 21, 22, 25): nm.removeNames(nameID=rec.nameID)
    reg = style in ('Regular',)
    # Windows family grouping: RIBBI family = fam (+ weight word for non-regular), subfamily Regular
    fam_name = fam if style == 'Regular' else f'{fam} {style}'
    for pid, eid, lid in ((3, 1, 0x409), (1, 0, 0)):
        nm.setName(fam_name, 1, pid, eid, lid); nm.setName('Regular', 2, pid, eid, lid); nm.setName(full, 4, pid, eid, lid); nm.setName(ps, 6, pid, eid, lid)
        nm.setName(f'{ps};static-from-upstream-variable', 3, pid, eid, lid)
        if style != 'Regular': nm.setName(fam, 16, pid, eid, lid); nm.setName(style, 17, pid, eid, lid)
    inst['OS/2'].usWeightClass = loc['wght']
    inst.save(os.path.join(OUT, 'static', f'{ps}.ttf'))
    print('wrote', ps, loc)
