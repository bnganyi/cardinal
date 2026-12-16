"""Render the queued PNG/PDF jobs, then assemble ICO files. Usage: python3 render.py <jobs.json>"""
import json, sys, subprocess, os
from rel_common import NODE_ENV, HERE
from assets import ico
jobs = json.load(open(sys.argv[1]))['jobs'] if sys.argv[1].endswith('_stage1.json') else json.load(open(sys.argv[1]))
r = [j for j in jobs if j['type'] in ('png', 'pdf', 'shot')]
tmp = os.path.join(HERE, '_jobs.json'); json.dump(r, open(tmp, 'w'))
out = subprocess.run(['node', os.path.join(HERE, 'render.js'), tmp], env=NODE_ENV, capture_output=True, text=True); print(out.stdout, out.stderr[-600:])
for j in jobs:
    if j['type'] == 'ico':
        open(j['out'], 'wb').write(ico([(s, open(p, 'rb').read()) for s, p in zip(j['sizes'], j['parts'])]))
os.remove(tmp)
