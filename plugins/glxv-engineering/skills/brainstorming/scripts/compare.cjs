'use strict';
// Local-only comparison of explicitly selected HTML mockups. No dependencies.
const fs = require('node:fs');
const crypto = require('node:crypto');
const http = require('node:http');
const path = require('node:path');

const locale = path.resolve(__dirname, '../../../locale.txt');
const pt = fs.existsSync(locale) && fs.readFileSync(locale, 'utf8').trim() === 'pt-br';
const args = process.argv.slice(2);
if (args[0] === '--help' || args.length < 2 || args.length > 4) {
  console.error(pt ? 'Uso: node compare.cjs a.html b.html [c.html] [d.html]' : 'Usage: node compare.cjs first.html second.html [third.html] [fourth.html]');
  process.exit(args[0] === '--help' ? 0 : 2);
}
const files = args.map(f => path.resolve(f));
const route = '/' + crypto.randomBytes(32).toString('hex') + '/';
const letters = 'ABCD'.slice(0, files.length);
const sessionMinutes = 20;
let origin;

function snapshot() {
  const screens = files.map(f => {
    const info = fs.lstatSync(f);
    if (!f.toLowerCase().endsWith('.html') || !info.isFile() ||
        info.size < 1 || info.size > 512 * 1024) throw Error(pt ? 'Arquivo HTML inválido' : 'Invalid HTML file');
    return new TextDecoder('utf-8', {fatal: true}).decode(fs.readFileSync(f));
  });
  const revision = crypto.createHash('sha256').update(JSON.stringify(screens)).digest('hex');
  return {screens, revision};
}

function escapeAttribute(value) {
  return value.replaceAll('&', '&amp;').replaceAll('"', '&quot;')
    .replaceAll('<', '&lt;').replaceAll('>', '&gt;');
}

function render({screens, revision}, nonce) {
  const panels = screens.map((html, i) => `
    <article>
      <h2>${pt ? 'Alternativa' : 'Option'} ${letters[i]}</h2>
      <iframe sandbox referrerpolicy="no-referrer" title="${pt ? 'Alternativa' : 'Option'} ${letters[i]}"
        srcdoc="${escapeAttribute(html)}"></iframe>
      <button type="button" aria-pressed="false" value="${letters[i]}">${pt ? 'Escolher' : 'Select'} ${letters[i]}</button>
    </article>`).join('');
  return `<!doctype html><html lang="${pt ? 'pt-BR' : 'en'}"><head><meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>GLXV Studio · ${pt ? 'Comparação' : 'Comparison'}</title>
  <style>
    *{box-sizing:border-box}body{margin:0;background:#101319;color:#eef4ff;font:16px system-ui}
    main{max-width:1550px;margin:auto;padding:clamp(16px,3vw,46px)}
    header{color:#81b5ff;font-weight:700;letter-spacing:.15em;font-size:13px}
    h1{font-size:clamp(24px,3.5vw,46px);margin:10px 0}h2{font-size:18px}
    section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:22px}
    article{background:#191e27;border:1px solid #343e50;padding:0 16px 16px;border-radius:14px}
    iframe{display:block;border:0;background:white;width:100%;height:52vh;border-radius:6px}
    button{background:#283347;color:white;font:inherit;padding:11px;width:100%;margin-top:14px;
      border:1px solid #547395;border-radius:8px;cursor:pointer}
    button:hover,button[aria-pressed=true]{background:#1552cc}button:focus-visible{outline:3px solid #82dfff}
    p{color:#bed0e6}
  </style></head><body>
  <main><header>GLXV STUDIO / DESIGN</header><h1>${pt ? 'Compare as alternativas' : 'Compare options'}</h1>
  <p id="status" role="status">${pt ? 'Confira as prévias e escolha uma opção. A seleção pode ser alterada.' : 'Review the previews and choose an option. You can change your selection.'}</p>
  <section>${panels}</section></main>
  <script nonce="${nonce}">
    const current = '${revision}';
    const statusLine = document.getElementById('status');
    const buttons = [...document.querySelectorAll('button')];
    let busy = false;
    for (const button of buttons) button.onclick = async () => {
      if (busy) return;
      busy = true;
      try {
        const response = await fetch('./choose/' + current + '/' + button.value, {method: 'POST'});
        if (response.status === 409) return location.reload();
        if (!response.ok) throw Error();
        buttons.forEach(b => b.setAttribute('aria-pressed', String(b === button)));
        statusLine.textContent = '${pt ? 'Seleção registrada nesta versão: ' : 'Choice recorded for this revision: '}' + button.value + '.';
      } catch {
        statusLine.textContent = '${pt ? 'Seleção sem confirmação. Verifique a sessão local.' : 'Choice unconfirmed. Check the local session.'}';
      } finally { busy = false; }
    };
    async function watch() {
      try {
        const response = await fetch('./', {method:'HEAD', cache:'no-store'});
        if (!response.ok) throw Error();
        if (response.headers.get('X-Revision') !== current) return location.reload();
        setTimeout(watch, 2500);
      } catch {
        statusLine.textContent = '${pt ? 'Prévia indisponível. Confira os arquivos e recarregue a página.' : 'Preview unavailable. Check the files and reload the page.'}';
      }
    }
    setTimeout(watch, 2500);
  </script></body></html>`;
}

try { snapshot(); } catch {
  console.error(pt ? 'Use de 2 a 4 arquivos .html UTF-8 legíveis de 1 byte a 512 KiB cada, sem links simbólicos.' : 'Use 2 to 4 readable UTF-8 .html files, 1 byte to 512 KiB each. No file links.');
  process.exit(2);
}
const server = http.createServer((req, res) => {
  const nonce = crypto.randomBytes(18).toString('base64');
  res.setHeader('Content-Security-Policy', "default-src 'none'; script-src 'nonce-" + nonce +
    "'; style-src 'unsafe-inline'; img-src data:; frame-src 'self' about:; connect-src 'self'; " +
    "object-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'");
  res.setHeader('Referrer-Policy', 'no-referrer');
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Cache-Control', 'no-store');
  const stop = code => { res.writeHead(code); res.end(); };
  if ('http://' + req.headers.host !== origin || !req.url.startsWith(route)) return stop(404);
  if (req.headers.origin && req.headers.origin !== origin) return stop(403);
  if (req.headers['transfer-encoding'] || Number(req.headers['content-length'] || 0) !== 0)
    return stop(400);
  const tail = req.url.slice(route.length);
  const match = /^choose\/([0-9a-f]{64})\/([A-D])$/.exec(tail);
  const choose = req.method === 'POST' && match && letters.includes(match[2]);
  if (!choose && (tail || !['GET','HEAD'].includes(req.method))) return stop(404);
  if (choose && req.headers.origin !== origin) return stop(403);
  let screen;
  try { screen = snapshot(); } catch { return stop(503); }
  res.setHeader('X-Revision', screen.revision);
  if (choose) {
    if (match[1] !== screen.revision) return stop(409);
    console.log(JSON.stringify({event:'choice', choice:match[2], revision:screen.revision,
                                time:new Date().toISOString()}));
    return stop(204);
  }
  res.writeHead(200, {'Content-Type':'text/html; charset=utf-8'});
  res.end(req.method === 'HEAD' ? undefined : render(screen, nonce));
});
server.requestTimeout = 10000;
server.headersTimeout = 10000;
server.listen(0, '127.0.0.1', () => {
  origin = 'http://127.0.0.1:' + server.address().port;
  console.log(JSON.stringify({event:'ready', url:origin + route, minutes:sessionMinutes}));
});
function shutdown() {
  server.close();
  server.closeAllConnections();
}
process.once('SIGINT', shutdown);
process.once('SIGTERM', shutdown);
setTimeout(shutdown, sessionMinutes * 60000).unref();
