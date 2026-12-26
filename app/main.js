// Wielki Quiz – aplikacja na komputer (Electron).
// Przy starcie sprawdza, czy w repozytorium GitHub jest nowsza wersja gry,
// pobiera ją do folderu użytkownika i uruchamia. Bez internetu działa ostatnia pobrana wersja.
// Każda wersja ma własny folder gra-X.Y.Z, a działająca gra nigdy nie jest podmieniana ani kasowana (od 1.2.1).
const { app, BrowserWindow, shell, Menu, net } = require('electron');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const BASE = process.env.WQ_UPDATE_URL || 'https://raw.githubusercontent.com/jakubnawrot94-wq/wielki-quiz/main/game/';
const BUNDLED = path.join(__dirname, 'game');
const dane = () => app.getPath('userData');
const CHECK_MS = 8000;   // tyle czekamy na odpowiedź, czy jest nowa wersja
const POBIERZ_MS = 25000; // tyle czekamy na samo pobieranie; potem rusza dotychczasowa gra, a nowa będzie przy następnym starcie
const NUMER = /^\d+\.\d+\.\d+$/, NAZWA = /^\w[\w.-]*$/;

function wersja(dir) {
  try { const v = JSON.parse(fs.readFileSync(path.join(dir, 'version.json'), 'utf8')); return NUMER.test(v.version || '') ? v : null; } catch (e) { return null; }
}
function cmp(a, b) {
  const x = String(a).split('.').map(Number), y = String(b).split('.').map(Number);
  for (let i = 0; i < 3; i++) { const d = (x[i] || 0) - (y[i] || 0); if (d) return d; }
  return 0;
}
const pliki = v => Array.isArray(v.files) && v.files.length ? v.files : ['index.html'];
const suma = buf => crypto.createHash('sha256').update(buf).digest('hex');
function kompletna(dir, v) {
  return ['index.html', ...pliki(v)].every(f => { try { return NAZWA.test(f) && fs.statSync(path.join(dir, f)).size > 0; } catch (e) { return false; } });
}
// Pobrane wersje od najnowszej. „game” i „game.tmp” zostały po programie 1.2.0; version.json zapisujemy na końcu, więc folder bez niego jest niedokończony.
function pobrane() {
  let l = [];
  try { l = fs.readdirSync(dane()).filter(n => n === 'game' || n === 'game.tmp' || /^gra-\d+\.\d+\.\d+$/.test(n)); } catch (e) {}
  return l.map(n => { const dir = path.join(dane(), n), v = wersja(dir); return v && kompletna(dir, v) ? { dir, ver: v.version, v } : null; })
    .filter(Boolean).sort((a, b) => cmp(b.ver, a.ver));
}
function best() {
  const v = wersja(BUNDLED) || { version: '0.0.0' }, p = pobrane()[0];
  return p && cmp(p.ver, v.version) > 0 ? p : { dir: BUNDLED, ver: v.version, v };
}
// Zostają dwie najnowsze pobrane wersje. Sprzątamy tylko przy starcie, zanim gra się wczyta.
function sprzataj(teraz) {
  const zostaw = new Set([teraz.dir, ...pobrane().slice(0, 2).map(p => p.dir)]);
  let l = [];
  try { l = fs.readdirSync(dane()).filter(n => /^(game|game\.tmp|gra-\d+\.\d+\.\d+|nowa-\d+)$/.test(n)); } catch (e) {}
  for (const n of l) {
    const d = path.join(dane(), n);
    if (zostaw.has(d)) continue;
    try { if (n.startsWith('nowa-') && Date.now() - fs.statSync(d).mtimeMs < 600000) continue; fs.rmSync(d, { recursive: true, force: true }); } catch (e) {}
  }
}
async function get(url, ms) {
  const ctl = new AbortController();
  const t = setTimeout(() => ctl.abort(), ms);
  try {
    const r = await net.fetch(url + (url.includes('?') ? '&' : '?') + 't=' + Date.now(), { signal: ctl.signal, cache: 'no-store' });
    if (!r.ok) throw new Error('HTTP ' + r.status);
    return Buffer.from(await r.arrayBuffer());
  } finally { clearTimeout(t); }
}
async function nowsza(local) {
  const r = JSON.parse((await get(BASE + 'version.json', 6000)).toString('utf8'));
  return r && NUMER.test(r.version || '') && r.sha256 && cmp(r.version, local.ver) > 0 ? r : null;
}
// Pobiera tylko pliki, które się zmieniły; resztę bierze z obecnej wersji. Zwraca folder gotowej gry.
async function pobierz(remote, local) {
  const cel = path.join(dane(), 'gra-' + remote.version), tmp = path.join(dane(), 'nowa-' + process.pid);
  fs.rmSync(tmp, { recursive: true, force: true });
  fs.mkdirSync(tmp, { recursive: true });
  try {
    await Promise.all([...new Set(['index.html', ...pliki(remote)])].map(async f => {
      if (!NAZWA.test(f)) throw new Error('zła nazwa pliku ' + f);
      let buf = null;
      try { buf = fs.readFileSync(path.join(local.dir, f)); } catch (e) {}
      if (!buf || suma(buf) !== remote.sha256[f]) buf = await get(BASE + f, 120000);
      if (suma(buf) !== remote.sha256[f]) throw new Error('suma kontrolna się nie zgadza: ' + f);
      fs.writeFileSync(path.join(tmp, f), buf);
    }));
    fs.writeFileSync(path.join(tmp, 'version.json'), JSON.stringify(remote));
    const jest = wersja(cel);
    if (!(jest && kompletna(cel, jest))) { fs.rmSync(cel, { recursive: true, force: true }); fs.renameSync(tmp, cel); }
    return { dir: cel, ver: remote.version, v: remote };
  } finally { try { fs.rmSync(tmp, { recursive: true, force: true }); } catch (e) {} }
}
const najwyzej = (p, ms) => { let t; return Promise.race([p, new Promise(r => { t = setTimeout(() => r(null), ms); })]).finally(() => clearTimeout(t)); };

const SPLASH = 'data:text/html;charset=utf-8,' + encodeURIComponent(
  '<html><body style="margin:0;height:100vh;display:flex;align-items:center;justify-content:center;background:#2a1a0c;color:#f6e7c8;font:600 18px Segoe UI,sans-serif">Sprawdzam aktualizacje…</body></html>');

async function create() {
  const win = new BrowserWindow({
    width: 1400, height: 900, minWidth: 900, minHeight: 600,
    title: 'Wielki Quiz', backgroundColor: '#2a1a0c', autoHideMenuBar: true,
    icon: path.join(__dirname, 'game', 'icon.png'),
    webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true }
  });
  Menu.setApplicationMenu(null);
  win.webContents.setWindowOpenHandler(({ url }) => { if (/^https?:/.test(url)) shell.openExternal(url); return { action: 'deny' }; });
  win.webContents.on('will-navigate', (e, url) => { if (!url.startsWith('file:') && !url.startsWith('data:')) { e.preventDefault(); shell.openExternal(url); } });
  win.webContents.on('before-input-event', (e, i) => {
    if (i.type === 'keyDown' && i.key === 'F11') { win.setFullScreen(!win.isFullScreen()); e.preventDefault(); }
  });
  await win.loadURL(SPLASH);
  const local = best();
  sprzataj(local);
  let gra = local, nowa = null;
  try {
    const remote = await najwyzej(nowsza(local), CHECK_MS);
    if (remote) {
      win.webContents.executeJavaScript('document.body.textContent=' + JSON.stringify('Pobieram nową wersję ' + remote.version + '…')).catch(() => {});
      const p = pobierz(remote, local);
      p.catch(e => console.log('Aktualizacja nieudana:', e.message));
      nowa = await najwyzej(p, POBIERZ_MS);
      if (nowa) gra = nowa;
    }
  } catch (e) { console.log('Aktualizacja nieudana:', e.message); }
  if (win.isDestroyed()) return;
  try { win.setIcon(path.join(gra.dir, 'icon.png')); } catch (e) {} // ikona okna też z najnowszej pobranej wersji
  win.loadFile(path.join(gra.dir, 'index.html'), nowa ? { query: { upd: nowa.ver } } : {});
}
app.whenReady().then(create);
app.on('window-all-closed', () => app.quit());
