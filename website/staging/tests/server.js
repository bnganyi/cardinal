// A PLAIN static server for the staging checks: it serves files from dist/ exactly as they are (folder/index.html for clean URLs, a 301 from /folder to /folder/, 404.html with
// HTTP 404 for anything else) and applies the response headers declared in dist/_headers. No history fallback and no rewrites: this proves the pages are independent.
// Text files are sent brotli/gzip compressed when the browser accepts it, so the browser reports realistic transfer sizes.
// Also a mock enquiry endpoint (startMock) for testing the form's real delivery path; it is never part of the site.
const http = require('http'), fs = require('fs'), path = require('path'), zlib = require('zlib');
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'application/javascript', '.json': 'application/json', '.webp': 'image/webp', '.avif': 'image/avif', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.txt': 'text/plain', '.xml': 'application/xml' };
function parseHeaders(root) {   // the Netlify / Cloudflare Pages _headers format: a path pattern, then indented "Name: value" lines
  const rules = []; let cur = null; const f = path.join(root, '_headers'); if (!fs.existsSync(f)) return rules;
  for (const l of fs.readFileSync(f, 'utf8').split('\n')) { if (!l.trim() || l.startsWith('#')) continue; if (/^\s/.test(l)) { const m = /^\s+([^:]+):\s*(.*)$/.exec(l); if (m && cur) cur.h[m[1].trim()] = m[2].trim(); } else { cur = { re: new RegExp('^' + l.trim().replace(/[.+?^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*') + '$'), h: {} }; rules.push(cur); } }
  return rules;
}
exports.start = (root, port) => new Promise(res => {
  const log = [], rules = parseHeaders(root);
  const srv = http.createServer((req, rsp) => {
    const u = new URL(req.url, 'http://x'); let p = decodeURIComponent(u.pathname), status = 200, file = null;
    log.push({ method: req.method, path: p, url: req.url });
    if (p.includes('..')) { rsp.writeHead(400); rsp.end(); return; }
    let fp = path.join(root, p);
    if (fs.existsSync(fp) && fs.statSync(fp).isDirectory()) {
      if (!p.endsWith('/')) { rsp.writeHead(301, { Location: p + '/' + u.search }); rsp.end(); return; }
      fp = path.join(fp, 'index.html');
    }
    if (fs.existsSync(fp) && fs.statSync(fp).isFile() && !path.basename(fp).startsWith('_') ) file = fp; else { file = path.join(root, '404.html'); status = 404; }
    let body = fs.readFileSync(file); const ext = path.extname(file), h = { 'Content-Type': TYPES[ext] || 'application/octet-stream' };
    for (const r of rules) if (r.re.test(p)) Object.assign(h, r.h);
    const ae = req.headers['accept-encoding'] || '';
    if (['.html', '.css', '.js', '.json', '.txt', '.xml', '.svg'].includes(ext)) { if (/\bbr\b/.test(ae)) { body = zlib.brotliCompressSync(body); h['Content-Encoding'] = 'br'; } else if (/gzip/.test(ae)) { body = zlib.gzipSync(body); h['Content-Encoding'] = 'gzip'; } h['Vary'] = 'Accept-Encoding'; }
    h['Content-Length'] = body.length; rsp.writeHead(status, h); rsp.end(req.method === 'HEAD' ? undefined : body);
  });
  srv.listen(port, '127.0.0.1', () => res({ srv, log, base: 'http://127.0.0.1:' + port, close: () => new Promise(r => srv.close(r)) }));
});
// Mock receiving end. mode: ok | lose (stores the first, answers 503; repeats answer ok) | html200 | reject422 | drop (closes the socket) | slow (1.2 s then ok)
// Idempotent: one stored record per Idempotency-Key. Answers CORS preflight, as a cross-origin endpoint must.
exports.startMock = port => new Promise(res => {
  const m = { mode: 'ok', records: [], requests: [] };
  const srv = http.createServer((req, rsp) => {
    const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'Content-Type, Idempotency-Key', 'Access-Control-Allow-Methods': 'POST, OPTIONS' };
    if (req.method === 'OPTIONS') { rsp.writeHead(204, cors); rsp.end(); return; }
    let b = ''; req.on('data', d => b += d); req.on('end', () => {
      let j = null; try { j = JSON.parse(b); } catch (e) { }
      m.requests.push({ key: req.headers['idempotency-key'], body: j, ct: req.headers['content-type'], cookie: req.headers.cookie || '', referer: req.headers.referer || '' });
      const key = req.headers['idempotency-key'], first = !m.records.some(r => r.idempotencyKey === key);
      const send = (code, obj, ct) => { rsp.writeHead(code, { ...cors, 'Content-Type': ct || 'application/json' }); rsp.end(typeof obj === 'string' ? obj : JSON.stringify(obj)); };
      if (m.mode === 'drop') { req.socket.destroy(); return; }
      if (m.mode === 'reject422') { send(422, { error: 'invalid' }); return; }
      if (m.mode === 'html200') { send(200, '<html>fallback</html>', 'text/html'); return; }
      if (first && j) m.records.push(j);
      if (m.mode === 'lose' && first) { send(503, { error: 'try again' }); return; }
      if (m.mode === 'slow') { setTimeout(() => send(first ? 201 : 200, { accepted: true }), 1200); return; }
      send(first ? 201 : 200, { accepted: true });
    });
  });
  srv.listen(port, '127.0.0.1', () => res({ m, close: () => new Promise(r => srv.close(r)), url: 'http://127.0.0.1:' + port + '/enquiry' }));
});
