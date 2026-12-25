// Test programu na komputer (aplikacje/komputer): start, F5 po zmianie, kopie, naprawa po zepsuciu, nowsza wersja z „GitHuba”, sprawdz.
// Użycie: xvfb-run node wyprawa/test/program.js <electron> <katalog roboczy>   (potrzebny playwright)
const { _electron } = require("playwright"), fs = require("fs"), path = require("path"), http = require("http"), crypto = require("crypto"), cp = require("child_process");
const [EL, ROB] = process.argv.slice(2), R = path.resolve(__dirname, "../.."), D = path.join(ROB, "gra testowa ąę"), DANE = path.join(ROB, "dane");
let zle = 0;
const ok = (n, w, ...x) => { if (!w) zle++; console.log(w ? "OK  " : "ŹLE ", n, ...(w ? [] : x)); }, czekaj = ms => new Promise(r => setTimeout(r, ms));
const V = JSON.parse(fs.readFileSync(R + "/wyprawa/edycja/version.json", "utf8")), sha = b => crypto.createHash("sha256").update(b).digest("hex"), G = n => path.join(D, "gra", n);
function uloz() {
  fs.rmSync(D, { recursive: true, force: true }); fs.rmSync(DANE, { recursive: true, force: true });
  for (const [n, f] of Object.entries(V.pliki)) { fs.mkdirSync(path.dirname(G(n)), { recursive: true }); fs.copyFileSync(path.join(R, f.z), G(n)); }
  fs.mkdirSync(D + "/program/resources", { recursive: true }); fs.cpSync(R + "/wyprawa/aplikacje/komputer", D + "/program/resources/app", { recursive: true }); fs.writeFileSync(D + "/program/wersja.json", JSON.stringify(V));
}
// serwer udający GitHuba: ta sama gra, ale 9.9.9 z innym opisem Shire
const NOWY = Buffer.from(fs.readFileSync(R + "/wyprawa/miejsca.js", "utf8").replace("Wszystko zaczyna się w Bag End", "NOWA WERSJA zaczyna się w Bag End")), V2 = JSON.parse(JSON.stringify(V));
V2.version = "9.9.9"; V2.note = "próba"; V2.pliki["miejsca.js"].sha256 = sha(NOWY); let jest2 = false, zepsuty = false;
const srv = http.createServer((q, o) => { const u = decodeURIComponent(q.url.slice(1).split("?")[0]); setTimeout(() => {
  if (u === "wyprawa/edycja/version.json") return o.end(JSON.stringify(jest2 ? V2 : V));
  if (jest2 && u === V2.pliki["miejsca.js"].z) return o.end(zepsuty ? "zepsute" : NOWY);
  try { o.end(fs.readFileSync(path.join(R, u))); } catch (e) { o.statusCode = 404; o.end(); } }, u.endsWith("version.json") ? 2500 : 0); });
async function wlacz(odp = []) {
  const a = await _electron.launch({ executablePath: EL, args: ["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", D + "/program/resources/app"], env: { ...process.env, WYP_DANE: DANE, WYP_REPO: "http://127.0.0.1:18990/", ELECTRON_DISABLE_SECURITY_WARNINGS: "1" } });
  await a.evaluate(({ dialog }, odp) => { global.OKNA = []; dialog.showMessageBox = async (w, o) => { global.OKNA.push(o); const x = odp.shift(); return { response: Math.max(0, o.buttons.indexOf(x)) }; }; }, odp);
  const w = await a.firstWindow(); await w.waitForSelector("#go", { timeout: 40000 }).catch(() => {}); return { a, w, okna: () => a.evaluate(() => global.OKNA) };
}
const f5 = a => a.evaluate(({ Menu }) => Menu.getApplicationMenu().items[0].submenu.items[0].click()), kopie = () => (fs.existsSync(D + "/kopie") ? fs.readdirSync(D + "/kopie") : []);
(async () => {
  await new Promise(r => srv.listen(18990, "127.0.0.1", r)); uloz();
  let { a, w, okna } = await wlacz(); ok("gra wstaje z folderu", /Dziewięć etapów/.test(await w.innerText(".pan")), await w.innerText("body")); await czekaj(2500);
  ok("pierwsza kopia odłożona", kopie().length === 1, kopie()); ok("tła i panorama z plików", await w.evaluate(() => [...document.querySelectorAll(".kafle img.on")].length > 1)); ok("ruch w panoramie działa (WebGL)", await w.evaluate(() => !!document.querySelector(".zywa.on")));
  await w.click("#go"); await w.click("#start"); await w.waitForSelector(".qc .qt"); ok("pytanie się pojawia", true); await czekaj(2500); const dz = await w.evaluate(() => JSON.stringify(DZW.stan())); ok("muzyka z pliku gra", /shire/.test(dz), dz); await w.click("#wroc"); if (await w.$("#wroc")) await w.click("#wroc");
  // zmiana pliku i F5
  fs.writeFileSync(G("miejsca.js"), fs.readFileSync(G("miejsca.js"), "utf8").replace('n: "Shire"', 'n: "Shire po zmianie"')); fs.appendFileSync(G("wyglad.css"), "\n:root{--zloto:#00ff00}\n"); await f5(a); await czekaj(3500); await w.waitForSelector("#go");
  ok("zmiana nazwy widoczna po F5", /Shire po zmianie/.test(await w.innerText(".ram")), await w.innerText(".ram")); ok("zmiana koloru widoczna po F5", (await w.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue("--zloto").trim())) === "#00ff00"); ok("postęp po F5 zostaje", await w.evaluate(() => !!WYP.stan().S)); await czekaj(1500); ok("druga kopia odłożona", kopie().length === 2, kopie());
  // zepsucie
  await a.evaluate(({ dialog }) => { dialog.showMessageBox = async (q, o) => { global.OKNA.push(o); return { response: 0 }; }; });
  fs.appendFileSync(G("gra.js"), "\nto jest błąd {{{\n"); await f5(a); await czekaj(12000); const O = await okna(); ok("zepsuta gra: opis błędu z plikiem i wierszem", O.length === 1 && /gra\.js, wiersz \d+/.test(O[0].detail), O); ok("zepsuta gra: przywrócona", /Shire po zmianie/.test(await w.innerText(".ram").catch(() => "")) && !/to jest błąd/.test(fs.readFileSync(G("gra.js"), "utf8"))); ok("zepsuta wersja też zachowana", kopie().some(k => /przed przywróceniem/.test(k)), kopie()); await a.close();
  // nowsza wersja przy zmienionych plikach: pyta; „Zostaw moją” nic nie rusza i nie pyta drugi raz
  jest2 = true; ({ a, w, okna } = await wlacz(["Zostaw moją"])); await w.waitForSelector("#go"); ok("zmieniona gra: pyta o nową wersję", (await okna()).length === 1 && /9\.9\.9/.test((await okna())[0].message), await okna()); ok("„Zostaw moją” zostawia zmiany", /Shire po zmianie/.test(await w.innerText(".ram"))); await a.close();
  ({ a, w, okna } = await wlacz([])); await w.waitForSelector("#go"); ok("o tę samą wersję nie pyta drugi raz", (await okna()).length === 0); await a.close(); fs.rmSync(DANE + "/pytano.json");
  ({ a, w, okna } = await wlacz(["Weź nową"])); await w.waitForSelector("#go"); await czekaj(500); ok("„Weź nową” podmienia pliki", !/po zmianie/.test(await w.innerText(".ram")) && /NOWA WERSJA/.test(fs.readFileSync(G("miejsca.js"), "utf8"))); ok("stara wersja w kopiach", kopie().some(k => { try { return /po zmianie/.test(fs.readFileSync(D + "/kopie/" + k + "/miejsca.js", "utf8")); } catch (e) { return false; } })); await a.close();
  // niezmieniona gra: aktualizuje się sama; zła suma = nic się nie zmienia
  uloz(); zepsuty = true; ({ a, w, okna } = await wlacz([])); await w.waitForSelector("#go"); ok("uszkodzony plik z sieci odrzucony", !/NOWA WERSJA/.test(fs.readFileSync(G("miejsca.js"), "utf8")) && JSON.parse(fs.readFileSync(D + "/program/wersja.json")).version === V.version); await a.close();
  zepsuty = false; ({ a, w, okna } = await wlacz([])); await w.waitForSelector("#go"); ok("niezmieniona gra aktualizuje się bez pytania", /NOWA WERSJA/.test(fs.readFileSync(G("miejsca.js"), "utf8")) && (await okna()).length === 0); await a.close(); srv.close();
  // sprawdz: błędy w danych i w kodzie
  uloz(); const spr = () => { cp.spawnSync(EL, ["--no-sandbox", D + "/program/resources/app", "--sprawdz"], { encoding: "utf8", timeout: 160000 }); return fs.readFileSync(D + "/sprawdzenie/wynik.txt", "utf8"); };
  const zad = fs.readFileSync(G("zadania.js"), "utf8"); fs.writeFileSync(G("zadania.js"), zad.replace('["Fajerwerki","Beczki wina"', '["Fajerwerki","Fajerwerki"')); let t = spr(); ok("sprawdz: powtórzona odpowiedź", /^BŁĘDY: 1/.test(t) && /shire, zadanie 1: odpowiedzi się powtarzają/.test(t), t);
  fs.writeFileSync(G("zadania.js"), zad); fs.appendFileSync(G("panorama.js"), "\nconst x = ;\n"); t = spr(); ok("sprawdz: błąd składni", /panorama\.js: błąd składni/.test(t), t);
  console.log(zle ? "BŁĘDÓW: " + zle : "WSZYSTKO OK"); process.exit(zle ? 1 : 0);
})().catch(e => { console.log("ŹLE  wyjątek", e); process.exit(1); });
