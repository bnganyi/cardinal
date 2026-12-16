"""CSS for the v1.0 documents (guidelines, Trade comparison). Fonts come from build/fonts.css (base64 woff2, OFL)."""
import os
from rel_common import SRC
FONTS = open(os.path.join(SRC, 'build', 'fonts.css')).read() if os.path.exists(os.path.join(SRC, 'build', 'fonts.css')) else ''
BASE = r"""
:root{--ink:#101828;--mut:#475467;--line:#D0D5DD;--soft:#F2F4F7;--mid:#0B1628;--crim:#B51232;--mist:#F3F6FA}
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;color:var(--ink);font:10.2pt/1.55 Inter,system-ui,sans-serif;background:#fff}
h1,h2,h3,h4{font-family:Sora,Inter,sans-serif;font-weight:500;color:var(--mid);line-height:1.2;margin:0}
h1{font-size:30pt;letter-spacing:-.01em} h2{font-size:19pt;margin:0 0 5mm} h3{font-size:12.5pt;margin:7mm 0 2.5mm} h4{font-size:10.5pt;margin:5mm 0 2mm}
p{margin:0 0 3mm} ul,ol{margin:0 0 3mm;padding-left:5mm} li{margin:0 0 1.2mm}
a{color:#175CD3} code,.mono{font:.86em "Plex Mono",monospace;background:var(--soft);padding:.05em .3em;border-radius:3px}
.kick{font:500 7.6pt Sora,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:var(--crim);margin:0 0 2mm}
.lede{font-size:11.5pt;color:var(--mut);max-width:150mm}
.small{font-size:8.4pt;color:var(--mut)} .muted{color:var(--mut)}
table{border-collapse:collapse;width:100%;font-size:8.6pt;margin:2mm 0 4mm} th,td{border-bottom:.3mm solid var(--line);padding:1.6mm 2mm;text-align:left;vertical-align:top}
th{font:500 7.4pt Sora,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--mut);border-bottom:.5mm solid var(--mid)}
.grid{display:grid;gap:4mm} .g2{grid-template-columns:1fr 1fr} .g3{grid-template-columns:repeat(3,1fr)} .g4{grid-template-columns:repeat(4,1fr)} .g5{grid-template-columns:repeat(5,1fr)} .g6{grid-template-columns:repeat(6,1fr)}
.stage{display:flex;align-items:center;justify-content:center;background:#fff;border:.3mm solid var(--line);border-radius:2mm;padding:6mm;min-height:24mm;position:relative}
.stage.mist{background:var(--mist)} .stage.mid{background:var(--mid);border-color:var(--mid);color:#fff} .stage.left{justify-content:flex-start}
.cap{font-size:7.6pt;color:var(--mut);margin:1.6mm 0 0} .stage.mid + .cap{color:var(--mut)}
.sw{display:flex;flex-direction:column;border:.3mm solid var(--line);border-radius:2mm;overflow:hidden;font-size:8pt}
.sw i{display:block;height:16mm} .sw b{font:500 8.2pt Sora,sans-serif;padding:1.6mm 2mm 0} .sw span{padding:0 2mm 1.8mm;color:var(--mut);font:7.6pt "Plex Mono",monospace}
.callout{border-left:1.2mm solid var(--mid);background:var(--mist);padding:3mm 4mm;margin:3mm 0 4mm;border-radius:0 1.5mm 1.5mm 0}
.callout.warn{border-color:#DC6803;background:#FFFAEB} .callout.bad{border-color:#B42318;background:#FEF3F2}
.ok,.no{display:inline-block;font:500 7pt Sora,sans-serif;letter-spacing:.12em;text-transform:uppercase;padding:.4mm 1.8mm;border-radius:1mm;margin-right:2mm}
.ok{background:#ECFDF3;color:#067647} .no{background:#FEF3F2;color:#B42318}
.pill{display:inline-flex;align-items:center;gap:1.4mm;font:500 8pt Inter,sans-serif;padding:.7mm 2.4mm;border-radius:99mm}
.pill svg{flex:none}
.tag{display:inline-block;font:500 6.8pt Sora,sans-serif;letter-spacing:.1em;text-transform:uppercase;padding:.3mm 1.6mm;border-radius:1mm;background:#FFFAEB;color:#93370D}
.tag.ok2{background:#ECFDF3;color:#067647} .tag.pend{background:#EFF8FF;color:#175CD3}
.btn{display:inline-flex;align-items:center;gap:1.6mm;font:500 8.6pt Inter,sans-serif;padding:1.7mm 3.4mm;border-radius:1.6mm;background:var(--mid);color:#fff}
.btn.sec{background:#fff;color:var(--mid);border:.3mm solid var(--line)} .btn.dng{background:#fff;color:#B42318;border:.3mm solid #FDA29B}
.nb{break-inside:avoid}
"""
PRINT = r"""
@page{size:A4;margin:16mm 15mm 18mm 15mm}
@page :first{margin:0}
.page{break-after:page} .page:last-child{break-after:auto}
section.chap{break-before:page}
"""
