"""Outline text -> SVG path data (kerned via HarfBuzz) from variable fonts at fixed axis settings."""
import os, hashlib
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts")
INST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inst")
os.makedirs(INST, exist_ok=True)

class Face:
    def __init__(self, fname, axes=None):
        src = os.path.join(FONTDIR, fname)
        key = hashlib.md5((fname + repr(sorted((axes or {}).items()))).encode()).hexdigest()[:8]
        out = os.path.join(INST, f"{os.path.splitext(fname)[0]}-{key}.ttf")
        if not os.path.exists(out):
            f = TTFont(src)
            if "fvar" in f and axes is not None:
                # pin every axis (unspecified -> default)
                full = {a.axisTag: axes.get(a.axisTag, a.defaultValue) for a in f["fvar"].axes}
                f = instantiateVariableFont(f, full, inplace=False)
            f.save(out)
        self.path = out
        self.font = TTFont(out)
        self.upem = self.font["head"].unitsPerEm
        self.gs = self.font.getGlyphSet()
        self.order = self.font.getGlyphOrder()
        blob = hb.Blob.from_file_path(out)
        self.hbfont = hb.Font(hb.Face(blob))
        os2 = self.font["OS/2"]
        self.cap = getattr(os2, "sCapHeight", 0) / self.upem or 0.7
        self.xh = getattr(os2, "sxHeight", 0) / self.upem or 0.5

    def run(self, text, size=100.0, tracking=0.0, features=None, x0=0.0, y0=0.0):
        """Return dict(d, width, bbox). tracking in em. y0 = baseline."""
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
        hb.shape(self.hbfont, buf, features or {"kern": True, "liga": False})
        s = size / self.upem
        x = x0; parts = []; glyphs = []
        bb = [1e9, 1e9, -1e9, -1e9]
        n = len(buf.glyph_infos)
        for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
            name = self.order[info.codepoint]
            pen = SVGPathPen(self.gs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
            tp = TransformPen(pen, (s, 0, 0, -s, x + pos.x_offset * s, y0 - pos.y_offset * s))
            self.gs[name].draw(tp)
            d = pen.getCommands()
            if d:
                parts.append(d)
                gb = BoundsPen(self.gs); self.gs[name].draw(gb)
                if gb.bounds:
                    gx0, gy0, gx1, gy1 = gb.bounds
                    ox = x + pos.x_offset * s; oy = y0 - pos.y_offset * s
                    bb[0] = min(bb[0], ox + gx0 * s); bb[2] = max(bb[2], ox + gx1 * s)
                    bb[1] = min(bb[1], oy - gy1 * s); bb[3] = max(bb[3], oy - gy0 * s)
            glyphs.append((name, x, pos.x_advance * s))
            x += pos.x_advance * s + (tracking * size if i < n - 1 else 0)
        d = " ".join(parts)
        return {"d": d, "width": x - x0, "bbox": tuple(bb), "glyphs": glyphs, "size": size, "cap": self.cap * size, "xh": self.xh * size}

    def glyph_bounds(self, name, size):
        bp = BoundsPen(self.gs); self.gs[name].draw(bp)
        s = size / self.upem
        xmin, ymin, xmax, ymax = bp.bounds
        return (xmin * s, ymin * s, xmax * s, ymax * s)

    def glyph_path(self, name, size, x=0, y=0):
        pen = SVGPathPen(self.gs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
        s = size / self.upem
        self.gs[name].draw(TransformPen(pen, (s, 0, 0, -s, x, y)))
        return pen.getCommands()
