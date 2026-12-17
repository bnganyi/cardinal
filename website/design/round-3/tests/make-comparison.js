// Compares the study's visitor-facing text with the approved baseline (CRD-WEB-002) and writes ../baseline-comparison.md.
// Run:  NODE_PATH=$(npm root -g) node make-comparison.js
// Reads the baseline from the repository, opens the built study in headless Chromium, and classifies every line of visitor-facing text.
// Internal review notes (ribbons, claims panel, study controls, bracketed placeholders) are not customer copy and are not counted.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const FILE = 'file://' + path.resolve(__dirname, '..', 'index.html');
const BASE = path.resolve(__dirname, '../../../../docs/proposed/CRD-WEB-002_Website_Copy.md');
const PRODUCTS = ['people', 'accord', 'connect', 'trade', 'procurement'];
const ROUTES = ['home'].concat(PRODUCTS, ['contact', 'privacy']);
const SECTION = { 'Home': 'home', 'Cardinal People': 'people', 'Cardinal Accord': 'accord', 'Cardinal Connect': 'connect', 'Cardinal Trade': 'trade', 'Cardinal Procurement': 'procurement', 'Contact and enquiry states': 'contact' };
const TITLE = { home: 'Home', people: 'People', accord: 'Accord', connect: 'Connect', trade: 'Trade', procurement: 'Procurement', contact: 'Contact and enquiry', privacy: 'Privacy page' };

// typographic normalisation: quotes and dashes only (keeps punctuation that carries meaning)
const typo = s => s.replace(/[\u2018\u2019]/g, "'").replace(/[\u201C\u201D]/g, '"').replace(/\u00A0/g, ' ').replace(/[\u2013\u2014]/g, '-').replace(/\s+/g, ' ').trim().toLowerCase();
// loose: letters and digits only
const loose = s => typo(s).replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim();

function parseBaseline(md) {
  const out = []; let sec = null;
  for (let line of md.split('\n')) {
    const h2 = /^## (.*)/.exec(line); if (h2) { const k = h2[1].trim(); if (SECTION[k]) { sec = SECTION[k]; if (sec !== 'home' && sec !== 'contact') out.push({ sec, text: k }) } else if (/^Publication controls/.test(k)) sec = null; else if (sec) out.push({ sec, text: k }); continue }
    if (!sec) continue; line = line.trim(); if (!line) continue;
    if (/^\[(Optional proof)\]/.test(line)) continue; // editorial instruction, not public copy
    line = line.replace(/^\[(Navigation|Footer|Optional disclosure|Boundary illustration)\]\s*/, '');
    line = line.replace(/\[[^\]]*\]/g, m => /^\[(Show a specific|General version|Offer safe retry|Link)/.test(m) || /\[product\]/.test(m) ? m.replace(/^\[(Show a specific[^\]]*|General version[^\]]*|Offer safe retry[^\]]*|Link)\]\s*/, '') : m).trim();
    if (!line) continue;
    const parts = [];
    let t = line.replace(/^#{1,6}\s+/, '').replace(/^-\s+/, '');
    let m;
    if (/^- /.test(line) && (m = /^\*\*(.+?)\*\*\s*[\u2014-]\s*(.*)$/.exec(t))) { parts.push({ kind: 'state', label: m[1], text: m[2] }) } // contact state: label is editorial
    else if ((m = /^\*\*(.+?)\*\*\s*\u2014\s*(.*)$/.exec(t))) { parts.push({ kind: 'text', text: m[1] }); parts.push({ kind: 'text', text: m[2] }) }
    else if ((m = /^\*\*(.+?[.?!])\*\*\s*(.*)$/.exec(t)) && /^- /.test(line)) { parts.push({ kind: 'text', text: m[1] }); if (m[2]) parts.push({ kind: 'text', text: m[2] }) }
    else if (/\*\*.+\*\*.*handles the funds/.test(t)) { t.replace(/\*\*/g, '').split(/(?<=\.)\s+/).forEach(x => parts.push({ kind: 'text', text: x })) }
    else parts.push({ kind: 'text', text: t });
    for (const p of parts) {
      let x = p.text.replace(/\*\*/g, '').replace(/^\*(.+)\*$/, '$1').replace(/\[[^\]]*\]/g, '').trim(); if (!x) continue;
      if (/^Navigation|^Products \u00b7 Company/.test(x) && sec === 'home') { x.split(' \u00b7 ').forEach(y => out.push({ sec, text: y.trim() })); continue }
      if (sec === 'contact' && /^Topic|^Your name/.test(x)) { x.replace(/^\w+ \u2014 /, '').split(' \u00b7 ').forEach(y => out.push({ sec, text: y.replace(/^(Topic|Your name|Email|Organisation or group \(optional\)|Message)\s*\u2014?\s*/, '').trim() || y })); continue }
      out.push({ sec, text: x, label: p.label });
    }
  }
  return out;
}

// Declared additions: visitor-facing text that is not in the baseline. Anything not matched here fails the check.
const ADD = [
  [/^skip to main content$/, 'Accessibility', 'Skip link for keyboard and screen-reader users.', 'Ordinary; keep'],
  [/^cardinal \u203a products \u203a (people|accord|connect|trade|procurement)$|^cardinal › products › /, 'Navigation', 'Breadcrumb so a visitor can return to Home and Products.', 'Ordinary; keep'],
  [/^other cardinal products$/, 'Navigation', 'Heading above links to the other four products (five peers, WEB-05).', 'Ordinary; keep'],
  [/^what (people|trade|procurement) covers$/, 'Structure', 'Heading above the capability list so the list has a landmark for headings navigation. The baseline has no heading here.', 'Strategy to accept or remove'],
  [/^who does what$/, 'Structure', 'Heading for the boundary illustration. The three statements are baseline.', 'Strategy to accept or remove'],
  [/^try it: what can the counter still sell\?$/, 'Control label', 'Opens the optional Trade proof. The baseline gives the scenario, not a label.', 'Proposal; Strategy to approve label'],
  [/^simulated example (invented (members and amounts|stock, prices and customer)\. not an? (accord|trade) screen\.|a fictional distributor\. invented stock, prices and customer\. not a trade screen\.)$/, 'Mandatory warning', 'Label and statement on every example so it cannot be mistaken for a product screen.', 'Required; keep'],
  [/^simulated example$/, 'Mandatory warning', 'Label on every example so it cannot be mistaken for a product screen.', 'Required; keep'],
  [/^invented (members and amounts|stock, prices and customer)\. not an? (accord|trade) screen\.$|^a fictional distributor\. invented stock, prices and customer\. not a trade screen\.$/, 'Mandatory warning', 'States the records are invented and the example is not a product screen.', 'Required; keep'],
  [/^(stage|before identification|after confirmation and allocation)$/, 'Proposal', 'Proposed Accord illustration controls.', 'Proposal'],
  [/^a distributor has 12 units, eight committed to a wholesale order\. use the counter, the warehouse and the till in any order\.$/, 'Simulated control', 'Scenario sentence taken from the baseline brief for the optional Trade proof (12 units, eight committed), plus guidance for operating the simulation.', 'Proposal; Trade owner to verify'],
  [/^use the counter, the warehouse and the till in any order\.$/, 'Simulated control', 'Guidance for operating the Trade simulation.', 'Proposal; Trade owner to verify'],
  [/^(stock|delivery|money|on hand|committed to the order|available to the counter|ordered|delivered|still to deliver|invoiced|paid|to collect|at the counter|deliver to the wholesale customer|customer pays|units|kes|try to sell|record delivery|record payment|start again|what has happened)$/, 'Simulated control', 'Labels of the Trade simulation. Baseline asks to show availability, delivery and payment distinct.', 'Proposal; Trade owner to verify'],
  [/^(a walk-in customer asks for some units|send part of the order from the warehouse|record money received against the invoice)\.$/, 'Simulated control', 'One-line explanation on each simulated action.', 'Proposal; Trade owner to verify'],
  [/^money $|^money$/, 'Simulated control', 'Heading of the money board.', 'Proposal; Trade owner to verify'],
  [/^start here\. try to sell 6 units at the counter and see what happens\.$|^12 units on hand\. 8 are committed to a wholesale order\.$/, 'Dynamic state', 'First message and first log line of the Trade simulation.', 'Proposal; Trade owner to verify'],
  [/^(12|8|4|0|[0-9,]+)$/, 'Simulated control', 'Figures in the Trade simulation (12 / 8 / 4 start; others follow the actions).', 'Proposal; Trade owner to verify'],
  [/^mist|^privacy notice$/, 'Placeholder', 'Title of the privacy page; the notice itself does not exist.', 'Placeholder; Strategy writes the notice'],
  [/^this page is outside the study\. the notice will be written by strategy/, 'Placeholder', 'Says the privacy notice does not exist yet, so nobody reads it as one.', 'Required warning; keep until a real notice'],
  [/^back to (the homepage|cardinal (people|accord|connect|trade|procurement))$/, 'Navigation', 'Return link in the enquiry receipt and the privacy page.', 'Ordinary; keep'],
  [/^complete the highlighted fields so we can reply$|^(enter your name|enter your email address|enter an email address in the form name@example\.com|enter a short message|write a little more, at least a short sentence)\.?$/, 'Dynamic state', 'Field messages. The baseline asks for a specific message beside each affected field and gives the summary wording.', 'Strategy to confirm wording'],
  [/^another way to reach us/, 'Placeholder', 'Internal placeholder for a monitored channel. Shown only in review mode.', 'Internal'],
  [/^send enquiry$|^sending your enquiry\.\.\.$|^sending your enquiry\u2026$/, 'Baseline', '', ''],
  [/^[\u26a0\u25b6\u2192\u203a\u2039\u2022\u00b7]$/, 'Decoration', 'Icon or arrow, hidden from assistive technology.', 'Ordinary'],
  [/^(start here|sold [0-9]+ units?|delivered [0-9]+ units?|recorded kes [0-9,]+|enter .*|only .*|the counter can offer .*|the order is fully delivered|there is nothing to collect yet|counter asked for .*|counter sold .*|delivered .* to the wholesale customer.*|customer paid kes .*)/, 'Dynamic state', 'Trade simulation message or log line.', 'Proposal; Trade owner to verify'],
  [/^(close|study controls)$/, 'Study', 'Study-only control.', 'Internal'],
];
// Notes on what each proposal adds (shown when Proposals is on)
const PROP = [
  [/^who it is for$|^employers, with|^chamas and investment groups first|^finance and operations teams, and|^retailers and distributors: owners|^procurement teams and committees, requesting/, 'Audience line', 'Audience of each product, from the buyer notes in CRD-MSG-002. Not in CRD-WEB-002.', 'Founder to approve as public copy'],
  [/^a rule you can check$|^a change in payroll cost is explained|^a payment that cannot be identified|^a repeated notification never|^stock committed to an order is not offered|^an award is recorded against the published/, 'Rule line', 'One checkable sentence per product, from the approved requirements. A requirement can support a demonstration but cannot approve public copy.', 'Founder to approve; Procurement lacks evidence'],
  [/^direction$/, 'Label', 'Tag on the "Where we\'re headed" heading.', 'Strategy to accept or remove'],
  [/^proposed/, 'Label', 'Review label, not customer copy.', 'Internal'],
  [/^\[registered company name/, 'Label', 'Internal placeholder, shown only in review or proposals view.', 'Internal'],
  [/^another way to reach us/, 'Label', 'Internal placeholder, shown only in review or proposals view.', 'Internal'],
  [/^(a few sentences is enough|nothing you typed has been lost)\.$/, 'Enquiry addition', 'Extra helper wording on the form.', 'Strategy to decide'],
  [/offline|nothing has reached us/, 'Enquiry addition', 'Offline detail. The baseline states the "Not sent" message only.', 'Strategy to decide'],
  [/sending again is safe/, 'Enquiry promise', 'A customer promise that a retry keeps one record. Needs a verified receiving side.', 'Do not use until verified'],
  [/^topic:|booked appointment|matched your earlier attempt/, 'Enquiry addition', 'Receipt extensions. The baseline receipt gives the confirmed sentence only.', 'Strategy to decide'],
  [/before identification|after confirmation and allocation|received, not yet identified|confirmed and allocated|outstanding on the member|contribution due|stays separate from the member.s balance until it is identified|^kes [0-9,]+$/, 'Accord illustration', 'Two stages of the example: KES 5,000 outstanding while KES 3,000 is unidentified; KES 2,000 outstanding only after confirmation and allocation.', 'Proposal; Accord owner to verify'],
  [/1,000 a unit|proposed price/, 'Trade price', 'Invented unit price so the money board can show invoiced and to collect (fixture from SFC 001 worked example W2).', 'Proposal; Trade owner to verify'],
];

async function pageLines(p, route, { open = false, proposals = false } = {}) {
  await p.goto('about:blank'); await p.goto(FILE + '#' + route);
  await p.evaluate(([o, pr]) => { window.__study.setOpt('proposals', pr ? 'on' : 'off'); window.__study.setDemos(o); }, [open, proposals]);
  if (open && proposals && route === 'accord') await p.evaluate(() => document.querySelector('[data-stage=after]').click());
  const txt = await p.evaluate(() => { const r = document.querySelector('.route.on'); const add = (el) => el ? el.innerText : ''; return [add(document.querySelector('.hdr')), r.innerText, add(document.querySelector('.ftr'))].join('\n') });
  return txt.split('\n').map(x => x.replace(/\s+/g, ' ').trim()).filter(Boolean);
}
// Remove every baseline passage found in the line; what is left (if anything) is added text.
function remainder(line, baseTexts) { let l = ' ' + typo(line) + ' '; for (const t of baseTexts) { if (t.length >= 12 && l.includes(t)) l = l.split(t).join(' ') } return l.replace(/\s+/g, ' ').trim() }
const empty = x => !x.replace(/[^a-z0-9]/g, '');
function group(rows) { const g = new Map(); for (const r of rows) { const k = [r.route, r.kind, r.reason, r.status].join('\u0001'); if (!g.has(k)) g.set(k, { ...r, texts: [] }); g.get(k).texts.push(r.text) } return [...g.values()] }
const classify = (line, table) => { const l = typo(line); for (const [re, kind, reason, status] of table) if (re.test(l)) return { kind, reason, status }; return null };

async function run() {
  const base = parseBaseline(fs.readFileSync(BASE, 'utf8'));
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage();
  const baseSorted = base.map(x => typo(x.text)).sort((a, b) => b.length - a.length); const all = base.map(x => typo(x.text)).join(' | '); const allLoose = base.map(x => loose(x.text)).join(' | ');
  const view = {}; // route -> {closed, open, openProp}
  for (const r of ROUTES) { view[r] = { closed: await pageLines(p, r), open: await pageLines(p, r, { open: true }), prop: await pageLines(p, r, { open: true, proposals: true }) } }
  const baseText = r => ({ closed: view[r].closed.map(typo).join(' '), open: view[r].open.map(typo).join(' ') });

  // 1. baseline passages: verbatim / typographic / not shown
  const bySec = {}; const missing = [];
  for (const x of base) {
    if (x.label && /state/.test('state')) { /* contact state: the label is editorial */ }
    const r = x.sec; const t = typo(x.text); const hay = view[r].open.map(typo).join(' ');
    const dyn = r === 'contact' && x.label; // dynamic states are checked separately below
    const rec = bySec[r] = bySec[r] || { v: 0, t: 0, n: 0, dyn: 0 };
    if (dyn) { rec.dyn++; continue }
    if (hay.includes(t)) rec.v++; else if (loose(view[r].open.join(' ')).includes(loose(x.text))) { rec.t++; missing.push({ sec: r, text: x.text, status: 'typographic' }) } else { rec.n++; missing.push({ sec: r, text: x.text, status: 'not shown or altered' }) }
  }

  // 2. additions visible in the default view (examples open so the optional proofs count)
  const adds = []; const unclassified = [];
  for (const r of ROUTES) { const seen = new Set(); for (const line of view[r].open) { const l = typo(line); if (seen.has(l)) continue; seen.add(l); if (all.includes(l) || allLoose.includes(loose(line))) continue; const rem = remainder(line, baseSorted); if (empty(rem)) continue; const c = classify(rem, ADD); if (c && c.kind === 'Baseline') continue; if (c) adds.push({ route: r, text: rem === l ? line : rem, ...c }); else unclassified.push({ route: r, text: rem }) } }

  // 3. proposals: lines that appear only when Proposals is on
  const props = []; const propUn = [];
  for (const r of ROUTES) { const have = new Set(view[r].open.map(typo)); const seen = new Set(); for (const line of view[r].prop) { const l = typo(line); if (have.has(l) || seen.has(l)) continue; seen.add(l); const c = classify(line, PROP); if (c) { if (c.kind !== 'Label') props.push({ route: r, text: line, ...c }) } else propUn.push({ route: r, text: line }) } }

  // 4. dynamic states
  const dyn = [];
  // Trade
  await p.goto('about:blank'); await p.goto(FILE + '#trade'); await p.evaluate(() => window.__study.setDemos(true));
  const tm = async (label, act) => { await act(); const t = (await p.textContent('#t-msg')).replace(/\s+/g, ' ').trim(); dyn.push({ where: 'Trade example', state: label, text: t }) };
  dyn.push({ where: 'Trade example', state: 'Start', text: (await p.textContent('#t-msg')).replace(/\s+/g, ' ').trim() });
  await tm('Counter asks for 6 (refused)', async () => { await p.fill('#t-q', '6'); await p.click('#t-sell') });
  await tm('Counter asks for 13 (more than the shelf)', async () => { await p.fill('#t-q', '13'); await p.click('#t-sell') });
  await tm('Counter sells 4', async () => { await p.fill('#t-q', '4'); await p.click('#t-sell') });
  await p.click('#t-reset');
  await tm('Delivery of 5', async () => { await p.fill('#t-d', '5'); await p.click('#t-del') });
  await tm('Payment of KES 2,500', async () => { await p.fill('#t-p', '2500'); await p.click('#t-pay') });
  await tm('Payment larger than the balance', async () => { await p.fill('#t-p', '9999'); await p.click('#t-pay') });
  await tm('Delivery larger than what is left', async () => { await p.fill('#t-d', '4'); await p.click('#t-del') });
  await p.click('#t-reset');
  await tm('Payment before any delivery', async () => { await p.fill('#t-p', '500'); await p.click('#t-pay') });
  // Contact states, baseline view and proposals view
  const formStates = async (proposals) => {
    const out = []; const get = async () => (await p.innerText('#status')).replace(/\s+/g, ' ').trim();
    const mkp = async (hash) => { await p.goto('about:blank'); await p.goto(FILE + hash); await p.evaluate(pr => window.__study.setOpt('proposals', pr ? 'on' : 'off'), proposals) };
    const fill = async () => { await p.fill('#f-name', 'A Tester'); await p.fill('#f-email', 'a@example.com'); await p.fill('#f-msg', 'A short test message here.') };
    await mkp('#contact-accord'); await p.click('#send'); out.push(['Missing details', (await p.innerText('#summary')).replace(/\s+/g, ' ').trim()]);
    await fill(); const ob = p.waitForSelector('#status:not([hidden])'); await p.click('#send'); out.push(['Sending', (await p.textContent('#send')).trim()]); await ob; out.push(['Confirmed', await get()]);
    await mkp('#contact-accord'); await p.evaluate(() => { const s = document.querySelector('#s-out'); s.value = 'fail' }); await fill(); await p.click('#send'); await p.waitForSelector('#status:not([hidden])'); out.push(['Not sent', await get()]);
    await mkp('#contact-accord'); await p.evaluate(() => { document.querySelector('#s-out').value = 'unk' }); await fill(); await p.click('#send'); await p.waitForSelector('#status:not([hidden])', { timeout: 8000 }); out.push(['Delivery uncertain', await get()]);
    await mkp('#contact-accord'); await fill(); await ctx.setOffline(true); await p.click('#send'); await p.waitForSelector('#status:not([hidden])'); out.push(['Offline', await get()]); await ctx.setOffline(false);
    return out;
  };
  const fb = await formStates(false); const fp = await formStates(true);
  const BASESTATE = {}; base.filter(x => x.label).forEach(x => BASESTATE[x.label] = x.text);
  const states = fb.map(([name, text], i) => ({ name, baseline: BASESTATE[name === 'Offline' ? 'Not sent' : name] || '', shown: text, proposals: fp[i][1] }));
  await b.close();

  // ---- write the report ----
  const L = []; const w = x => L.push(x);
  const nBase = base.length; const verb = Object.values(bySec).reduce((a, x) => a + x.v, 0), typ = Object.values(bySec).reduce((a, x) => a + x.t, 0), nf = Object.values(bySec).reduce((a, x) => a + x.n, 0), dn = Object.values(bySec).reduce((a, x) => a + x.dyn, 0);
  w('# Round 3 study: comparison with the approved baseline (CRD-WEB-002 v0.4)\n');
  w('Generated by `tests/make-comparison.js` from the built study. It compares the visitor-facing text of the **default (baseline) view** with CRD-WEB-002 v0.4, then lists what the **Proposals** switch adds. Internal review notes (the claims panel, study controls, bracketed placeholders and the review ribbons) are not customer copy and are not counted.\n');
  w('Open the two views: [`index.html`](../index.html) is the baseline view; [`index.html?view=proposals`](../index.html?view=proposals) shows the proposals, each with a "Proposed" label. The switch is also under **Study controls > Proposals**.\n');
  w('## 1. Summary\n');
  w('| Measure | Count |\n|---|---|');
  w(`| Approved baseline passages compared (from CRD-WEB-002 v0.4) | ${nBase} |`);
  w(`| Shown word for word in the default view | ${verb} |`);
  w(`| Shown with a typographic difference only | ${typ} |`);
  w(`| Not shown, or altered | ${nf} |`);
  w(`| Enquiry states checked separately (section 5) | ${dn} |`);
  w(`| Visitor-facing lines in the default view that are not baseline (section 3, grouped there) | ${adds.length} lines, all declared; ${unclassified.length} undeclared |`);
  w(`| Text that appears only when Proposals is shown (section 4) | ${props.length} lines, ${propUn.length} unexplained |\n`);
  w('## 2. Baseline passages that are not shown word for word\n');
  if (!missing.length) w('None.\n'); else { w('| Page | Baseline text | Status | Note |\n|---|---|---|---|'); for (const m of missing) w(`| ${TITLE[m.sec]} | ${m.text.replace(/\|/g, '/')} | ${m.status} | ${noteFor(m)} |`); w('') }
  w('### Unchanged content, by section\n');
  w('| Page | Passages | Word for word | Typographic only | Not shown or altered | Enquiry states |\n|---|---|---|---|---|---|');
  for (const r of Object.keys(bySec)) { const x = bySec[r]; w(`| ${TITLE[r]} | ${x.v + x.t + x.n + x.dyn} | ${x.v} | ${x.t} | ${x.n} | ${x.dyn} |`) }
  w('');
  w('### Typographic and layout differences that are by design\n');
  w('- The baseline writes "Where we\'re starting · Chamas and investment groups" on one line. The study stacks the two parts as a small heading above a title. The words are the same.');
  w('- Each capability title ends with a full stop, as in the baseline ("**Get people ready to work.** …"). The study shows the title and the sentence as two blocks.');
  w('- The baseline puts a button (**Ask about X**) after the closing sentence. The study puts the same words as an inline link in that sentence, and keeps the button after the lede. Each label appears twice per product page in both.');
  w('- Category lines appear in a small coloured style under each product name; the text is the baseline text.');
  w('- Product names, the tagline, the opening paragraph, About Cardinal and the five product descriptions are word for word.\n');
  w('## 3. Visitor-facing text in the default view that is not in the baseline\n');
  w('Each is declared in `tests/make-comparison.js` with a reason and decision status. An undeclared line fails the check in `run-tests.js`.\n');
  w('| Page | Text | Kind | Reason | Decision status |\n|---|---|---|---|---|');
  for (const a of group(adds)) w(`| ${TITLE[a.route]} | ${a.texts.map(t => t.replace(/\|/g, '/')).join(' \u00b7 ')} | ${a.kind} | ${a.reason} | ${a.status} |`);
  if (unclassified.length) { w('\n**Undeclared lines (these need a decision):**\n'); unclassified.forEach(u => w(`- ${TITLE[u.route]}: ${u.text}`)) }
  w('');
  w('## 4. What the Proposals switch adds\n');
  w('| Page | Text | Kind | Reason | Decision status |\n|---|---|---|---|---|');
  for (const a of group(props)) w(`| ${TITLE[a.route]} | ${a.texts.map(t => t.replace(/\|/g, '/')).join(' \u00b7 ')} | ${a.kind} | ${a.reason} | ${a.status} |`);
  if (propUn.length) { w('\n**Unexplained lines:**\n'); propUn.forEach(u => w(`- ${TITLE[u.route]}: ${u.text}`)) }
  w('');
  w('## 5. Dynamic states\n');
  w('### Enquiry states\n');
  w('| State | Approved baseline text | Shown in the default view | With Proposals shown |\n|---|---|---|---|');
  for (const s of states) w(`| ${s.name} | ${s.baseline.replace(/\|/g, '/') || 'The baseline has no separate offline text; "Not sent" is used'} | ${s.shown.replace(/\|/g, '/')} | ${s.proposals.replace(/\|/g, '/')} |`);
  w('\nThe field messages beside each field (for example "Enter your name.") are drafted for the study; the baseline asks for a specific message beside each affected field without giving the wording. "Another way to reach us" is an internal placeholder and shows only in review mode.\n');
  w('### Trade example states (simulated; all wording is a proposal for the Trade owner to verify)\n');
  w('| State | Message shown |\n|---|---|');
  for (const d of dyn) w(`| ${d.state} | ${d.text.replace(/\|/g, '/')} |`);
  w('\nThe baseline asks for this proof in one sentence: 12 units, eight committed, delivering five of the eight, keeping availability, delivery and payment distinct. The scenario sentence is baseline; the messages above are not.\n');
  w('## 6. How to read the decision status\n');
  w('- **Ordinary; keep / Required; keep:** navigation, accessibility and warning text that every page needs. Approval of an experiment does not amend CRD-WEB-002; Strategy records accepted changes after founder approval.');
  w('- **Proposal:** wording or content the study adds to make a point. Hidden by default.');
  w('- **Strategy to decide / Do not use until verified:** customer-facing promises or extras. None is shown in the default view.');
  w('- **Internal / Placeholder:** not customer copy.');
  const md = L.join('\n') + '\n';
  return { md, summary: { nBase, verb, typ, nf, dn, adds: adds.length, unclassified, props: props.length, propUn, missing }, bySec };
}
function noteFor(m) { if (/General enquiry/.test(m.text)) return 'Same six topics. General enquiry is listed first so that it is the default.'; if (/Where we.re starting/.test(m.text)) return 'Same words; stacked as a small heading above a title (layout).'; return '' }
module.exports = { run };
if (require.main === module) run().then(r => { fs.writeFileSync(path.resolve(__dirname, '..', 'baseline-comparison.md'), r.md); console.log(JSON.stringify({ ...r.summary, missing: r.summary.missing.length })); if (r.summary.unclassified.length || r.summary.propUn.length) { console.log('UNDECLARED:', JSON.stringify(r.summary.unclassified.concat(r.summary.propUn), null, 1)); process.exitCode = 1 } }).catch(e => { console.error(e); process.exit(2) });
