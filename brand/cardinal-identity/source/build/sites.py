"""Sample website treatments (homepage hero + product row). Placeholder copy only: no capability or status claims."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brand import *

NAV = ["Products", "Solutions", "Resources", "Company"]
H1 = "Run with confidence."
LEDE = "Software for the people, money and operations of African organisations, built around the way you work."
HEAD2 = "One company. A connected family of products."
SITE_PRODUCTS = [PBY[i] for i in ('people', 'accord', 'connect', 'trade', 'procurement')]
FOOT = "Cardinal ICT  ·  Registered in Kenya  ·  [Registration details to be inserted]  ·  Privacy  ·  Terms"

def lk(d, v, product=None, h=2.6, bg='#FFFFFF'):
    inner, w, hh = d.lockup(v, product, bg)
    return f'<svg viewBox="0 0 {f(w)} {f(hh)}" style="height:{h}em;width:{f(h*w/hh)}em;display:block;overflow:visible">{inner}</svg>'

def ico(d, p, mode='dark', size=3.6, extra=''):
    return f'<svg class="ico" viewBox="0 0 120 120" style="width:{size}em;height:{size}em;{extra}">{d.icon(p, mode)}</svg>'

def big(inner, cls='', style=''):
    return f'<svg viewBox="0 0 120 120" class="{cls}" style="{style}">{inner}</svg>'

CSS = r'''
.browser{border-radius:.9rem;overflow:hidden;background:#fff;box-shadow:0 1px 0 rgba(16,24,40,.06),0 18px 50px rgba(16,24,40,.16);border:1px solid #d9dde4}
.browser .bar{display:flex;align-items:center;gap:.4rem;padding:.55rem .8rem;background:#eef0f3;border-bottom:1px solid #d9dde4}
.browser .bar i{width:.62rem;height:.62rem;border-radius:50%;background:#c9cdd4;display:block}
.browser .bar .url{margin-left:.8rem;flex:1;max-width:22rem;background:#fff;border-radius:.4rem;padding:.2rem .7rem;font:12px Inter,system-ui,sans-serif;color:#667085}
.site{container-type:inline-size;font-family:Inter,system-ui,sans-serif}
.site .in{font-size:1.3333cqw;line-height:1.45}
.site a{text-decoration:none;color:inherit}
.site *{box-sizing:border-box}
.site .ico{border-radius:22.4%;display:block;flex:none}
.site .nav{display:flex;align-items:center;justify-content:space-between;padding:1.5em 3.2em}
.site .nav nav{display:flex;gap:2.2em}
.site .navr{display:flex;align-items:center;gap:1.6em}
.site .btn{display:inline-block;padding:.85em 1.4em;font-weight:700;font-size:.92em;white-space:nowrap}
.site .cta{display:flex;gap:1em;align-items:center;margin-top:2em}
.site .foot{padding:1.4em 3.2em;font-size:.78em}

/* ---------- A  crest */
.sA .nav nav a{font-weight:600;font-size:.95em;color:#1F2125}
.sA .navr .si{font-weight:600;font-size:.95em;color:#1F2125}
.sA .btn{border-radius:.7em}
.sA .btn.red{background:#C41E3A;color:#fff}
.sA .btn.ghost{border:1.5px solid #1F2125;color:#1F2125}
.sA .hero{display:grid;grid-template-columns:1.12fr .88fr;gap:3.4em;padding:2.4em 3.2em 4em;align-items:center}
.sA .eyebrow{font-weight:700;font-size:.9em;color:#C41E3A;letter-spacing:.01em;margin:0 0 1.2em}
.sA h1{font:800 5.3em/1.0 Manrope,Inter,sans-serif;letter-spacing:-.025em;margin:0;color:#1F2125}
.sA h1 span{color:#C41E3A}
.sA .lede{font-size:1.28em;line-height:1.5;color:#475467;max-width:27em;margin:1.3em 0 0}
.sA .art{background:#C41E3A;border-radius:2em;aspect-ratio:1/.98;position:relative;overflow:hidden;display:grid;place-items:center}
.sA .art:before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 78% 22%,rgba(255,255,255,.13) 0 24%,transparent 24.4%),radial-gradient(circle at 20% 86%,rgba(0,0,0,.12) 0 30%,transparent 30.4%)}
.sA .art svg{width:66%;position:relative}
.sA .prods{background:#F6F4F1;padding:3.4em 3.2em 3.2em}
.sA .prods h2{font:800 2.1em/1.15 Manrope,sans-serif;letter-spacing:-.015em;margin:0 0 1.2em;color:#1F2125}
.sA .grid{display:grid;grid-template-columns:repeat(5,1fr);gap:1.1em}
.sA .card{background:#fff;border-radius:1.1em;padding:1.35em;box-shadow:0 1px 2px rgba(31,33,37,.06)}
.sA .card b{display:block;margin:1em 0 .25em;font:800 1.08em Manrope,sans-serif;color:#1F2125}
.sA .card span{font-size:.84em;color:#475467}
.sA .foot{background:#1F2125;color:#9aa0a8}

/* ---------- B  compass */
.sB{background:#0B1220;color:#fff}
.sB .nav nav a{font:500 .72em "Plex Mono",monospace;letter-spacing:.14em;text-transform:uppercase;color:#AEB8CC}
.sB .navr .si{font:500 .72em "Plex Mono",monospace;letter-spacing:.14em;text-transform:uppercase;color:#AEB8CC}
.sB .btn{border-radius:.35em;font-family:Sora,Inter,sans-serif;font-weight:500}
.sB .btn.red{background:#fff;color:#0B1220}
.sB .btn.ghost{border:1px solid #475467;color:#fff}
.sB .hero{display:grid;grid-template-columns:1.05fr .95fr;gap:2em;padding:2.6em 3.2em 4.2em;align-items:center;position:relative;overflow:hidden}
.sB .hero:before{content:"";position:absolute;right:-8%;top:-30%;width:70%;aspect-ratio:1;background:radial-gradient(circle,rgba(70,92,140,.28),transparent 62%)}
.sB .eyebrow{font:500 .8em "Plex Mono",monospace;letter-spacing:.16em;color:#E8344F;margin:0 0 1.6em;text-transform:uppercase}
.sB h1{font:500 4.7em/1.04 Sora,Inter,sans-serif;letter-spacing:-.03em;margin:0}
.sB .lede{font-size:1.2em;line-height:1.55;color:#AEB8CC;max-width:27em;margin:1.4em 0 0}
.sB .art{position:relative;display:grid;place-items:center}
.sB .art svg{width:92%;position:relative}
.sB .prods{padding:1.2em 3.2em 3.2em;position:relative}
.sB .prods h2{font:500 .8em "Plex Mono",monospace;letter-spacing:.16em;text-transform:uppercase;color:#8E9AB2;margin:0 0 1.6em;padding-top:1.6em;border-top:1px solid #1D2A44}
.sB .grid{display:grid;grid-template-columns:repeat(5,1fr);gap:1em}
.sB .card{background:#0F1A2E;border:1px solid #1D2A44;border-radius:.8em;padding:1.3em;position:relative}
.sB .card b{display:block;margin:1.1em 0 .25em;font:500 1.02em Sora,sans-serif;color:#fff}
.sB .card span{font-size:.82em;color:#8E9AB2;display:block}
.sB .card em{position:absolute;top:1.3em;right:1.2em;font:500 .66em "Plex Mono",monospace;letter-spacing:.12em;color:#56627C;font-style:normal}
.sB .foot{border-top:1px solid #1D2A44;color:#56627C;font-family:"Plex Mono",monospace;font-size:.7em;letter-spacing:.06em}

/* ---------- C  engineered C */
.sC{color:#101828}
.sC .nav nav a{font:500 .98em Outfit,Inter,sans-serif;color:#101828}
.sC .navr .si{font:500 .98em Outfit,sans-serif}
.sC .btn{border-radius:2em;font-family:Outfit,Inter,sans-serif;font-weight:500;font-size:.98em}
.sC .btn.red{background:#101828;color:#fff}
.sC .btn.ghost{border:1.5px solid #101828}
.sC .hero{display:grid;grid-template-columns:1.1fr .9fr;gap:3em;padding:2.4em 3.2em 4em;align-items:center}
.sC .eyebrow{font:500 .98em Outfit,sans-serif;color:#C41E3A;margin:0 0 1.1em}
.sC h1{font:600 5.4em/1.0 Outfit,Inter,sans-serif;letter-spacing:-.03em;margin:0;color:#101828}
.sC h1 span{position:relative;display:inline-block}
.sC h1 span:after{content:"";position:absolute;left:0;right:0;bottom:-.14em;height:.1em;background:linear-gradient(90deg,#C41E3A 0 55%,transparent 55%)}
.sC h1 span:before{content:"";position:absolute;left:50%;right:0;bottom:-.24em;height:.1em;background:#85152A}
.sC .lede{font-size:1.28em;line-height:1.5;color:#475467;max-width:27em;margin:1.5em 0 0}
.sC .art{background:#F5F7FA;border-radius:2em;aspect-ratio:1/.98;position:relative;overflow:hidden;display:grid;place-items:center}
.sC .art .bigc{width:62%;margin-top:-6%}
.sC .art .row{position:absolute;left:0;right:0;bottom:7%;display:flex;gap:1.1em;justify-content:center}
.sC .prods{background:#F5F7FA;padding:3.4em 3.2em 3.2em}
.sC .prods h2{font:600 2.1em/1.15 Outfit,sans-serif;letter-spacing:-.02em;margin:0 0 1.2em}
.sC .grid{display:grid;grid-template-columns:repeat(5,1fr);gap:1.1em}
.sC .card{background:#fff;border-radius:1em;padding:1.35em;border:1px solid #E4E7EC;position:relative;overflow:hidden}
.sC .card:before{content:"";position:absolute;left:0;right:0;top:0;height:.32em;background:var(--hue)}
.sC .card b{display:block;margin:1em 0 .25em;font:600 1.1em Outfit,sans-serif}
.sC .card span{font-size:.84em;color:#475467}
.sC .foot{background:#101828;color:#98A2B3}

/* ---------- D  ledger */
.sD{background:#F5F0E6;color:#14110F}
.sD .nav{border-bottom:1px solid #14110F;padding:1.5em 3.2em 1.3em}
.sD .nav nav a{font-size:.72em;letter-spacing:.16em;text-transform:uppercase;font-weight:500}
.sD .navr .si{font-size:.72em;letter-spacing:.16em;text-transform:uppercase;font-weight:500;border-bottom:1px solid #14110F;padding-bottom:.15em}
.sD .btn{border-radius:0;letter-spacing:.02em}
.sD .btn.red{background:#14110F;color:#F5F0E6}
.sD .btn.ghost{border-bottom:1.5px solid #14110F;padding-left:0;padding-right:.2em}
.sD .hero{display:grid;grid-template-columns:11em 1fr;gap:0;padding:0 3.2em 0 0;position:relative}
.sD .rail{border-right:1px solid #C41E3A;padding:3em 1.4em 2em 3.2em;font-size:.72em;letter-spacing:.14em;text-transform:uppercase;color:#5B5346;line-height:2}
.sD .rail b{display:block;color:#14110F;font-weight:600}
.sD .main{padding:3em 0 3.6em 3.2em}
.sD h1{font:600 7.5em/.95 Fraunces,Georgia,serif;letter-spacing:-.03em;margin:0;max-width:7.2em}
.sD h1 i{display:inline-block;width:.13em;height:.13em;background:#C41E3A;margin-left:.04em}
.sD .lede{font-size:1.25em;line-height:1.55;color:#4a4338;max-width:28em;margin:1.8em 0 0}
.sD .prods{border-top:1px solid #14110F;padding:0 3.2em 1.4em}
.sD .prods h2{font-size:.72em;letter-spacing:.16em;text-transform:uppercase;font-weight:500;color:#5B5346;margin:0;padding:1.6em 0 1em}
.sD .row{display:grid;grid-template-columns:3em 4.4em 1fr 22em 2em;align-items:center;gap:1em;border-top:1px solid #D8CFBC;padding:.95em 0}
.sD .row .n{font:500 .8em Inter;color:#8A8171;font-variant-numeric:tabular-nums}
.sD .row b{font:600 1.9em/1 Fraunces,serif;letter-spacing:-.015em}
.sD .row span{font-size:.92em;color:#5B5346}
.sD .row u{text-decoration:none;font-size:1.2em;text-align:right}
.sD .foot{border-top:1px solid #14110F;color:#8A8171}
'''

def nav(d, v, bg, kind):
    L = ''.join(f'<a>{n}</a>' for n in NAV)
    return (f'<header class="nav"><span>{lk(d, v, None, 2.7, bg)}</span><nav>{L}</nav>'
            f'<span class="navr"><a class="si">Sign in</a><a class="btn red">Book a demonstration</a></span></header>')

def site_A():
    d = DIRS['A']
    cards = ''.join(f'<div class="card">{ico(d, p, size=3.7)}<b>Cardinal {p["name"]}</b><span>{p["domain"]}</span></div>' for p in SITE_PRODUCTS)
    return (f'<div class="site sA"><div class="in">{nav(d, "color", "#fff", "A")}'
            f'<section class="hero"><div><p class="eyebrow">Software for African organisations</p><h1>Run with <span>confidence.</span></h1><p class="lede">{LEDE}</p>'
            f'<div class="cta"><a class="btn red">Explore products</a><a class="btn ghost">Book a demonstration</a></div></div>'
            f'<div class="art">{big(d.sym("onbrand"))}</div></section>'
            f'<section class="prods"><h2>{HEAD2}</h2><div class="grid">{cards}</div></section>'
            f'<div class="foot">{FOOT}</div></div></div>')

def site_B():
    d = DIRS['B']
    cards = ''.join(f'<div class="card"><em>BRG {p["bearing"]:03d}°</em>{ico(d, p, size=3.7)}<b>Cardinal {p["name"]}</b><span>{p["domain"]}</span></div>' for p in SITE_PRODUCTS)
    return (f'<div class="site sB"><div class="in">{nav(d, "reverse", d.MIDN, "B")}'
            f'<section class="hero"><div><p class="eyebrow">Bearing 000° &nbsp;/&nbsp; Cardinal</p><h1>Run with confidence.</h1><p class="lede">{LEDE}</p>'
            f'<div class="cta"><a class="btn red">Explore products</a><a class="btn ghost">Book a demonstration</a></div></div>'
            f'<div class="art">{big(d.sym("reverse"))}</div></section>'
            f'<section class="prods"><h2>Products &nbsp;/&nbsp; One company, a connected family</h2><div class="grid">{cards}</div></section>'
            f'<div class="foot">CARDINAL ICT / REGISTERED IN KENYA / [REGISTRATION DETAILS TO BE INSERTED]</div></div></div>')

def site_C():
    d = DIRS['C']
    cards = ''.join(f'<div class="card" style="--hue:{p["hue"]}">{ico(d, p, "dark", 3.7)}<b>Cardinal {p["name"]}</b><span>{p["domain"]}</span></div>' for p in SITE_PRODUCTS)
    row = ''.join(ico(d, p, 'dark', 4.2, 'box-shadow:0 6px 16px rgba(16,24,40,.18)') for p in SITE_PRODUCTS)
    return (f'<div class="site sC"><div class="in">{nav(d, "color", "#fff", "C")}'
            f'<section class="hero"><div><p class="eyebrow">Software for African organisations</p><h1>Run with <span>confidence.</span></h1><p class="lede">{LEDE}</p>'
            f'<div class="cta"><a class="btn red">Explore products</a><a class="btn ghost">Book a demonstration</a></div></div>'
            f'<div class="art">{big(d.sym("color"), "bigc")}<div class="row">{row}</div></div></section>'
            f'<section class="prods"><h2>{HEAD2}</h2><div class="grid">{cards}</div></section>'
            f'<div class="foot">{FOOT}</div></div></div>')

def site_D():
    d = DIRS['D']
    rows = ''.join(f'<div class="row"><span class="n">{i+1:02d}</span>{ico(d, p, size=3.2)}<b>Cardinal {p["name"]}</b><span>{p["domain"]}</span><u>→</u></div>' for i, p in enumerate(SITE_PRODUCTS))
    return (f'<div class="site sD"><div class="in">{nav(d, "color", d.PAPER, "D")}'
            f'<section class="hero"><div class="rail"><b>Cardinal</b>Business software<br>Built for Africa</div>'
            f'<div class="main"><h1>Run with confidence<i></i></h1><p class="lede">{LEDE}</p>'
            f'<div class="cta"><a class="btn red">Explore products</a><a class="btn ghost">Book a demonstration</a></div></div></section>'
            f'<section class="prods"><h2>Products &nbsp;·&nbsp; One company, a connected family</h2>{rows}</section>'
            f'<div class="foot">{FOOT}</div></div></div>')

SITES = {'A': site_A, 'B': site_B, 'C': site_C, 'D': site_D}

def browser(inner):
    return f'<div class="browser"><div class="bar"><i></i><i></i><i></i><span class="url">cardinal.example</span></div>{inner}</div>'
