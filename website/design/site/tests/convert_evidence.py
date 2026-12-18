"""Turn the raw evidence (PNG screenshots, webm recordings) into the committed evidence set:
JPEG q80 <= 1500 px, contact sheets, mp4 + webm recordings.   python3 convert_evidence.py <raw-dir> <evidence-dir>"""
import os, sys, glob, subprocess, shutil
from PIL import Image, ImageDraw, ImageFont

raw, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
try: F = ImageFont.truetype(FONT, 20)
except Exception: F = ImageFont.load_default()

def jpeg(src, dst, maxw=1500):
    im = Image.open(src).convert('RGB')
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    # very tall full-page captures: cap the height too so the files stay small
    if im.height > 4000: im = im.crop((0, 0, im.width, 4000))
    im.save(dst, 'JPEG', quality=80, optimize=True); return im

def sheet(files, dst, cols, title, cell_w=360, label=lambda f: os.path.basename(f)[:-4]):
    ims = [(f, Image.open(f).convert('RGB')) for f in files]
    if not ims: return
    thumbs = []
    for f, im in ims:
        h = round(im.height * cell_w / im.width); h = min(h, 760); t = im.resize((cell_w, round(im.height * cell_w / im.width))).crop((0, 0, cell_w, h)); thumbs.append((f, t))
    rows = (len(thumbs) + cols - 1) // cols; ch = max(t.height for _, t in thumbs) + 34
    S = Image.new('RGB', (cols * (cell_w + 12) + 12, rows * ch + 56), (243, 246, 250)); d = ImageDraw.Draw(S); d.text((12, 12), title, fill=(11, 22, 40), font=F)
    for i, (f, t) in enumerate(thumbs):
        x, y = 12 + (i % cols) * (cell_w + 12), 48 + (i // cols) * ch; S.paste(t, (x, y + 24)); d.text((x, y), label(f), fill=(11, 22, 40), font=ImageFont.truetype(FONT, 13) if os.path.exists(FONT) else None)
    if S.width > 1500: S = S.resize((1500, round(S.height * 1500 / S.width)), Image.LANCZOS)
    S.save(dst, 'JPEG', quality=80, optimize=True)

pngs = sorted(glob.glob(os.path.join(raw, '*.png')))
os.makedirs(os.path.join(out, 'screens'), exist_ok=True)
for p in pngs: jpeg(p, os.path.join(out, 'screens', os.path.basename(p)[:-4] + '.jpg'))
print(len(pngs), 'screenshots')

os.makedirs(os.path.join(out, 'sheets'), exist_ok=True)
S = lambda pat: sorted(glob.glob(os.path.join(raw, pat)))
for w in (320, 390):
    for txt in ('txt100', 'txt200'):
        for how in ('selected', 'direct', 'back'):
            sheet(S(f'm-{w}-{txt}-{how}-*.png'), os.path.join(out, 'sheets', f'mobile-{w}-{txt}-{how}.jpg'), 5, f'Phone {w} px wide, text {"100%" if txt == "txt100" else "200%"}, settled view {how}: People, Accord, Connect, Trade, Procurement', cell_w=270, label=lambda f: f.split('-')[-1][:-4])
for vw in (1920, 2560):
    sheet(S(f'wide-{vw}-stage-*.png') + S(f'wide-{vw}-home-hero.png') + S(f'wide-{vw}-company.png'), os.path.join(out, 'sheets', f'wide-{vw}-home.jpg'), 4, f'{vw} px wide: Home hero, the five stage plates, Company', cell_w=360)
    sheet(S(f'wide-{vw}-page-*-top.png'), os.path.join(out, 'sheets', f'wide-{vw}-product-heroes.jpg'), 3, f'{vw} px wide: the five product page heroes', cell_w=470)
    sheet(S(f'wide-{vw}-page-*-mid.png'), os.path.join(out, 'sheets', f'wide-{vw}-product-bodies.jpg'), 3, f'{vw} px wide: the five product pages, mid scroll (groups, second plate, bands)', cell_w=470)
sheet(S('seam-1440-*.png'), os.path.join(out, 'sheets', 'connect-seam-before-after-1440.jpg'), 2, 'Connect at 1440 px: Round 3 (before, left) and this site (after, right)', cell_w=740, label=lambda f: 'before (Round 3)' if 'before' in f else 'after (site)')
for tag, name in (('d', 'desktop 1440'), ('p', 'phone 390')):
    sheet(sorted(glob.glob(os.path.join(raw, f'contact-{tag}-*.png'))) + S(f'privacy-{tag}.png') + S(f'notfound-{tag}.png'), os.path.join(out, 'sheets', f'contact-states-{"desktop" if tag == "d" else "phone"}.jpg'), 3 if tag == 'd' else 5, f'Contact in every state, Privacy and Not found: {name}', cell_w=470 if tag == 'd' else 280)

os.makedirs(os.path.join(out, 'recordings'), exist_ok=True)
for d in sorted(glob.glob(os.path.join(raw, 'vid-*'))):
    tag = os.path.basename(d)[4:]; vids = glob.glob(os.path.join(d, '*.webm'))
    if not vids: continue
    dst = os.path.join(out, 'recordings', f'journey-{tag}')
    shutil.copy(vids[0], dst + '.webm')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', dst + '.webm', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '30', '-preset', 'fast', '-movflags', '+faststart', dst + '.mp4'], check=True)
    print(tag, os.path.getsize(dst + '.webm') // 1024, 'KB webm', os.path.getsize(dst + '.mp4') // 1024, 'KB mp4')
