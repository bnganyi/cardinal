# Builds the labelled frame strips from screenshots/frames (run after make-screenshots.js)
import json, os
from PIL import Image, ImageDraw
D = os.path.join(os.path.dirname(__file__), '..', 'screenshots')
T = json.load(open(os.path.join(D, 'frames', 'timings.json')))
for name, n in [('hero-transition', 6), ('stage-wipe', 6), ('home-to-accord', 7)]:
    fr = [Image.open(os.path.join(D, 'frames', f'{name}-{i}.png')).convert('RGB') for i in range(n)]
    w, h = 480, 300; cols = 3 if n <= 6 else 4; rows = (n + cols - 1) // cols
    S = Image.new('RGB', (cols * w + (cols + 1) * 8, rows * h + (rows + 1) * 8), (20, 20, 24)); d = ImageDraw.Draw(S)
    for i, f in enumerate(fr):
        x = 8 + (i % cols) * (w + 8); y = 8 + (i // cols) * (h + 8)
        S.paste(f.resize((w, h)), (x, y)); d.rectangle([x, y, x + 78, y + 16], fill=(0, 0, 0)); d.text((x + 4, y + 2), f'{T[name][i]} ms', fill=(255, 255, 255))
    S.save(os.path.join(D, f'strip-{name}.png'))
print('strips ok')
