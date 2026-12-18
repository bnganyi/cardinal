"""The complete Cardinal site study:  python3 source/build.py [--bake]   ->  ../index.html  (one self-contained reference file, no network).
All visible copy comes from content.json, which parse_copy.py generates verbatim from docs/proposed/CRD-WEB-002_Website_Copy.md.
Anything visible that is NOT in that file is declared in PROTO below (written to proto.json for the tests and listed in the README for approval).
Plates are baked to WebP at build time (bake.js) and cached in baked/plates.json; pass --bake to re-render."""
import os, sys, json, html, re, subprocess
SRC = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SRC)
sys.path.insert(0, os.path.join(SRC, '..', '..', 'creative-round-1', 'shared'))
import parse_copy
from lib import wordmark, symbol, icon, fontcss, TOKENS, write

_U = [0]
def uicon(key):
    """The product icon with its internal ids made unique per use: a duplicated mask id resolves to the first copy, which is in a hidden view, and the tile loses its glyph."""
    _U[0] += 1; n = _U[0]; svg = icon(key)
    return re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{m.group(1)}-u{n})', re.sub(r'\bid="([^"]+)"', lambda m: f'id="{m.group(1)}-u{n}"', svg))

C = json.load(open(os.path.join(SRC, 'content.json'), encoding='utf-8'))
assert C == parse_copy.build(), 'content.json is stale: run python3 source/parse_copy.py'
E = lambda s: html.escape(s, quote=False)
EA = lambda s: html.escape(s, quote=True)
H, P, K = C['home'], C['products'], C['contact']
KEYS = [p['key'] for p in H['products']]
NAME = {p['key']: p['name'] for p in H['products']}
TOPIC = {'people': 'People', 'accord': 'Accord', 'connect': 'Connect', 'trade': 'Trade', 'procurement': 'Procurement'}
ARROW = '<svg class="arr" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BACK = '<svg class="arr arr--back" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M19 12H6M11 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SLOTS = json.load(open(os.path.join(SRC, 'slots.json')))
Q = '0.82'

# Text that is visible in the prototype but is NOT approved copy. Each needs Strategy's decision (listed in OPEN_DECISIONS.md).
PROTO = {
    'fieldErrors': {'name': 'Enter your name.', 'email': 'Enter your email address.', 'emailBad': 'Check the email address.', 'message': 'Write a short message.'},
    'privacyPlaceholders': ['[Placeholder: who is responsible for the information]', '[Placeholder: what the enquiry form collects]', '[Placeholder: why it is used and how]',
                            '[Placeholder: who receives it and how long it is kept]', '[Placeholder: your rights and how to reach us]'],
    'notFound': {'heading': 'Page not found', 'link': 'Go to the home page'},
}
json.dump(PROTO, open(os.path.join(SRC, 'proto.json'), 'w'), indent=1)


def plates():
    path = os.path.join(SRC, 'baked', 'plates.json')
    if '--bake' in sys.argv or not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        env = dict(os.environ)
        try: env['NODE_PATH'] = subprocess.check_output(['npm', 'root', '-g'], text=True).strip()
        except Exception: pass
        subprocess.check_call(['node', os.path.join(SRC, 'bake.js'), path, Q], env=env)
    return json.load(open(path))


def slot(sid, cls=''):
    return f'<figure class="slot {cls}" data-slot="{sid}" role="img" aria-label="{EA(SLOTS[sid]["alt"])}"><div class="slot__media"></div></figure>'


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


def ask(key, cls, where):
    return f'<a class="btn {cls}" href="#/contact?topic={key}&amp;from={key}" data-ask="{key}" data-where="{where}">{E(P[key]["cta"])}{ARROW}</a>'


def header():
    n = C['nav']
    nav = f'<a href="#/products">{E(n[0])}</a><a href="#/company">{E(n[1])}</a><a href="#/contact" data-contact>{E(n[2])}</a>'
    return (f'<header class="hdr" id="hdr"><a class="brand" href="#/" aria-label="Cardinal">{wordmark("reversed", "wm wm--dark")}'
            f'{wordmark("full-colour", "wm wm--light")}</a><nav aria-label="Primary">{nav}</nav></header>')


def home():
    plist = ''.join(f'<li><a href="#/products" data-jump="{i}" aria-label="{EA(p["name"])}"><i class="pdot pdot--{p["key"]}" aria-hidden="true"></i>{short(p["name"])}</a></li>' for i, p in enumerate(H['products']))
    sindex = ''.join(f'<a href="#/products" data-jump="{i}" data-key="{p["key"]}" aria-label="{EA(p["name"])}">{short(p["name"])}</a>' for i, p in enumerate(H['products']))
    cards = ''
    for i, p in enumerate(H['products']):
        cards += (f'<article class="pcard pcard--{p["key"]}" data-i="{i}" data-key="{p["key"]}"><div class="pcard__in"><div class="pcard__tile">{uicon(p["key"])}</div>'
                  f'<h3 class="pname"><a href="#/products/{p["key"]}" data-go="{p["key"]}">{E(p["name"])}</a>{ARROW}</h3><p class="pkind">{E(p["kind"])}</p><p class="ptext">{E(p["text"])}</p></div></article>')
    stage_plates = ''.join(slot(p['key'], 'slot--stage') for p in H['products'])
    abt = H['about']
    return f'''<div class="view" id="view-home" data-view="home">
<section class="hero" data-theme="dark" id="top">
  <div class="hero__plates"><div class="hero__exp">{slot('hero-a', 'slot--hero is-on')}{slot('hero-b', 'slot--hero')}</div></div>
  <div class="hero__leak" aria-hidden="true"></div><div class="hero__scrim" aria-hidden="true"></div><div class="hero__dim" aria-hidden="true"></div>
  <div class="hero__inner"><h1 class="hero__title" tabindex="-1">{words(H['tagline'], True)}</h1><p class="hero__lead">{E(H['intro'])}</p><a class="btn btn--light" href="#/products">{E(H['cta'])}{ARROW}</a></div>
  <div class="cue" aria-hidden="true"><i></i></div>
</section>
<section class="pintro" data-theme="light" id="products"><div class="wrap pintro__in"><h2 class="display" data-reveal tabindex="-1">{E(H['productsHeading'])}</h2><ul class="plist" data-reveal>{plist}</ul></div></section>
<section class="stage" data-theme="dark" id="stage" data-active="0"><div class="stage__plates"><div class="stage__view">{stage_plates}<div class="stage__glow" aria-hidden="true"></div><div class="stage__shade" aria-hidden="true"></div></div><nav class="sindex" aria-label="Products">{sindex}</nav></div><div class="stage__cards">{cards}</div></section>
<section class="about" data-theme="light" id="company"><div class="wrap"><h2 class="display about__h" data-reveal tabindex="-1">{E(H['aboutHeading'])}</h2><p class="pull" id="pull">{wreveal(abt[0])}</p></div>
  <div class="band" data-mask>{slot('about', 'slot--band')}</div>
  <div class="wrap about__foot"><p class="second" data-reveal>{E(abt[1])}</p><a class="btn btn--dark" href="#/contact" data-contact data-reveal>{E(H['aboutCta'])}{ARROW}</a></div></section>
</div>'''


def product(key):
    p = P[key]
    first = p['groups'][0]; rest = p['groups'][1:]
    out = [f'''<div class="view" id="view-p-{key}" data-view="product" data-product="{key}" hidden>
<section class="hero hero--p" data-theme="dark"><div class="hero__plates"><div class="hero__exp">{slot(key + '-hero', 'slot--hero is-on')}</div></div><div class="hero__leak" aria-hidden="true"></div><div class="hero__scrim" aria-hidden="true"></div><div class="hero__dim" aria-hidden="true"></div>
  <div class="hero__inner hero__inner--p"><div class="eyebrow"><span class="pcard__tile">{uicon(key)}</span><div><p class="ename">{E(p['name'])}</p><p class="ekind">{E(p['kind'])}</p></div></div>
  <h1 class="hero__title hero__title--p" tabindex="-1">{words(p['headline'])}</h1><p class="hero__lead">{E(p['lead'])}</p>{ask(key, 'btn--light', 'hero')}</div><div class="cue" aria-hidden="true"><i></i></div></section>''']
    items = ''.join(f'<li data-reveal><strong>{E(it["b"])}</strong> {E(it["t"])}</li>' for it in first['items'])
    if first.get('heading'):
        out.append(f'<section class="groups" data-theme="light"><div class="wrap groups__in"><h2 class="display display--m" data-reveal>{E(first["heading"])}</h2><ul class="lead-list">{items}</ul></div></section>')
    else:
        out.append(f'<section class="groups groups--solo" data-theme="light"><div class="wrap"><ul class="lead-list lead-list--grid">{items}</ul></div></section>')
    if rest:
        g = rest[0]; sid = {'accord': 'accord-branch', 'connect': 'connect-2'}[key]
        out.append(f'<section class="cu" data-theme="dark"><div class="cu__img" data-mask>{slot(sid, "slot--cu")}</div><div class="cu__shade" aria-hidden="true"></div><div class="wrap cu__in"><div class="cu__txt"><h2 class="display display--m" data-reveal>{E(g["heading"])}</h2><p class="cu__p" data-reveal>{E(g["paragraph"])}</p></div></div></section>')
    else:
        out.append(f'<div class="band band--p" data-mask>{slot(key + "-2", "slot--band")}</div>')
    out.append(f'<section class="closing" data-theme="light"><div class="wrap closing__in"><p class="pull pull--s" data-reveal>{E(p["closing"])}</p>{ask(key, "btn--dark", "closing")}</div></section></div>')
    return '\n'.join(out)


def field(fid, label, kind='input', extra=''):
    err = f'<p class="ferr" id="{fid}-err" hidden></p>'
    if kind == 'select':
        opts = ''.join(f'<option value="{k}">{E(t)}</option>' for k, t in [(k, TOPIC[k]) for k in KEYS] + [('general', 'General enquiry')])
        ctl = f'<select id="{fid}" name="{fid}" aria-describedby="{fid}-err">{opts}</select>'
    elif kind == 'textarea':
        ctl = f'<textarea id="{fid}" name="{fid}" rows="6" aria-describedby="{fid}-err" required></textarea>'
    else:
        ctl = f'<input id="{fid}" name="{fid}" {extra} aria-describedby="{fid}-err">'
    return f'<div class="field" data-field="{fid}"><label for="{fid}">{E(label)}</label>{ctl}{err}</div>'


def contact():
    L = K['labels']; S = K['states']
    return f'''<div class="view" id="view-contact" data-view="contact" hidden>
<section class="page page--contact" data-theme="light"><div class="wrap page__in">
  <a class="back" id="backlink" href="#/">{BACK}<span></span></a>
  <h1 class="display display--m page__h" tabindex="-1">{E(K['heading'])}</h1>
  <p class="page__lead">{E(K['question'])}</p>
  <div class="proto" role="note">{E(S['prototype'])}</div>
  <form id="enq" novalidate autocomplete="on" class="form">
    <div class="errsum" id="errsum" role="alert" tabindex="-1" hidden><p>{E(S['missing'])}</p><ul></ul></div>
    <div class="fstate" id="fstate" role="status" aria-live="polite" tabindex="-1" hidden><p></p></div>
    {field('topic', K['topicLabel'], 'select')}
    {field('name', L['name'], 'input', 'type="text" autocomplete="name" required')}
    {field('email', L['email'], 'input', 'type="email" autocomplete="email" inputmode="email" required')}
    {field('org', L['org'], 'input', 'type="text" autocomplete="organization"')}
    {field('message', L['message'], 'textarea')}
    <div class="hp" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"></div>
    <p class="fnote">{E(K['notice'])} <a href="#/privacy" data-privacy>{E(K['noticeLink'])}</a>.</p>
    <button class="btn btn--dark" type="submit" id="send"><span>{E(K['submit'])}</span>{ARROW}</button>
  </form>
  <div class="confirmed" id="confirmed" role="status" tabindex="-1" hidden><p class="pull pull--s"></p><a class="back back--c" id="backlink2" href="#/">{BACK}<span></span></a></div>
</div></section></div>'''


def privacy():
    blocks = ''.join(f'<p class="ph" data-proposed>{E(t)}</p>' for t in PROTO['privacyPlaceholders'])
    return f'''<div class="view" id="view-privacy" data-view="privacy" hidden>
<section class="page page--privacy" data-theme="light"><div class="wrap page__in">
  <h1 class="display display--m page__h" tabindex="-1">{E(K['noticeLink'])}</h1>
  <div class="phs">{blocks}</div>
</div></section></div>'''


def notfound():
    N = PROTO['notFound']
    return f'''<div class="view" id="view-404" data-view="notfound" hidden>
<section class="page" data-theme="light"><div class="wrap page__in"><h1 class="display display--m page__h" tabindex="-1" data-proposed>{E(N['heading'])}</h1><p class="page__lead"><a href="#/" data-proposed>{E(N['link'])}</a></p></div></section></div>'''


def footer():
    hrefs = {'Products': '#/products', 'Company': '#/company', 'Contact': '#/contact', 'Privacy': '#/privacy'}
    links = ''.join(f'<a href="{hrefs[n]}"' + (' data-contact' if n == 'Contact' else '') + f'>{E(n)}</a>' for n in C['footer'])
    return (f'<footer class="ftr" data-theme="dark"><div class="wrap ftr__in"><a class="brand" href="#/" aria-label="Cardinal">{wordmark("reversed", "wm")}</a>'
            f'<nav aria-label="Footer">{links}</nav></div><div class="ftr__a" aria-hidden="true">{symbol("cardinal-a-bare-crimson")}</div></footer>')


def routes_json():
    R = {'home': {'title': 'Cardinal · ' + H['tagline'], 'description': H['intro']}}
    for k in KEYS: R['product:' + k] = {'title': f'{NAME[k]} · {P[k]["kind"]}', 'description': P[k]['lead']}
    R['contact'] = {'title': K['heading'] + ' · Cardinal', 'description': K['question']}
    R['privacy'] = {'title': K['noticeLink'] + ' · Cardinal', 'description': K['noticeLink'] + '.'}
    R['notfound'] = {'title': PROTO['notFound']['heading'] + ' · Cardinal', 'description': ''}
    return R


def read(p): return open(os.path.join(SRC, p)).read()


def build():
    pl = plates()
    holders = ''
    for sid, v in pl.items():
        if sid == 'grain': continue
        for k in ('d', 'm'): holders += f'<script type="text/plain" id="pl-{sid}-{k}">{v[k]}</script>'
    t = read('page.html')
    conf = {'contact': K, 'proto': PROTO, 'names': NAME, 'topics': TOPIC, 'routes': routes_json(), 'keys': KEYS}
    rep = {
      '{{FONT_CSS}}': fontcss(('Sora', 'Inter')), '{{TOKENS}}': TOKENS, '{{CSS}}': read('styles.css'),
      '{{GRAIN}}': pl['grain'], '{{HEADER}}': header(), '{{HOME}}': home(), '{{PRODUCTS}}': '\n'.join(product(k) for k in KEYS),
      '{{CONTACT}}': contact(), '{{PRIVACY}}': privacy(), '{{NOTFOUND}}': notfound(), '{{FOOTER}}': footer(),
      '{{SLOTS_JSON}}': json.dumps(SLOTS, separators=(',', ':')), '{{CONF_JSON}}': json.dumps(conf, separators=(',', ':'), ensure_ascii=False),
      '{{PLATES}}': holders, '{{APP_JS}}': read('app.js'),
    }
    for k, v in rep.items(): t = t.replace(k, v)
    assert '{{' not in t, re.findall(r'\{\{[^}]+\}\}', t)
    out = os.path.abspath(os.path.join(SRC, '..', 'index.html')); write(out, t)
    print('css', len(read('styles.css')), 'B   js', len(read('app.js')), 'B   plates', round(len(holders) / 1024), 'KB (base64)')


if __name__ == '__main__': build()
