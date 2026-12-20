"""The component set: every piece of a page is one function here, fed from the single copy source (content.json) and the declared prototype text (proto.json).
No visible copy is typed in this file. Functions return HTML strings. `ctx` carries the content, the plates and the build mode (see build.py)."""
import html, re

E = lambda s: html.escape(s, quote=False)
EA = lambda s: html.escape(s, quote=True)

ARROW = '<svg class="arr" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BACK = '<svg class="arr arr--back" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M19 12H6M11 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SIZES = {'d': (1920, 1200), 'm': (840, 1050)}


def uicon(ctx, key, scope):
    """The product icon with its internal ids made unique per use AND per view (views from different pages share one document after a client-side swap):
    a duplicated mask id resolves to the first copy, which may be in a hidden view, and the tile loses its glyph."""
    ctx.n_icon += 1; n = ctx.n_icon; svg = ctx.icon(key)
    return re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{m.group(1)}-{scope}{n})', re.sub(r'\bid="([^"]+)"', lambda m: f'id="{m.group(1)}-{scope}{n}"', svg))


def srcset(files): return ', '.join(f'{u} {w}w' for w, u in files)


def slot(ctx, sid, cls='', eager=False, img=True):
    """An image slot: a <picture> with AVIF and WebP sources at several widths (art-directed: a phone plate and a desktop plate), explicit width and height,
    lazy unless it is the first plate of the page. The figure is the swappable slot of the design (same ids as slots.json)."""
    S = ctx.slots[sid]; base = S.get('same') or sid; pl = ctx.plates[base]
    fx = f'--fxd:{S["fd"][0] * 100:g}%;--fyd:{S["fd"][1] * 100:g}%;--fxm:{S["fm"][0] * 100:g}%;--fym:{S["fm"][1] * 100:g}%'
    if not img:   # filled in by script after the first plate has settled (the alternate hero)
        return (f'<figure class="slot {cls}" data-slot="{sid}" aria-hidden="true" data-d="{EA(srcset(pl["d"]["webp"]))}" data-m="{EA(srcset(pl["m"]["webp"]))}"><div class="slot__media" style="{fx}"></div></figure>')
    sz = '108vw' if 'slot--hero' in cls else '100vw'
    src = ''
    for kind, media in (('m', ' media="(max-width:760px)"'), ('d', '')):
        w, h = SIZES[kind]
        src += f'<source type="image/avif"{media} srcset="{EA(srcset(pl[kind]["avif"]))}" sizes="{sz}" width="{w}" height="{h}">'
        if kind == 'm': src += f'<source type="image/webp"{media} srcset="{EA(srcset(pl[kind]["webp"]))}" sizes="{sz}" width="{w}" height="{h}">'
    w, h = SIZES['d']; fb = pl['d']['webp']
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    im = f'<img src="{fb[-1][1]}" srcset="{EA(srcset(fb))}" sizes="{sz}" width="{w}" height="{h}" alt="{EA(S["alt"])}" decoding="async" {load}>'
    return f'<figure class="slot {cls}" data-slot="{sid}"><div class="slot__media" style="{fx}"><picture>{src}{im}</picture></div></figure>'


def words(text, dot=False):
    out = []
    for i, w in enumerate(text.split(' ')):
        body = E(w)
        if dot and w.endswith('.'): body = E(w[:-1]) + '<span class="dot">.</span>'
        out.append(f'<span class="w" style="--i:{i}"><span>{body}</span></span>')
    return ' '.join(out)


def wreveal(text): return ' '.join(f'<span class="rw">{E(w)}</span>' for w in text.split(' '))


def short(name):
    pre, rest = name.split(' ', 1)
    return f'<span class="pre">{E(pre)} </span>{E(rest)}'


def ask(ctx, key, cls, where):
    return f'<a class="btn {cls}" href="/contact/?topic={key}&amp;from={key}" data-ask="{key}" data-where="{where}">{E(ctx.P[key]["cta"])}{ARROW}</a>'


def header(ctx, light=False):
    n = ctx.C['nav']; L = ctx.proto['labels']
    nav = f'<a href="/#products">{E(n[0])}</a><a href="/#company">{E(n[1])}</a><a href="/contact/" data-contact>{E(n[2])}</a>'
    return (f'<header class="hdr{" is-light" if light else ""}" id="hdr"><a class="brand" href="/" aria-label="{EA(L["brand"])}">{ctx.wordmark("reversed", "wm wm--dark")}'
            f'{ctx.wordmark("full-colour", "wm wm--light")}</a><nav aria-label="{EA(L["navPrimary"])}">{nav}</nav></header>')


def footer(ctx):
    hrefs = {'Products': '/#products', 'Company': '/#company', 'Contact': '/contact/', 'Privacy': '/privacy/'}
    L = ctx.proto['labels']
    links = ''.join(f'<a href="{hrefs[n]}"' + (' data-contact' if n == 'Contact' else '') + f'>{E(n)}</a>' for n in ctx.C['footer'])
    return (f'<footer class="ftr" data-theme="dark"><div class="wrap ftr__in"><a class="brand" href="/" aria-label="{EA(L["brand"])}">{ctx.wordmark("reversed", "wm")}</a>'
            f'<nav aria-label="{EA(L["navFooter"])}">{links}</nav></div><div class="ftr__a" aria-hidden="true">{ctx.symbol("cardinal-a-bare-crimson")}</div></footer>')


def hero(ctx, key=None):
    """The hero of Home (key None) or of a product page: plate, scrims, headline, lead, action."""
    if key is None:
        H = ctx.H
        return (f'<section class="hero" data-theme="dark" id="top"><div class="hero__plates"><div class="hero__exp">{slot(ctx, "hero-a", "slot--hero is-on", eager=True)}{slot(ctx, "hero-b", "slot--hero", img=False)}</div></div>'
                f'<div class="hero__leak" aria-hidden="true"></div><div class="hero__scrim" aria-hidden="true"></div><div class="hero__dim" aria-hidden="true"></div>'
                f'<div class="hero__inner"><h1 class="hero__title" tabindex="-1">{words(H["tagline"], True)}</h1><p class="hero__lead">{E(H["intro"])}</p><a class="btn btn--light" href="/#products">{E(H["cta"])}{ARROW}</a></div>'
                f'<div class="cue" aria-hidden="true"><i></i></div></section>')
    p = ctx.P[key]
    return (f'<section class="hero hero--p" data-theme="dark"><div class="hero__plates"><div class="hero__exp">{slot(ctx, key + "-hero", "slot--hero is-on", eager=True)}</div></div><div class="hero__leak" aria-hidden="true"></div><div class="hero__scrim" aria-hidden="true"></div><div class="hero__dim" aria-hidden="true"></div>'
            f'<div class="hero__inner hero__inner--p"><div class="eyebrow"><span class="pcard__tile">{uicon(ctx, key, "p-" + key)}</span><div><p class="ename">{E(p["name"])}</p><p class="ekind">{E(p["kind"])}</p></div></div>'
            f'<h1 class="hero__title hero__title--p" tabindex="-1">{words(p["headline"])}</h1><p class="hero__lead">{E(p["lead"])}</p>{ask(ctx, key, "btn--light", "hero")}</div><div class="cue" aria-hidden="true"><i></i></div></section>')


def product_card(ctx, i, p):
    """One product summary on Home: tile, name (a real link to the product page), kind, text. The product's plate sits inside the card (the static layout);
    script moves it to the sticky stage when it is enhancing the page."""
    return (f'<article class="pcard pcard--{p["key"]}" id="card-{p["key"]}" data-i="{i}" data-key="{p["key"]}">{slot(ctx, p["key"], "slot--stage")}<div class="pcard__in"><div class="pcard__tile">{uicon(ctx, p["key"], "h")}</div>'
            f'<h3 class="pname"><a href="/products/{p["key"]}/" data-go="{p["key"]}">{E(p["name"])}</a>{ARROW}</h3><p class="pkind">{E(p["kind"])}</p><p class="ptext">{E(p["text"])}</p></div></article>')


def product_stage(ctx):
    """The portfolio stage: five cards (each with its plate) and the persistent selector."""
    H = ctx.H
    sindex = ''.join(f'<a href="#card-{p["key"]}" data-jump="{i}" data-key="{p["key"]}" aria-label="{EA(p["name"])}">{short(p["name"])}</a>' for i, p in enumerate(H['products']))
    cards = ''.join(product_card(ctx, i, p) for i, p in enumerate(H['products']))
    return (f'<section class="stage" data-theme="dark" id="stage" data-active="0"><div class="stage__plates"><div class="stage__view"><div class="stage__glow" aria-hidden="true"></div><div class="stage__shade" aria-hidden="true"></div></div>'
            f'<nav class="sindex" aria-label="{EA(ctx.proto["labels"]["navProducts"])}">{sindex}</nav></div><div class="stage__cards">{cards}</div></section>')


def home_view(ctx):
    H = ctx.H; abt = H['about']
    plist = ''.join(f'<li><a href="#card-{p["key"]}" data-jump="{i}" aria-label="{EA(p["name"])}"><i class="pdot pdot--{p["key"]}" aria-hidden="true"></i>{short(p["name"])}</a></li>' for i, p in enumerate(H['products']))
    return (f'<div class="view" id="view-home" data-view="home">{hero(ctx)}'
            f'<section class="pintro" data-theme="light" id="products"><div class="wrap pintro__in"><h2 class="display" data-reveal tabindex="-1">{E(H["productsHeading"])}</h2><ul class="plist" data-reveal>{plist}</ul></div></section>'
            f'{product_stage(ctx)}'
            f'<section class="about" data-theme="light" id="company"><div class="wrap"><h2 class="display about__h" data-reveal tabindex="-1">{E(H["aboutHeading"])}</h2><p class="pull" id="pull">{wreveal(abt[0])}</p></div>'
            f'<div class="band" data-mask>{slot(ctx, "about", "slot--band")}</div>'
            f'<div class="wrap about__foot"><p class="second" data-reveal>{E(abt[1])}</p><a class="btn btn--dark" href="/contact/" data-contact data-reveal>{E(H["aboutCta"])}{ARROW}</a></div></section></div>')


def capability_group(ctx, g, solo):
    items = ''.join(f'<li data-reveal><strong>{E(it["b"])}</strong> {E(it["t"])}</li>' for it in g['items'])
    if not solo:
        return f'<section class="groups" data-theme="light"><div class="wrap groups__in"><h2 class="display display--m" data-reveal>{E(g["heading"])}</h2><ul class="lead-list">{items}</ul></div></section>'
    return f'<section class="groups groups--solo" data-theme="light"><div class="wrap"><ul class="lead-list lead-list--grid">{items}</ul></div></section>'


def second_band(ctx, key, groups):
    """Section 4 of the product template: a text band over the second plate (Accord, Connect) or a plain image band."""
    if len(groups) > 1:
        g = groups[1]; sid = {'accord': 'accord-branch', 'connect': 'connect-2'}[key]
        return (f'<section class="cu" data-theme="dark"><div class="cu__img" data-mask>{slot(ctx, sid, "slot--cu")}</div><div class="cu__shade" aria-hidden="true"></div><div class="wrap cu__in"><div class="cu__txt"><h2 class="display display--m" data-reveal>{E(g["heading"])}</h2><p class="cu__p" data-reveal>{E(g["paragraph"])}</p></div></div></section>')
    return f'<div class="band band--p" data-mask>{slot(ctx, key + "-2", "slot--band")}</div>'


def closing_band(ctx, key):
    p = ctx.P[key]
    return f'<section class="closing" data-theme="light"><div class="wrap closing__in"><p class="pull pull--s" data-reveal>{E(p["closing"])}</p>{ask(ctx, key, "btn--dark", "closing")}</div></section>'


def product_view(ctx, key):
    p = ctx.P[key]; groups = p['groups']
    return (f'<div class="view" id="view-p-{key}" data-view="product" data-product="{key}">{hero(ctx, key)}'
            f'{capability_group(ctx, groups[0], solo=not groups[0].get("heading"))}{second_band(ctx, key, groups)}{closing_band(ctx, key)}</div>')


def field(ctx, fid, label, kind='input', extra=''):
    err = f'<p class="ferr" id="{fid}-err" hidden></p>'
    if kind == 'select':
        opts = ''.join(f'<option value="{k}"{" selected" if k == "general" else ""}>{E(t)}</option>' for k, t in [(k, ctx.TOPIC[k]) for k in ctx.KEYS] + [('general', 'General enquiry')])
        ctl = f'<select id="{fid}" name="{fid}" aria-describedby="{fid}-err">{opts}</select>'
    elif kind == 'textarea':
        ctl = f'<textarea id="{fid}" name="{fid}" rows="6" aria-describedby="{fid}-err" required></textarea>'
    else:
        ctl = f'<input id="{fid}" name="{fid}" {extra} aria-describedby="{fid}-err">'
    return f'<div class="field" data-field="{fid}"><label for="{fid}">{E(label)}</label>{ctl}{err}</div>'


def enquiry_form(ctx):
    """The enquiry as a real <form>. With JavaScript it is enhanced (validation, states, simulator or endpoint). Without JavaScript and with an endpoint it posts to the endpoint;
    without an endpoint (staging) the button is disabled and a declared note says why."""
    K = ctx.K; L = K['labels']; S = K['states']; mode = ctx.mode
    notice = f'<div class="proto" role="note">{E(S["prototype"])}</div>' if (mode == 'staging' and not ctx.endpoint) else ''
    action = f' method="post" action="{EA(ctx.endpoint)}"' if ctx.endpoint else ''
    nojs_dis = '' if ctx.endpoint else ' disabled aria-disabled="true"'
    nojs_note = '' if ctx.endpoint else f'<noscript><p class="fnote nojs">{E(ctx.proto["noJsFormNote"])}</p></noscript>'
    return (f'<form id="enq" novalidate autocomplete="on" class="form"{action}>'
            f'<div class="errsum" id="errsum" role="alert" tabindex="-1" hidden><p>{E(S["missing"])}</p><ul></ul></div>'
            f'<div class="fstate" id="fstate" role="status" aria-live="polite" tabindex="-1" hidden><p></p></div>'
            f'{field(ctx, "topic", K["topicLabel"], "select")}'
            f'{field(ctx, "name", L["name"], "input", "type=\"text\" autocomplete=\"name\" required")}'
            f'{field(ctx, "email", L["email"], "input", "type=\"email\" autocomplete=\"email\" inputmode=\"email\" required")}'
            f'{field(ctx, "org", L["org"], "input", "type=\"text\" autocomplete=\"organization\"")}'
            f'{field(ctx, "message", L["message"], "textarea")}'
            f'<div class="hp" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"></div>'
            f'<p class="fnote">{E(K["notice"])} <a href="/privacy/" data-privacy>{E(K["noticeLink"])}</a>.</p>{nojs_note}'
            f'<button class="btn btn--dark" type="submit" id="send"{nojs_dis}><span>{E(K["submit"])}</span>{ARROW}</button></form>'), notice


def contact_view(ctx):
    K = ctx.K; form, notice = enquiry_form(ctx)
    return (f'<div class="view" id="view-contact" data-view="contact"><section class="page page--contact" data-theme="light"><div class="wrap page__in">'
            f'<a class="back" id="backlink" href="/">{BACK}<span>{E(ctx.proto["labels"]["brand"])}</span></a>'
            f'<h1 class="display display--m page__h" tabindex="-1">{E(K["heading"])}</h1><p class="page__lead">{E(K["question"])}</p>{notice}{form}'
            f'<div class="confirmed" id="confirmed" role="status" tabindex="-1" hidden><p class="pull pull--s"></p><a class="back back--c" id="backlink2" href="/">{BACK}<span></span></a></div></div></section></div>')


def privacy_view(ctx):
    blocks = ''.join(f'<p class="ph" data-proposed>{E(t)}</p>' for t in ctx.proto['privacyPlaceholders'])
    return (f'<div class="view" id="view-privacy" data-view="privacy"><section class="page page--privacy" data-theme="light"><div class="wrap page__in">'
            f'<h1 class="display display--m page__h" tabindex="-1">{E(ctx.K["noticeLink"])}</h1><div class="phs">{blocks}</div></div></section></div>')


def notfound_view(ctx):
    N = ctx.proto['notFound']
    return (f'<div class="view" id="view-404" data-view="notfound"><section class="page" data-theme="light"><div class="wrap page__in"><h1 class="display display--m page__h" tabindex="-1" data-proposed>{E(N["heading"])}</h1>'
            f'<p class="page__lead"><a href="/" data-proposed>{E(N["link"])}</a></p></div></section></div>')
