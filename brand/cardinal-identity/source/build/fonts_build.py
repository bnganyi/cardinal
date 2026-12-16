import os, base64, io
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools import subset
HERE=os.path.dirname(os.path.abspath(__file__)); FD=os.path.join(HERE,"..","fonts")
UNI = ("U+0020-007E,U+00A0-024F,U+0250-02AF,U+02B0-02FF,U+0300-036F,U+1E00-1EFF,U+2010-2027,U+2030-203A,"
       "U+2044,U+20A0-20CF,U+2116,U+2122,U+2190-2193,U+2212,U+2260,U+2264,U+2265,U+00D7,U+2022,U+25CF")
def make(fname, family, weight, pin=None):
    f = TTFont(os.path.join(FD, fname))
    if pin and "fvar" in f:
        f = instantiateVariableFont(f, pin, inplace=False)
        tmp = io.BytesIO(); f.save(tmp); tmp.seek(0); f = TTFont(tmp)
    opts = subset.Options(); opts.flavor = "woff2"; opts.layout_features = ["*"]; opts.name_IDs=[1,2]; opts.notdef_outline=True; opts.notdef_glyph=True
    s = subset.Subsetter(opts); s.populate(unicodes=subset.parse_unicodes(UNI)); s.subset(f)
    buf = io.BytesIO(); f.flavor = "woff2"; f.save(buf)
    b = base64.b64encode(buf.getvalue()).decode()
    print(f"{family:12s} {weight:9s} {len(buf.getvalue())/1024:6.1f} KB")
    return f'@font-face{{font-family:"{family}";src:url(data:font/woff2;base64,{b}) format("woff2");font-weight:{weight};font-style:normal;font-display:block}}\n'
css = ""
css += make("Inter.ttf", "Inter", "100 900", {"opsz": 14})
css += make("Manrope.ttf", "Manrope", "200 800")
css += make("Sora.ttf", "Sora", "100 800")
css += make("Outfit.ttf", "Outfit", "100 900")
css += make("Fraunces.ttf", "Fraunces", "100 900", {"opsz": 144, "SOFT": 0, "WONK": 0})
css += make("IBMPlexMono-Regular.ttf", "Plex Mono", "400")
css += make("IBMPlexMono-Medium.ttf", "Plex Mono", "500")
open(os.path.join(HERE, "fonts.css"), "w").write(css)
print("total css KB", len(css)//1024)
