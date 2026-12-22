// Wielki Quiz – aplikacja na komputer (Electron).
// Przy starcie sprawdza, czy w repozytorium GitHub jest nowsza wersja gry,
// pobiera ją do folderu użytkownika i uruchamia. Bez internetu działa ostatnia pobrana wersja.
const { app, BrowserWindow, shell, Menu, net } = require('electron');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const BASE = process.env.WQ_UPDATE_URL || 'https://raw.githubusercontent.com/jakubnawrot94-wq/wielki-quiz/main/game/';
const BUNDLED = path.join(__dirname, 'game');
const cacheDir = () => path.join(app.getPath('userData'), 'game');
const CHECK_MS = 8000;

function readVer(dir) {
  try { return JSON.parse(fs.readFileSync(path.join(dir, 'version.json'), 'utf8')).version || null; } catch (e) { return null; }
}
function cmp(a, b) {
  const x = String(a).split('.').map(Number), y = String(b).split('.').map(Number);
  for (let i = 0; i < 3; i++) { const d = (x[i] || 0) - (y[i] || 0); if (d) return d; }
  return 0;
}
function best() {
  const b = readVer(BUNDLED) || '0.0.0', c = readVer(cacheDir());
  if (c && cmp(c, b) > 0 && fs.existsSync(path.join(cacheDir(), 'index.html'))) return { dir: cacheDir(), ver: c };
  return { dir: BUNDLED, ver: b };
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
async function update() {
  const local = best();
  const remote = JSON.parse((await get(BASE + 'version.json', 6000)).toString('utf8'));
  if (!remote || !/^\d+\.\d+\.\d+$/.test(remote.version || '') || cmp(remote.version, local.ver) <= 0) return null;
  const files = Array.isArray(remote.files) ? remote.files : ['index.html'];
  const tmp = cacheDir() + '.tmp';
  fs.rmSync(tmp, { recursive: true, force: true });
  fs.mkdirSync(tmp, { recursive: true });
  for (const f of files) {
    if (!/^[\w.-]+$/.test(f)) throw new Error('zła nazwa pliku ' + f);
    const buf = await get(BASE + f, 30000);
    const h = crypto.createHash('sha256').update(buf).digest('hex');
    if (!remote.sha256 || remote.sha256[f] !== h) throw new Error('suma kontrolna się nie zgadza: ' + f);
    fs.writeFileSync(path.join(tmp, f), buf);
  }
  if (!fs.existsSync(path.join(tmp, 'index.html'))) throw new Error('brak index.html');
  fs.writeFileSync(path.join(tmp, 'version.json'), JSON.stringify(remote));
  fs.rmSync(cacheDir(), { recursive: true, force: true });
  fs.renameSync(tmp, cacheDir());
  return remote.version;
}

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
  let updated = null;
  try {
    updated = await Promise.race([update(), new Promise(r => setTimeout(() => r(null), CHECK_MS))]);
  } catch (e) { console.log('Aktualizacja nieudana:', e.message); }
  const b = best();
  try { win.setIcon(path.join(b.dir, 'icon.png')); } catch (e) {} // ikona okna też z najnowszej pobranej wersji
  const opts = updated ? { query: { upd: updated } } : {};
  win.loadFile(path.join(b.dir, 'index.html'), opts);
}
app.whenReady().then(create);
app.on('window-all-closed', () => app.quit());
