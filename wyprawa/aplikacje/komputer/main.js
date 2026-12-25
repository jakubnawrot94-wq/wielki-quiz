// Wyprawa przez Śródziemie – program na komputer (Electron), który uruchamia zwykłe pliki z folderu gra/ obok siebie.
// Niczego nie składa ani nie pakuje: zmiana pliku w gra/ i F5 w grze wystarczą, żeby ją zobaczyć.
//  - po każdym udanym uruchomieniu zmienionej gry odkłada jej kopię do kopie/ (wszystko poza dźwiękami),
//  - gdy gra po zmianach nie wstanie, proponuje przywrócenie ostatniej działającej kopii,
//  - nowszą wersję z GitHuba pobiera sam tylko wtedy, gdy pliki nie były zmieniane; inaczej najpierw pyta,
//  - uruchomiony z --sprawdz przechodzi grę bez okna i zapisuje sprawdzenie/wynik.txt oraz zrzuty ekranu.
const { app, BrowserWindow, Menu, clipboard, dialog, net, protocol, shell } = require("electron");
const fs = require("fs"),
  os = require("os"),
  path = require("path"),
  crypto = require("crypto");

const DOM = process.env.WYP_DOM || path.resolve(__dirname, "..", "..", "..");
const GRA = path.join(DOM, "gra"),
  KOPIE = path.join(DOM, "kopie"),
  STAN = path.join(DOM, "program", "wersja.json"),
  SPR = path.join(DOM, "sprawdzenie");
const REPO = process.env.WYP_REPO || "https://raw.githubusercontent.com/jakubnawrot94-wq/wielki-quiz/main/";
const NAZWA = "Wyprawa przez Śródziemie",
  ADRES = "gra://wyprawa/index.html",
  ILE_KOPII = 12;
const SPRAWDZAM = process.argv.includes("--sprawdz");

app.setName(NAZWA);
app.setPath(
  "userData",
  SPRAWDZAM ? fs.mkdtempSync(path.join(os.tmpdir(), "wyprawa-")) : process.env.WYP_DANE || path.join(app.getPath("appData"), "WyprawaSrodziemie")
);
if (process.platform === "win32") app.setAppUserModelId("pl.wielkiquiz.wyprawa.edycja");
protocol.registerSchemesAsPrivileged([{ scheme: "gra", privileges: { standard: true, secure: true, supportFetchAPI: true, stream: true } }]);

/* ---------- pliki ---------- */
const TYPY = {
  html: "text/html",
  css: "text/css",
  js: "text/javascript",
  json: "application/json",
  webp: "image/webp",
  png: "image/png",
  jpg: "image/jpeg",
  jpeg: "image/jpeg",
  svg: "image/svg+xml",
  gif: "image/gif",
  avif: "image/avif",
  mp3: "audio/mpeg",
  ogg: "audio/ogg",
  wav: "audio/wav",
  woff2: "font/woff2",
  txt: "text/plain"
};
const suma = b => crypto.createHash("sha256").update(b).digest("hex");
const json = p => {
  try {
    return JSON.parse(fs.readFileSync(p, "utf8"));
  } catch (e) {
    return null;
  }
};
const zapiszJson = (p, o) => {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, JSON.stringify(o, null, 1));
};
const brak = new Set(); // pliki, o które gra prosiła, a których nie ma

function wydawaj() {
  protocol.handle("gra", async r => {
    const n = decodeURIComponent(new URL(r.url).pathname).replace(/^\/+/, "") || "index.html";
    const p = path.resolve(GRA, n);
    if (p !== GRA && !p.startsWith(GRA + path.sep)) return new Response("", { status: 403 });
    try {
      const b = await fs.promises.readFile(p);
      const typ = TYPY[path.extname(p).slice(1).toLowerCase()] || "application/octet-stream";
      return new Response(b, { headers: { "content-type": typ + (/^text|json/.test(typ) ? "; charset=utf-8" : ""), "cache-control": "no-store" } });
    } catch (e) {
      brak.add(n);
      return new Response("brak pliku " + n, { status: 404 });
    }
  });
}
function lista(kat, pod = "") {
  const w = [];
  for (const d of fs.readdirSync(path.join(kat, pod), { withFileTypes: true })) {
    const n = pod ? pod + "/" + d.name : d.name;
    if (d.isDirectory()) w.push(...lista(kat, n));
    else if (d.isFile()) w.push(n);
  }
  return w.sort();
}

/* ---------- kopie ---------- */
const bezDzwieku = () => lista(GRA).filter(n => !n.startsWith("audio/"));
const odcisk = () =>
  suma(
    bezDzwieku()
      .map(n => n + suma(fs.readFileSync(path.join(GRA, n))))
      .join("\n")
  );
function kopie() {
  if (!fs.existsSync(KOPIE)) return [];
  return fs
    .readdirSync(KOPIE)
    .map(n => ({ n, ...json(path.join(KOPIE, n, "opis.json")) }))
    .filter(k => k.czas && k.odcisk)
    .sort((a, b) => b.czas - a.czas);
}
function odloz(rodzaj) {
  const o = odcisk(),
    K = kopie();
  if (K.some(k => k.odcisk === o)) return null; // taka sama już jest
  const t = new Date(),
    d2 = x => String(x).padStart(2, "0");
  const nazwa = `${t.getFullYear()}-${d2(t.getMonth() + 1)}-${d2(t.getDate())} ${d2(t.getHours())}.${d2(t.getMinutes())}.${d2(t.getSeconds())}${rodzaj === "dziala" ? "" : " (" + rodzaj + ")"}`;
  const cel = path.join(KOPIE, nazwa);
  for (const n of bezDzwieku()) {
    fs.mkdirSync(path.dirname(path.join(cel, n)), { recursive: true });
    fs.copyFileSync(path.join(GRA, n), path.join(cel, n));
  }
  zapiszJson(path.join(cel, "opis.json"), { czas: +t, odcisk: o, dziala: rodzaj === "dziala", wersja: (json(STAN) || {}).version || "" });
  for (const k of kopie().slice(ILE_KOPII)) fs.rmSync(path.join(KOPIE, k.n), { recursive: true, force: true });
  return nazwa;
}
function przywroc(n) {
  try {
    odloz("przed przywróceniem");
  } catch (e) {}
  const z = path.join(KOPIE, n);
  for (const f of lista(z)) {
    if (f === "opis.json") continue;
    fs.mkdirSync(path.dirname(path.join(GRA, f)), { recursive: true });
    fs.copyFileSync(path.join(z, f), path.join(GRA, f));
  }
}

/* ---------- nowsze wersje z GitHuba ---------- */
const nowsza = (a, b) => {
  const x = String(a).split(".").map(Number),
    y = String(b).split(".").map(Number);
  for (let i = 0; i < 3; i++) if ((x[i] || 0) !== (y[i] || 0)) return (x[i] || 0) > (y[i] || 0);
  return false;
};
async function pobierz(url, ms) {
  const c = new AbortController(),
    t = setTimeout(() => c.abort(), ms);
  try {
    const r = await net.fetch(url + "?t=" + Date.now(), { signal: c.signal, cache: "no-store" });
    if (!r.ok) throw new Error("HTTP " + r.status);
    return Buffer.from(await r.arrayBuffer());
  } finally {
    clearTimeout(t);
  }
}
const zmienione = st =>
  Object.keys(st.pliki).filter(n => {
    try {
      return suma(fs.readFileSync(path.join(GRA, n))) !== st.pliki[n].sha256;
    } catch (e) {
      return true;
    }
  });
async function aktualizuj(okno) {
  const st = json(STAN);
  if (!st || !st.pliki) return null;
  const nw = JSON.parse((await pobierz(REPO + "wyprawa/edycja/version.json", 5000)).toString("utf8"));
  if (!/^\d+\.\d+\.\d+$/.test(nw.version || "") || !nw.pliki || !nowsza(nw.version, st.version)) return null;
  if (zmienione(st).length) {
    const P = path.join(app.getPath("userData"), "pytano.json");
    if ((json(P) || {}).v === nw.version) return null;
    const { response } = await dialog.showMessageBox(okno, {
      type: "question",
      title: NAZWA,
      message: `Jest nowsza wersja gry (${nw.version}).`,
      detail: `Co nowego: ${nw.note || "drobne poprawki"}\n\nPliki tej gry były zmieniane na Twoim komputerze, więc sam ich nie podmienię. Gdy weźmiesz nową wersję, obecna zostanie odłożona w folderze „kopie”.`,
      buttons: ["Zostaw moją", "Weź nową"],
      defaultId: 0,
      cancelId: 0
    });
    zapiszJson(P, { v: nw.version });
    if (response !== 1) return null;
    odloz("przed nową wersją");
  }
  // najpierw wszystko pobieram i sprawdzam, dopiero potem podmieniam
  const T = [];
  for (const [n, f] of Object.entries(nw.pliki)) {
    if (!/^[\w./-]+$/.test(n) || n.includes("..") || !/^[\w./-]+$/.test(f.z) || f.z.includes("..")) throw new Error("zła nazwa pliku " + n);
    let jest = "";
    try {
      jest = suma(fs.readFileSync(path.join(GRA, n)));
    } catch (e) {}
    if (jest === f.sha256) continue;
    const b = await pobierz(REPO + f.z, 30000);
    if (suma(b) !== f.sha256) throw new Error("suma kontrolna się nie zgadza: " + n);
    T.push([n, b]);
  }
  for (const [n, b] of T) {
    fs.mkdirSync(path.dirname(path.join(GRA, n)), { recursive: true });
    fs.writeFileSync(path.join(GRA, n), b);
  }
  zapiszJson(STAN, nw);
  return nw.version;
}

/* ---------- okno gry ---------- */
let okno = null,
  bledy = [];
const zlap = w =>
  w.webContents.on("console-message", e => {
    if (e.level === "error") bledy.push(`${e.message}${e.sourceId ? `  [${e.sourceId.replace("gra://wyprawa/", "")}, wiersz ${e.lineNumber}]` : ""}`);
  });
const dziala = w => w.webContents.executeJavaScript('!!window.WYP&&document.getElementById("gra").childElementCount>0').catch(() => false);
const czekaj = ms => new Promise(r => setTimeout(r, ms));
let nr = 0;
async function wczytaj(zapytanie) {
  const moj = ++nr;
  bledy = [];
  await okno.loadURL(ADRES + (zapytanie || "")).catch(() => {});
  for (let i = 0; i < 12 && !(await dziala(okno)); i++) await czekaj(500);
  if (moj !== nr || okno.isDestroyed()) return;
  if (await dziala(okno)) {
    try {
      if (odloz("dziala")) menu();
    } catch (e) {
      console.log("kopia:", e.message);
    }
    return;
  }
  const o = odcisk(),
    k = kopie().find(k => k.dziala && k.odcisk !== o),
    opis = bledy.slice(0, 4).join("\n") || "Gra nie podała powodu.";
  const B = [...(k ? ["Przywróć działającą"] : []), "Skopiuj opis błędu", "Zostaw tak"];
  const { response } = await dialog.showMessageBox(okno, {
    type: "warning",
    title: NAZWA,
    message: "Gra nie uruchomiła się po ostatnich zmianach.",
    detail: `${opis}\n\n${k ? `Mogę przywrócić ostatnią działającą wersję (${k.n}). Obecna zostanie w folderze „kopie”.\n` : ""}Opis błędu można wkleić AI, które zmieniało grę, żeby go poprawiło.`,
    buttons: B,
    defaultId: 0,
    cancelId: B.length - 1
  });
  if (B[response] === "Przywróć działającą") {
    przywroc(k.n);
    menu();
    wczytaj();
  } else if (B[response] === "Skopiuj opis błędu") clipboard.writeText(`Gra „${NAZWA}” nie uruchamia się po zmianach. Błędy:\n${opis}`);
}
function menu() {
  const K = kopie();
  Menu.setApplicationMenu(
    Menu.buildFromTemplate([
      {
        label: "Gra",
        submenu: [
          { label: "Odśwież (pokaż zmiany w plikach)", accelerator: "F5", click: () => wczytaj() },
          { label: "Pełny ekran", accelerator: "F11", click: () => okno.setFullScreen(!okno.isFullScreen()) },
          { type: "separator" },
          { label: "Otwórz folder z plikami gry", click: () => shell.openPath(DOM) },
          {
            label: "Przywróć wersję z…",
            enabled: K.length > 0,
            submenu: K.map(k => ({
              label: k.n,
              click: async () => {
                const { response } = await dialog.showMessageBox(okno, {
                  type: "question",
                  title: NAZWA,
                  message: `Przywrócić grę z ${k.n}?`,
                  detail: "Obecna wersja zostanie w folderze „kopie”. Postęp w grze się nie zmieni.",
                  buttons: ["Przywróć", "Anuluj"],
                  defaultId: 0,
                  cancelId: 1
                });
                if (response === 0) {
                  przywroc(k.n);
                  menu();
                  wczytaj();
                }
              }
            }))
          },
          { type: "separator" },
          { label: "Narzędzia programisty", accelerator: "Ctrl+Shift+I", click: () => okno.webContents.toggleDevTools() },
          { label: "Zamknij", role: "quit" }
        ]
      }
    ])
  );
}
function skrot() {
  if (process.platform !== "win32") return;
  const P = path.join(app.getPath("userData"), "skrot.json");
  if ((json(P) || {}).cel === process.execPath) return; // zrobiony przy pierwszym uruchomieniu; usuniętego nie dokładam
  const o = {
    target: process.execPath,
    cwd: path.dirname(process.execPath),
    description: NAZWA,
    icon: process.execPath,
    iconIndex: 0,
    appUserModelId: "pl.wielkiquiz.wyprawa.edycja"
  };
  try {
    if (shell.writeShortcutLink(path.join(app.getPath("desktop"), NAZWA + ".lnk"), "create", o)) zapiszJson(P, { cel: process.execPath });
  } catch (e) {}
}
const PLANSZA =
  "data:text/html;charset=utf-8," +
  encodeURIComponent(
    '<body style="margin:0;height:100vh;display:grid;place-items:center;background:#0d1418;color:#ecc268;font:600 19px Segoe UI,sans-serif">Wczytuję grę…</body>'
  );
async function start() {
  okno = new BrowserWindow({
    width: 1440,
    height: 860,
    minWidth: 420,
    minHeight: 560,
    title: NAZWA,
    backgroundColor: "#0d1418",
    autoHideMenuBar: true,
    icon: path.join(GRA, "icon.png"),
    webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true }
  });
  okno.on("page-title-updated", e => e.preventDefault());
  okno.webContents.setWindowOpenHandler(({ url }) => {
    if (/^https?:/.test(url)) shell.openExternal(url);
    return { action: "deny" };
  });
  okno.webContents.on("will-navigate", (e, u) => {
    if (!u.startsWith("gra:")) {
      e.preventDefault();
      if (/^https?:/.test(u)) shell.openExternal(u);
    }
  });
  zlap(okno);
  menu();
  await okno.loadURL(PLANSZA).catch(() => {});
  let nowa = null;
  try {
    nowa = await aktualizuj(okno);
  } catch (e) {
    console.log("Aktualizacja nieudana:", e.message);
  }
  skrot();
  if (!okno.isDestroyed()) await wczytaj(nowa ? "?upd=" + nowa : "");
}

/* ---------- uruchamianie ---------- */
if (SPRAWDZAM) {
  app.disableHardwareAcceleration();
  app.commandLine.appendSwitch("enable-unsafe-swiftshader");
  app.whenReady().then(async () => {
    wydawaj();
    let kod = 1;
    try {
      kod = await require("./sprawdz.js")({ BrowserWindow, GRA, SPR, KOPIE: kopie, KAT: KOPIE, ADRES, brak, lista });
    } catch (e) {
      fs.mkdirSync(SPR, { recursive: true });
      fs.writeFileSync(path.join(SPR, "wynik.txt"), "BŁĄD SPRAWDZANIA: " + (e.stack || e) + "\n");
    }
    app.exit(kod);
  });
} else if (!app.requestSingleInstanceLock()) app.quit();
else {
  app.on("second-instance", () => {
    if (okno) {
      if (okno.isMinimized()) okno.restore();
      okno.focus();
    }
  });
  app.whenReady().then(() => {
    wydawaj();
    start();
  });
  app.on("window-all-closed", () => app.quit());
}
