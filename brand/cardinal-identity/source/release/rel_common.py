"""Shared setup for the v1.0 release scripts. Imports the Round 3 modules (the approved artwork engine)."""
import os, sys, json, subprocess, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
for p in (os.path.join(SRC, 'round3'), os.path.join(SRC, 'round2'), os.path.join(SRC, 'build')):
    if p not in sys.path: sys.path.insert(0, p)
os.chdir(os.path.join(SRC, 'round3'))   # round 3 modules open fonts relative to their own folder
from r3_mark import *            # noqa
from r3_products import *        # noqa
from r3_figs import SMALL_A, small_a_svg   # noqa
from r2lib import contrast, hue, hdist, lift, STATUS, mix   # noqa
import r3_mark, r3_products
from r3_apps import DK           # crimson lifted for Midnight (3:1)
LIFT45 = lift(CRIM, MID, 4.5)    # 4.5:1 lift for text-size use on Midnight
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE)   # re-assert: the star imports above define their own HERE
WHITE = '#FFFFFF'; MIST = '#F3F6FA'
VERSION = '1.0.0'
TRADE_FINAL = '#8B6A00'   # founder decision, 17 December 2026: ochre is the only Trade colour (olive #68760F is retired)
r3_products.PRODUCTS[:] = [(k, l, c_, TRADE_FINAL if k == 'trade' else col) for k, l, c_, col in r3_products.PRODUCTS]
r3_products.PCOL['trade'] = TRADE_FINAL
RELEASE_DIR = os.path.abspath(os.path.join(SRC, '..', 'v1.0'))
NODE_ENV = dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
def write(path, text, mode='w'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, mode) as fh: fh.write(text)
