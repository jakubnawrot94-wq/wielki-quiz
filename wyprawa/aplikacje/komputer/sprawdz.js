// Sprawdzanie gry po zmianach: składnia plików, dane pytań i zadań, przejście przez wszystkie czternaście miejsc, zrzuty ekranu.
const fs = require("fs"),
  path = require("path"),
  vm = require("vm");
const SKRYPTY = [
  "podstawy.js",
  "silnik/grafika.js",
  "silnik/dzwiek.js",
  "pytania.js",
  "miejsca.js",
  "zadania.js",
  "panorama-dane.js",
  "panorama.js",
  "gra.js"
];
const tekst = x => typeof x === "string" && x.trim().length > 0;

function dane(kat) {
  const k = vm.createContext({});
  for (const f of ["pytania.js", "miejsca.js", "zadania.js"]) vm.runInContext(fs.readFileSync(path.join(kat, f), "utf8"), k, { filename: f });
  return vm.runInContext("JSON.parse(JSON.stringify({MEQ,MEC,MES,MEZ}))", k);
}
function sprawdzDane(D, Z, U) {
  const { MEQ, MEC, MES, MEZ } = D,
    byly = new Map();
  const powt = (p, gdzie) => {
    const n = p
      .toLowerCase()
      .replace(/[^\p{L}\d]+/gu, " ")
      .trim();
    if (byly.has(n)) U.push(`${gdzie}: takie samo pytanie jak ${byly.get(n)}: „${p}”`);
    else byly.set(n, gdzie);
  };
  const odp = (o, gdzie) => {
    if (!Array.isArray(o) || o.length !== 4 || !o.every(tekst)) Z.push(`${gdzie}: mają być dokładnie 4 odpowiedzi (pierwsza dobra)`);
    else if (new Set(o.map(x => x.trim().toLowerCase())).size !== 4) Z.push(`${gdzie}: odpowiedzi się powtarzają`);
  };
  if (MEQ.length !== 6 || MEC.length !== 6) Z.push("pytania.js / miejsca.js: ma być 6 działów pytań i 6 wpisów MEC");
  MEQ.forEach((L, d) =>
    L.forEach((q, i) => {
      const g = `pytania.js, dział ${d + 1} (${(MEC[d] || [])[0]}), pytanie ${i + 1}`;
      if (!Array.isArray(q) || q.length !== 5 || !tekst(q[0])) return Z.push(`${g}: format to [pytanie, dobra, zła, zła, zła]`);
      odp(q.slice(1), g);
      powt(q[0], g);
    })
  );
  if (MES.length !== 14) Z.push("miejsca.js: gra zakłada 14 etapów, jest " + MES.length);
  MES.forEach((m, i) => {
    const g = `miejsca.js, etap ${i + 1}`;
    for (const p of ["k", "n", "do", "g", "d"]) if (!tekst(m[p])) Z.push(`${g}: puste pole ${p}`);
    if (!(m.need > 0 && m.need <= m.q)) Z.push(`${g}: need musi być od 1 do q`);
    if (!Array.isArray(m.c) || !m.c.length || !m.c.every(x => MEQ[x])) Z.push(`${g}: złe numery działów w polu c`);
    const L = MEZ[m.k];
    if (!Array.isArray(L) || L.length < m.q) return Z.push(`zadania.js: miejsce „${m.k}” ma za mało zadań`);
    L.forEach((z, j) => {
      const h = `zadania.js, ${m.k}, zadanie ${j + 1}`,
        r = z[0];
      if (!["w", "pf", "kol", "par", "kto"].includes(r)) return Z.push(`${h}: nieznany rodzaj „${r}”`);
      if (!tekst(z[1])) Z.push(`${h}: brak treści`);
      if (!tekst(z[z.length - 1])) Z.push(`${h}: brak wyjaśnienia na końcu`);
      if (z.length !== (r === "kto" ? 5 : 4)) return Z.push(`${h}: zła liczba pól dla rodzaju „${r}”`);
      if (r === "w") odp(z[2], h);
      if (r === "pf" && z[2] !== 0 && z[2] !== 1) Z.push(`${h}: odpowiedź to 1 (prawda) albo 0 (fałsz)`);
      if (r === "kol") odp(z[2], h);
      if (r === "par" && !(Array.isArray(z[2]) && z[2].length === 4 && z[2].every(p => Array.isArray(p) && p.length === 2 && p.every(tekst))))
        Z.push(`${h}: mają być 4 pary [lewa, prawa]`);
      if (r === "kto") {
        if (!(Array.isArray(z[2]) && z[2].length === 3 && z[2].every(tekst))) Z.push(`${h}: mają być 3 poszlaki`);
        odp(z[3], h);
      }
      if (r === "w" || r === "pf") powt(z[1], h);
    });
  });
}

module.exports = async ({ BrowserWindow, GRA, SPR, KOPIE, KAT, ADRES, brak, lista }) => {
  const Z = [],
    U = [],
    I = [];
  fs.mkdirSync(SPR, { recursive: true });
  for (const f of lista(GRA).filter(n => n.endsWith(".js"))) {
    try {
      new vm.Script(fs.readFileSync(path.join(GRA, f), "utf8"), { filename: f });
    } catch (e) {
      Z.push(
        `${f}: błąd składni: ${e.message} (${
          (String(e.stack)
            .split("\n")[0]
            .match(/:(\d+)$/) || [, "?"])[1]
        }. wiersz)`
      );
    }
  }
  for (const f of SKRYPTY) if (!fs.existsSync(path.join(GRA, f))) Z.push(`brakuje pliku ${f}`);
  if (!Z.length) {
    const D = dane(GRA);
    sprawdzDane(D, Z, U);
    I.push(
      `Pytania: ${D.MEQ.reduce((a, x) => a + x.length, 0)}, zadania miejsc: ${Object.values(D.MEZ).reduce((a, x) => a + x.length, 0)}, etapy: ${D.MES.length}`
    );
    // numery pytań są w zapisanym postępie gracza, więc porównuję z ostatnią działającą kopią
    const k = KOPIE().find(k => k.dziala);
    if (k) {
      try {
        const S = dane(path.join(KAT, k.n));
        S.MEQ.forEach(
          (L, d) =>
            (D.MEQ[d] || []).length < L.length &&
            U.push(
              `pytania.js, dział ${d + 1}: ubyło pytań (${L.length} → ${(D.MEQ[d] || []).length}); usuwanie przesuwa numery zapisane w postępie gracza`
            )
        );
        for (const m in S.MEZ)
          if ((D.MEZ[m] || []).length < S.MEZ[m].length) U.push(`zadania.js, ${m}: ubyło zadań (${S.MEZ[m].length} → ${(D.MEZ[m] || []).length})`);
      } catch (e) {}
    }
  }
  if (!Z.length) {
    const w = new BrowserWindow({
      show: false,
      width: 1440,
      height: 810,
      webPreferences: { offscreen: true, backgroundThrottling: false, contextIsolation: true, nodeIntegration: false, sandbox: true }
    });
    const B = new Set(),
      czekaj = ms => new Promise(r => setTimeout(r, ms)),
      js = c => w.webContents.executeJavaScript(c, true);
    w.webContents.setAudioMuted(true);
    w.webContents.on("console-message", e => {
      if (e.level === "error" && !/ERR_|Failed to load resource/.test(e.message))
        B.add(`${e.message} [${(e.sourceId || "").replace("gra://wyprawa/", "")}, wiersz ${e.lineNumber}]`);
    });
    const zdj = async n => fs.writeFileSync(path.join(SPR, n), (await w.webContents.capturePage()).toPNG());
    const jest = async (sel, ms) => {
      for (let t = 0; t < ms; t += 200) {
        if (await js(`!!document.querySelector(${JSON.stringify(sel)})`)) return true;
        await czekaj(200);
      }
      return false;
    };
    await w.loadURL(ADRES);
    if (!(await jest("#go", 9000))) Z.push("gra się nie uruchomiła: nie ma przycisku rozpoczęcia wyprawy");
    else {
      await czekaj(3500);
      await zdj("szlak.png");
      const M = await js("WYP.MES.map(m=>m.n)");
      for (let i = 0; i < M.length; i++) {
        await js(`WYP.skacz(${i});document.getElementById("go").click()`);
        if (!(await jest("#start", 4000))) {
          Z.push(`${M[i]}: nie otwiera się ekran miejsca`);
          continue;
        }
        if (i === 2) {
          await czekaj(2500);
          await zdj("miejsce.png");
        }
        await js('document.getElementById("start").click()');
        if (!(await jest(".qc .qt", 5000))) Z.push(`${M[i]}: nie pojawia się pytanie`);
        else if (i === 2) {
          await czekaj(1500);
          await zdj("pytanie.png");
        }
        await js('document.getElementById("wroc").click()');
        await czekaj(150);
        await js(`(()=>{const w=document.getElementById("wroc");if(w)w.click()})()`);
      }
      w.setContentSize(390, 844);
      await js("WYP.skacz(3)");
      await czekaj(3000);
      await zdj("telefon.png");
      if (await js("document.documentElement.scrollWidth>innerWidth")) U.push("na szerokości telefonu coś wystaje poza ekran w poziomie");
    }
    B.forEach(b => Z.push("błąd w trakcie gry: " + b));
    brak.forEach(n => Z.push("gra prosi o plik, którego nie ma: " + n));
    w.destroy();
  }
  const T = [
    Z.length ? `BŁĘDY: ${Z.length}` : "OK: gra działa, wszystkie miejsca się otwierają",
    ...Z.map(x => "  - " + x),
    ...(U.length ? [`UWAGI: ${U.length}`, ...U.map(x => "  - " + x)] : []),
    ...I
  ];
  if (!Z.length) T.push("Zrzuty ekranu: szlak.png, miejsce.png, pytanie.png, telefon.png");
  fs.writeFileSync(path.join(SPR, "wynik.txt"), T.join("\r\n") + "\r\n");
  console.log(T.join("\n"));
  return Z.length ? 1 : 0;
};
