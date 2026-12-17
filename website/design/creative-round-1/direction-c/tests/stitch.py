"""Builds the frame strips and the stitched Accord full page from the raw captures. Usage: stitch.py TMP OUT"""
import sys, os, glob, json
from PIL import Image, ImageDraw
tmp, out = sys.argv[1], sys.argv[2]
def strip(files, name, cols, labels=None, w=520):
    ims = [Image.open(f).convert('RGB') for f in files]; ims = [i.resize((w, int(i.height * w / i.width))) for i in ims]
    rows = (len(ims) + cols - 1) // cols; h = ims[0].height; g = 8
    sheet = Image.new('RGB', (cols * w + (cols - 1) * g, rows * h + (rows - 1) * g), (40, 40, 44))
    for n, im in enumerate(ims):
        x, y = (n % cols) * (w + g), (n // cols) * (h + g); sheet.paste(im, (x, y))
        if labels: ImageDraw.Draw(sheet).text((x + 10, y + h - 20), labels[n], fill=(255, 255, 255))
    sheet.save(os.path.join(out, name))
for tag in ('1440', '390'):
    env = sorted(glob.glob(f'{tmp}/env-{tag}-*.png'), key=lambda f: int(f.rsplit('-', 1)[1][:-4])); strip(env, f'12-frames-environment-on-scroll-{tag}.png', 3 if tag == '1440' else 6, None, 520 if tag == '1440' else 300)
    tr = sorted(glob.glob(f'{tmp}/tr-{tag}-*.png')); log = json.load(open(f'{tmp}/tr-{tag}.json'))
    pick = list(range(len(tr)))
    strip([tr[i] for i in pick], f'13-frames-home-to-accord-{tag}.png', 3 if tag == '1440' else 6, [log[i] for i in pick], 520 if tag == '1440' else 300)
    segs = sorted(glob.glob(f'{tmp}/acc-{tag}-*.png')); ims = [Image.open(f).convert('RGB') for f in segs]
    ys = [int(f.rsplit('-', 1)[1][:-4]) for f in segs]; H = ys[-1] + ims[-1].height; sheet = Image.new('RGB', (ims[0].width, H))
    for im, y in zip(ims, ys): sheet.paste(im, (0, y))
    sheet.save(os.path.join(out, f'09b-accord-full-page-{tag}.png'))
