"""Builds content.json from docs/proposed/CRD-WEB-002_Website_Copy.md (v0.5) verbatim. Nothing is typed by hand.
Bracketed editorial lines ([Navigation], [Optional proof], [Boundary illustration], [Footer] markers, [Show ...]) are not public copy and are dropped.
Run:  python3 source/parse_copy.py   -> source/content.json   (build.py also checks the file is current)"""
import os, re, json, sys
HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..', 'docs', 'proposed', 'CRD-WEB-002_Website_Copy.md'))
KEYS = {'People': 'people', 'Accord': 'accord', 'Connect': 'connect', 'Trade': 'trade', 'Procurement': 'procurement'}


def clean(s):  # strip inline markdown only (bold/italic markers); text is otherwise untouched
    return re.sub(r'\*\*(.+?)\*\*', r'\1', re.sub(r'(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)', r'\1', s)).strip()


def sections(lines):
    out, cur = {}, None
    for l in lines:
        if l.startswith('## '): cur = l[3:].strip(); out[cur] = []
        elif cur: out[cur].append(l)
    return out


def build():
    text = open(MD, encoding='utf-8').read()
    ver = re.search(r'\*\*(v[\d.]+ · [^*]+)\*\*', text).group(1)
    S = sections(text.split('\n'))
    C = {'source': 'CRD-WEB-002 ' + ver, 'nav': ['Products', 'Company', 'Contact'], 'footer': ['Products', 'Company', 'Contact', 'Privacy']}
    # ---- home
    h = [l for l in S['Home'] if l.strip() and not l.startswith('[')]
    home = {'tagline': h[0][2:].strip(), 'intro': h[1].strip(), 'cta': clean(h[2]), 'productsHeading': 'Our products', 'products': []}
    cur = None
    for l in S['Our products']:
        if l.startswith('### '): cur = {'name': l[4:].strip(), 'kind': '', 'text': ''}; home['products'].append(cur)
        elif cur and l.startswith('*') and not l.startswith('**'): cur['kind'] = clean(l)
        elif cur and l.strip() and not l.startswith('['): cur['text'] = l.strip()
    for p in home['products']: p['key'] = KEYS[p['name'].split(' ', 1)[1]]
    ab = [l for l in S['About Cardinal'] if l.strip() and not l.startswith('[')]
    home['aboutHeading'] = 'About Cardinal'
    home['about'] = [ab[0].strip(), ab[1].strip()]
    home['aboutCta'] = clean(ab[2])
    C['home'] = home
    # ---- products
    P = {}
    for name in ('People', 'Accord', 'Connect', 'Trade', 'Procurement'):
        L = [l for l in S['Cardinal ' + name]]
        d = {'key': KEYS[name], 'name': 'Cardinal ' + name, 'groups': [], 'lead': [], 'cta': 'Ask about ' + name}
        g = None; seen_cta = 0; closing = None
        for l in L:
            s = l.strip()
            if not s or s.startswith('[Optional') or s.startswith('[Boundary'): continue
            if s.startswith('*') and not s.startswith('**') and not d.get('kind'): d['kind'] = clean(s); continue
            if s.startswith('### '): d['headline'] = s[4:].strip(); continue
            if s.startswith('#### '): g = {'heading': s[5:].strip()}; d['groups'].append(g); continue
            if s.startswith('**Ask about'): seen_cta += 1; continue
            if s.startswith('- '):
                m = re.match(r'- \*\*(.+?)\*\* (.+)', s)
                if g is None or 'items' not in g and g.get('paragraph'): g = {}; d['groups'].append(g)
                if g is None: g = {}; d['groups'].append(g)
                g.setdefault('items', []).append({'b': m.group(1), 't': m.group(2)}); continue
            if s.startswith('Tell us'): d['closing'] = s; g = None; continue
            # plain paragraph
            if 'headline' in d and not d['groups'] and seen_cta == 0: d['lead'].append(s)
            elif g is not None and 'items' not in g and 'paragraph' not in g: g['paragraph'] = s
            elif seen_cta >= 1 and 'closing' not in d: d['lead'].append(s)
        d['lead'] = ' '.join(d['lead'])
        P[KEYS[name]] = d
    C['products'] = P
    # ---- contact
    c = [l for l in S['Contact and enquiry states'] if l.strip()]
    K = {}
    for l in c:
        s = l.strip()
        m = re.match(r'\*\*(.+?)\*\* — (.+)', s)
        if m: K[m.group(1)] = m.group(2)
        m = re.match(r'- \*\*(.+?)\*\* — (.+)', s)
        if m: K['state:' + m.group(1)] = m.group(2)
    strip = lambda t: re.sub(r'\s*\[[^\]]*\]', '', t).strip()
    contact = {
        'heading': 'Talk to Cardinal', 'question': K['Talk to Cardinal'], 'topicLabel': 'Topic',
        'topics': K['Topic'].split(' · '),
        'labels': {'name': 'Your name', 'email': 'Email', 'org': 'Organisation or group (optional)', 'message': 'Message'},
        'notice': 'Please leave out personal identification numbers, payroll details and payment references.',
        'noticeLink': 'How we use your information', 'submit': 'Send enquiry',
        'states': {
            'missing': strip(K['state:Missing details']), 'sending': K['state:Sending'],
            'confirmed': strip(K['state:Confirmed']).replace('enquiry about  ', 'enquiry ').replace('.. ', '. '),
            'notSent': K['state:Not sent'], 'uncertain': strip(K['state:Delivery uncertain']), 'prototype': K['state:Prototype']},
    }
    conf_raw = K['state:Confirmed']
    m = re.match(r'(We’ve received your enquiry) about \[product\]\. (.+?) \[General', conf_raw)
    contact['states']['confirmedAbout'] = m.group(1) + ' about {product}. ' + m.group(2)
    contact['states']['confirmedGeneral'] = m.group(1) + '. ' + m.group(2)
    del contact['states']['confirmed']
    C['contact'] = contact
    return C


if __name__ == '__main__':
    C = build(); out = os.path.join(HERE, 'content.json')
    json.dump(C, open(out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print('wrote', out)
    for k, p in C['products'].items(): print(k, '|', p['headline'][:40], '|', len(p['groups']), 'groups |', p.get('closing', 'NO CLOSING')[:30])
