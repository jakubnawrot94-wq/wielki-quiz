/* Życie na mapie wyprawy: oddziały, wędrowcy, statki, orły i nazgûle, wici Gondoru oraz noc ze światłami w oknach.
   Arkusze postaci: grafika/zycie/<nazwa>.webp (wiersze = kierunki, kolumny = klatki ruchu); ich wymiary są w MAPA_DANE.arkusze.
   Trasy: MAPA_DANE.trasy, w ułamkach obrazu mapy; trzecia liczba to 1, gdy miejsce zasłania góra, a przy lotach wysokość nad ziemią.
   GRUPY mówią, kto którędy idzie: [klucz, trasa, prędkość, skład, odstęp, szerokość szyku]. Klucz prowadzi do podpisu w OPIS.
   Nowy podpis albo zmiana prędkości wystarczy tutaj; nowa trasa wymaga policzenia jej razem z obrazem. */
const ZYCIE = (() => {
  const D = MAPA_DANE,
    WW = D.w,
    WH = D.h,
    J = WW / 36,
    CS = 0.743, /* o tyle krótsze są na obrazie odległości na północ i południe */
    lek = () => !!window.LEKKO;
  /* ---- podpisy: widać je po kliknięciu postaci ---- */
  const OPIS = {
    elfy: ["Elfy w drodze na Zachód", "Coraz więcej elfów opuszcza Śródziemie. Idą Gościńcem do Szarych Przystani, skąd popłyną za morze."],
    bialy: ["Biały statek", "Elfie okręty z Szarych Przystani odpływają na Zachód i nigdy nie wracają."],
    wozshire: ["Wóz na Gościńcu", "Hobbici wożą tędy zboże, piwo i fajkowe ziele. Gościniec jest dużo starszy niż samo Shire."],
    hobbici: ["Hobbici na spacerze", "Chodzą boso, bo mają twarde podeszwy, a stopy porastają im gęste włosy."],
    straznicy: ["Strażnicy Północy", "Potomkowie ludzi z Arnoru. Po cichu pilnują granic Shire i Bree, a przewodzi im Aragorn."],
    czarni: ["Czarni Jeźdźcy", "Nazgûle szukają Bagginsa. We wrześniu 3018 roku przejechały Bród Sarn i ruszyły do Shire."],
    krasnoludy: ["Krasnoludy z Żelaznych Wzgórz", "Lud Dáina wędruje do Ereboru, gdzie Dáin panuje jako Król pod Górą."],
    trolle: ["Trolle z Ettenmoors", "Większość trolli ucieka przed słońcem, bo jego światło zamienia je w kamień."],
    wargowie: ["Jeźdźcy wargów", "Orkowie z Gór Mglistych jeżdżą na wielkich, złych wilkach, które mają własną mowę."],
    ryb1: ["Łódź z Miasta na Jeziorze", "Esgaroth żyje z handlu. Wodą przypływa tu nawet wino dla króla Thranduila, aż z Dorwinionu."],
    ryb2: ["Łódka na Evendim", "Nad tym jeziorem Elendil zbudował Annúminas. Po wojnie król Elessar odnowił dawną stolicę."],
    ryb3: ["Rybak na Morzu Rhûn", "Na pobliskich równinach żyły dzikie białe woły. Z rogu jednego z nich powstał róg, który nosił Boromir."],
    ryb4: ["Rybak z Anfalas", "Nazwa tej krainy znaczy „długi brzeg”. Jej ludzie przyszli bronić Minas Tirith."],
    wozdale: ["Kupcy z Dale", "Po śmierci Smauga miasto znów kwitnie i handluje z krasnoludami, elfami i ludźmi z południa."],
    lesni: ["Leśne elfy", "Lud króla Thranduila z północy Mrocznej Puszczy. Legolas jest jego synem."],
    entowie: ["Marsz entów", "Drzewiec prowadzi entów na Isengard. Zwykle są powolni, ale rozgniewani kruszą rękami kamienne mury."],
    uruk: ["Armia Sarumana", "Uruk-hai maszerują z Isengardu na Helmowy Jar. Na tarczach mają Białą Dłoń."],
    eored: ["Éored Rohanu", "Oddział konnych Rohirrimów. Pełny éored liczył około stu dwudziestu jeźdźców."],
    konie: ["Konie Rohanu", "Najszlachetniejsze z nich to mearasy. Władcą mearasów jest Cienistogrzywy, którego dosiada Gandalf."],
    odsiecz: ["Rohan jedzie na pomoc", "Théoden prowadzi sześć tysięcy jeźdźców. Dotrą pod Minas Tirith o świcie 15 marca 3019 roku."],
    galad: ["Strażnicy Złotego Lasu", "Galadhrimowie, leśny lud Lórien. Mieszkają na platformach wśród gałęzi mallornów."],
    gollum: ["Gollum", "Śledzi Drużynę od Morii. Był kiedyś Sméagolem, a Pierścień miał prawie pięćset lat."],
    ithil: ["Strażnicy Ithilien", "Ludzie Faramira w zieleni i brązie. Z ukrycia napadają na wojska, które idą do Mordoru."],
    gondor: ["Żołnierze Gondoru", "Maszerują groblą z Minas Tirith do Osgiliath, żeby bronić przeprawy przez Anduinę."],
    amroth: ["Rycerze z Dol Amroth", "Książę Imrahil prowadzi na pomoc Minas Tirith konnych rycerzy i siedmiuset zbrojnych."],
    korsarze: ["Korsarze z Umbaru", "Czarna flota płynie na Pelargir. Aragorn odbierze jej statki z pomocą Umarłych."],
    kupiec: ["Statek z Pelargiru", "Pelargir to wielki, stary port Gondoru. Założyli go Númenorejczycy jeszcze w Drugiej Erze."],
    patrol: ["Okręt z Dol Amroth", "Na sztandarze księcia widnieje biały statek o dziobie w kształcie łabędzia."],
    dalekie: ["Statek na Wielkim Morzu", "Daleko na zachodzie leżała wyspa Númenor. Morze pochłonęło ją w 3319 roku Drugiej Ery."],
    harad: ["Wojska Haradu", "Haradrimowie idą na wojnę po stronie Saurona. Olifanty, czyli mûmakile, niosą wieże pełne łuczników."],
    wschod: ["Easterlingowie", "Ludzie z Rhûn ciągną na wezwanie Saurona do Czarnej Bramy."],
    ork1: ["Orkowie z Mordoru", "Lubią ciemność, więc część oddziałów maszeruje także nocą. Frodo i Sam szli kawałek w takim szeregu, przebrani za orków."],
    ork3: ["Patrol z Barad-dûr", "Wojska z Czarnej Wieży pilnują całej równiny Gorgoroth."],
    morgul: ["Armia z Minas Morgul", "Czarnoksiężnik z Angmaru prowadzi ją na Osgiliath i Minas Tirith."],
    wozynurn: ["Wozy z Nurn", "Niewolnicy znad Morza Núrnen uprawiają pola, z których żyje armia Saurona."],
    orly: ["Wielkie Orły", "Lud Gwaihira, Władcy Wichrów. Mieszkają wysoko w Górach Mglistych i nieraz ratowali przyjaciół z opresji."],
    orlydal: ["Orzeł na zwiadzie", "Orły widzą z góry każdy ruch na ziemi. To Gwaihir zabrał Gandalfa z wieży Orthanku."],
    nazgul: ["Skrzydlaty nazgûl", "Upiory Pierścienia straciły konie w Bruinen. Teraz latają na skrzydlatych bestiach."],
    wici: ["Wici Gondoru", "Siedem ognisk na wzgórzach, od Amon Dîn po Halifirien. Zapalone jedno po drugim wzywają Rohan na pomoc."]
  };
  /* powtórz n razy wzór z nazwami arkuszy */
  const x = (n, ...w) => Array.from({ length: n }, (_, i) => w[i % w.length]);
  const GRUPY = [
    ["elfy", "elfy", 0.035, ["elf", "elf2", "elf", "elf2", "elf"], 0.085, 1],
    ["bialy", "bialy", 0.07, ["bialy"], 0.4, 1],
    ["wozshire", "wozshire", 0.05, ["woz"], 0.3, 1],
    ["hobbici", "hobbici", 0.026, ["hobbit", "merry", "hobbit"], 0.08, 1],
    ["straznicy", "straznicy", 0.034, ["straznik", "straznik", "straznik"], 0.1, 1],
    ["czarni", "czarni", 0.085, x(4, "czarny"), 0.17, 1],
    ["krasnoludy", "krasnoludy", 0.03, ["krasnolud", "krasnolud2", "krasnolud", "krasnolud", "krasnolud2", "krasnolud"], 0.075, 2],
    ["trolle", "trolle", 0.03, ["troll", "troll"], 0.24, 1],
    ["wargowie", "wargowie", 0.11, x(6, "warg"), 0.15, 2],
    ["ryb1", "ryb1", 0.02, ["rybak"], 0.3, 1],
    ["ryb2", "ryb2", 0.022, ["rybak"], 0.3, 1],
    ["ryb3", "ryb3", 0.03, ["rybak"], 0.3, 1],
    ["ryb4", "ryb4", 0.03, ["rybak", "rybak"], 0.5, 1],
    ["wozdale", "wozdale", 0.048, ["woz", "woz"], 0.3, 1],
    ["lesni", "lesni", 0.03, ["straznik", "elf2", "straznik"], 0.09, 1],
    ["entowie", "entowie", 0.032, ["ent", "ent2", "ent", "ent2", "ent"], 0.21, 1],
    ["uruk", "uruk", 0.034, ["orkf", ...x(19, "uruk")], 0.085, 4],
    ["eored", "eored", 0.15, ["rohan2", ...x(11, "rohan", "rohan3", "rohan", "rohan2")], 0.16, 3],
    ["konie", "konie", 0.11, ["kon2", "kon", "kon", "kon2", "kon"], 0.15, 2],
    ["galad", "galad", 0.026, ["elf", "elf2", "elf"], 0.09, 1],
    ["gollum", "gollum", 0.04, ["gollum"], 0.1, 1],
    ["ithil", "ithil", 0.03, x(5, "straznik"), 0.085, 2],
    ["gondor", "gondor", 0.03, ["gondorf", ...x(9, "gondor")], 0.075, 2],
    ["amroth", "amroth", 0.11, x(8, "amroth"), 0.16, 2],
    ["korsarze", "korsarze", 0.07, x(4, "korsarz"), 0.38, 1],
    ["kupiec", "kupiec", 0.05, ["kupiec"], 0.4, 1],
    ["patrol", "patrol", 0.055, ["gondolar", "gondolar"], 0.5, 1],
    ["dalekie", "dalekie", 0.06, ["kupiec"], 0.4, 1],
    ["harad", "harad", 0.036, ["harad", "harad", "mumak", "harad", "harad", "harad", "harad", "mumak", "harad", "harad", "mumak", "harad", "harad"], 0.13, 1],
    ["wschod", "wschod", 0.04, ["konw", "konw", ...x(12, "wschod")], 0.09, 3],
    ["ork1", "ork1", 0.034, ["orkf", ...x(15, "ork", "ork2", "ork")], 0.078, 3],
    ["ork1", "ork2", 0.034, ["orkf", ...x(8, "ork", "ork", "ork2")], 0.078, 3],
    ["morgul", "morgul", 0.028, ["orkf", ...x(9, "ork", "ork2")], 0.078, 3],
    ["ork3", "ork3", 0.034, ["orkf", ...x(6, "ork"), "troll"], 0.085, 2],
    ["wozynurn", "wozynurn", 0.042, ["woz", "woz", "woz"], 0.32, 1],
    ["orly", "orly", 0.2, ["orzel", "orzel", "orzel"], 1.1, 1],
    ["orlydal", "orlydal", 0.26, ["orzel", "orzel"], 6, 1],
    ["nazgul", "nazgul1", 0.24, ["nazgul"], 1, 1],
    ["nazgul", "nazgul2", 0.2, ["nazgul"], 1, 1]
  ];
  /* ---- trasy: długość liczona po ziemi, w jednostkach krainy ---- */
  const TR = {};
  for (const n in D.trasy) {
    const P = D.trasy[n].map(p => [p[0] * 36, (p[1] * WH) / J, p[2] || 0]),
      L = [0];
    for (let i = 1; i < P.length; i++) L.push(L[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], (P[i][1] - P[i - 1][1]) / CS));
    TR[n] = { P, L, dl: L[L.length - 1], petla: Math.hypot(P[0][0] - P[P.length - 1][0], P[0][1] - P[P.length - 1][1]) < 0.02, lot: /^(orly|nazgul)/.test(n) };
  }
  function wTrasie(T, s) {
    if (T.petla) s = ((s % T.dl) + T.dl) % T.dl;
    let a = 0,
      b = T.P.length - 1;
    while (b - a > 1) {
      const m = (a + b) >> 1;
      T.L[m] <= s ? (a = m) : (b = m);
    }
    const u = Math.max(0, Math.min(1, (s - T.L[a]) / (T.L[b] - T.L[a] || 1))),
      p = T.P[a],
      q = T.P[b];
    return [p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u, p[2] + (q[2] - p[2]) * u];
  }
  const LAT = new Set(["orzel", "nazgul"]),
    WOD = new Set(["bialy", "korsarz", "kupiec", "rybak", "gondolar"]);
  /* ---- co robią w nocy: [tempo (1 = jak za dnia, 0 = stoją), jak] ----
     Klucz to nazwa trasy. Kogo tu nie ma, ten wędruje tak samo w dzień i w nocy (Nazgûle, wargowie, Gollum).
     oboz = stają przy ogniskach i większość kładzie się spać, stoi = czekają po ciemku,
     port = kotwica i latarnia na maszcie, dom = nie widać ich do rana */
  const NOCA = {
    elfy: [0.5],
    ork1: [0.6],
    trolle: [1],
    wozshire: [0, "dom"],
    hobbici: [0, "dom"],
    wozdale: [0, "dom"],
    wozynurn: [0, "dom"],
    ryb1: [0, "dom"],
    ryb2: [0, "dom"],
    ryb3: [0, "dom"],
    ryb4: [0, "dom"],
    orly: [0, "dom"],
    orlydal: [0, "dom"],
    straznicy: [0, "oboz"],
    krasnoludy: [0, "oboz"],
    uruk: [0, "oboz"],
    eored: [0, "oboz"],
    gondor: [0, "oboz"],
    amroth: [0, "oboz"],
    harad: [0, "oboz"],
    wschod: [0, "oboz"],
    ork2: [0, "oboz"],
    ork3: [0, "oboz"],
    morgul: [0, "oboz"],
    konie: [0, "stoi"],
    entowie: [0, "stoi"],
    galad: [0, "stoi"],
    lesni: [0, "stoi"],
    ithil: [0, "stoi"],
    bialy: [0, "port"],
    korsarze: [0, "port"],
    kupiec: [0, "port"],
    patrol: [0, "port"],
    dalekie: [0, "port"]
  };
  const NOCP = { oboz: " Na noc rozbili obóz.", stoi: " Nocą odpoczywają.", port: " Na noc rzucono kotwicę." };
  const G = GRUPY.map(([k, t, v, skl, od, sz], i) => {
    const T = TR[t],
      [nt, nc] = NOCA[t] || [1];
    return T && { k, T, v, skl, od, sz, nt, nc, f: (i * 0.618) % 1, dl: Math.ceil(skl.length / sz) * od };
  }).filter(Boolean);
  /* ---- arkusze ---- */
  const AR = {};
  function arkusz(n) {
    const a = AR[n];
    if (a) return a.im ? a : null;
    const d = D.arkusze[n];
    AR[n] = { kl: d[0], ki: d[1], bok: d[2], sto: d[3], im: null };
    OBRAZY.obrazek("zycie/" + n)
      .then(im => {
        const o = AR[n];
        o.px = o.kl > 1 ? im.width / o.kl : im.width / (o.ki / 2);
        o.im = im;
      })
      .catch(() => {});
    return null;
  }
  /* czarna sylwetka: cień tego, co leci */
  function sylwetka(a) {
    if (a.cien) return a.cien;
    const c = document.createElement("canvas");
    c.width = a.im.width >> 1;
    c.height = a.im.height >> 1;
    const g = c.getContext("2d");
    g.drawImage(a.im, 0, 0, c.width, c.height);
    g.globalCompositeOperation = "source-in";
    g.fillStyle = "#0a0806";
    g.fillRect(0, 0, c.width, c.height);
    return (a.cien = c);
  }
  /* X, Y = stopy; bok = wielkość komórki na ekranie; kat = kierunek w radianach, 0 = wschód, dodatni = północ */
  function rysuj(X2, a, X, Y, bok, kat, kl, zr) {
    const d = ((Math.round((kat / (Math.PI * 2)) * a.ki) % a.ki) + a.ki) % a.ki,
      p = a.px * (zr ? 0.5 : 1),
      k = a.kl > 1 ? kl % a.kl : d % (a.ki / 2),
      w = a.kl > 1 ? d : (d / (a.ki / 2)) | 0;
    X2.drawImage(zr || a.im, k * p, w * p, p, p, X - bok / 2, Y - bok * (1 - a.sto), bok, bok);
  }
  /* pojedyncza postać (drużyna w mapa.js): wys = wysokość człowieka na ekranie */
  function postac(X2, n, X, Y, wys, kat, kl) {
    const a = arkusz(n);
    if (!a) return false;
    rysuj(X2, a, X, Y, (a.bok * wys) / 0.066, kat, kl);
    return true;
  }

  /* ---- wici ---- */
  let wiciT = 0,
    odsiecz = 0;
  const WICI_CO = 1.5, /* co ile sekund zapala się następne ognisko */
    WICI_ILE = 60;
  const wiciPala = t => wiciT && t - wiciT < WICI_ILE;
  function zapal(t) {
    if (wiciPala(t)) return;
    wiciT = t;
    odsiecz = t + WICI_CO * 7 + 0.5;
  }
  function plomien(X2, X, Y, r, t, i, kula) {
    X2.globalCompositeOperation = "lighter";
    const d = 0.86 + 0.09 * Math.sin(t * 5.1 + i * 2) + 0.05 * Math.sin(t * 8.3 + i);
    X2.globalAlpha = 0.55 * d;
    X2.drawImage(kula("#ff7a1e"), X - r * 3, Y - r * 3.4, r * 6, r * 6);
    X2.globalAlpha = 0.9;
    X2.drawImage(kula("#ffb347"), X - r * 0.95, Y - r * 1.9 * d, r * 1.9, r * 2.4 * d);
    X2.drawImage(kula("#fff0b0"), X - r * 0.45, Y - r * 1.0 * d, r * 0.9, r * 1.2 * d);
    X2.globalCompositeOperation = "source-over";
    X2.globalAlpha = 1;
  }

  /* ---- noc ---- */
  let noc = 0,
    nocCel = 0,
    SWIATLA = []; /* ogniska obozów i latarnie okrętów: [x, y, wielkość, ognisko?] */
  const lampy = D.lampy.slice().sort((a, b) => a[0] - b[0]); /* od zachodu, bo niżej szuka się w nich połowieniem */
  function rysNoc(o) {
    const { X2, E, VW, VH, z, kula, dt, s } = o;
    noc += Math.max(-dt / 2.2, Math.min(dt / 2.2, nocCel - noc));
    if (noc < 0.01) return;
    X2.globalAlpha = noc * 0.66;
    X2.fillStyle = "#050a20";
    X2.fillRect(0, 0, VW, VH);
    X2.globalCompositeOperation = "lighter";
    const [x0] = o.swiat(-60, 0),
      [x1] = o.swiat(VW + 60, 0);
    let a = 0,
      b = lampy.length;
    while (a < b) {
      const m = (a + b) >> 1;
      lampy[m][0] * WW < x0 ? (a = m + 1) : (b = m);
    }
    const kr = z < 60 ? 3 : z < 95 ? 2 : 1;
    for (let i = a; i < lampy.length && lampy[i][0] * WW < x1; i++) {
      if (i % kr && lampy[i][2] < 0.2) continue;
      const l = lampy[i],
        [X, Y] = E(l[0] * WW, l[1] * WH),
        u = (i * 0.618) % 1, /* każde okno świeci trochę inaczej */
        r = Math.max(5, l[2] * z * 0.62) * (0.7 + 0.5 * u);
      if (Y < -r || Y > VH + r) continue;
      X2.globalAlpha = noc * (0.45 + 0.3 * u + 0.08 * Math.sin(s * 0.9 + i));
      X2.drawImage(kula(D.barwy[l[3]]), X - r, Y - r, 2 * r, 2 * r);
      if (z > 90) {
        X2.globalAlpha = noc * (0.5 + 0.4 * u);
        X2.drawImage(kula("#fff3cf"), X - r * 0.2, Y - r * 0.2, r * 0.4, r * 0.4);
      }
    }
    /* ogniska obozów i latarnie na masztach */
    SWIATLA.forEach(([X, Y, r, og], i) => {
      X2.globalCompositeOperation = "lighter";
      X2.globalAlpha = noc * (og ? 0.34 : 0.5);
      const R = r * (og ? 9 : 5);
      X2.drawImage(kula(og ? "#ff8a35" : "#ffcf7a"), X - R, Y - R * 0.8, 2 * R, 1.6 * R);
      if (og) plomien(X2, X, Y, r * noc, s, i, kula);
      else {
        X2.globalAlpha = noc * 0.9;
        X2.drawImage(kula("#fff0c4"), X - r, Y - r, 2 * r, 2 * r);
      }
    });
    X2.globalCompositeOperation = "source-over";
    X2.globalAlpha = 1;
  }

  /* ---- klatka ---- */
  let WID = []; /* co ostatnio było widać: [x, y, promień, klucz] */
  function rys(o) {
    const { X2, s, z, E, VW, VH, kula, dt } = o;
    WID = [];
    SWIATLA = [];
    const cz = noc * noc * (3 - 2 * noc); /* 0 = dzień, 1 = noc */
    /* z daleka postacie są trochę większe, niż wynikałoby ze skali, bo inaczej by zniknęły */
    const zs = Math.max(z, Math.min(108, 42 + z * 0.62)),
      sk = zs / z,
      wid = Math.max(0, Math.min(1, (z - 30) / 16));
    if (wid <= 0) return;
    const po = (lot) => {
      for (const g of G) {
        const T = g.T;
        if (T.lot != lot || g.k == o.bez) continue;
        if (g.k == "odsiecz") {
          if (!odsiecz || s < odsiecz) continue;
        }
        /* każda grupa ma własny zegar: o zmierzchu zwalnia i staje, o świcie rusza z tego samego miejsca */
        g.r = 1 - (1 - (g.nt ?? 1)) * cz;
        g.t = g.t == null ? s : g.t + Math.max(0, Math.min(0.25, s - g.os)) * g.r;
        g.os = s;
        if (g.nc == "dom" && cz > 0.98) continue;
        const okres = T.petla ? T.dl : T.dl + g.dl * sk + 14 * g.v,
          gl = g.k == "odsiecz" ? (s - odsiecz) * g.v : T.petla ? g.t * g.v + g.f * T.dl : (g.t * g.v + g.f * okres) % okres;
        if (g.k == "odsiecz" && gl > T.dl + g.dl * sk) {
          odsiecz = 0;
          continue;
        }
        /* szybkie sprawdzenie, czy grupa jest w pobliżu ekranu */
        const sr = wTrasie(T, Math.max(0, Math.min(T.petla ? 1e9 : T.dl, gl - (g.dl * sk) / 2))),
          [SX, SY] = E(sr[0] * J, sr[1] * J),
          zap = (g.dl * sk * 0.6 + 0.8) * z + (lot ? z : 0);
        if (g.od < 5 && (SX < -zap || SX > VW + zap || SY < -zap || SY > VH + zap)) continue;
        const el = [];
        g.skl.forEach((n, i) => {
          const rz = (i / g.sz) | 0,
            kol = (i % g.sz) - (g.sz - 1) / 2,
            q = gl - rz * g.od * sk - (LAT.has(n) ? 0 : 0.012 * Math.sin(i * 7.3)) * sk;
          if (!T.petla && (q < 0 || q > T.dl)) return;
          const p = wTrasie(T, q),
            r1 = wTrasie(T, T.petla ? q + 0.09 : Math.min(T.dl, q + 0.09)),
            r0 = wTrasie(T, T.petla ? q - 0.09 : Math.max(0, q - 0.09)),
            dx = r1[0] - r0[0],
            dy = (r1[1] - r0[1]) / CS,
            m = Math.hypot(dx, dy) || 1,
            bz = (kol + 0.12 * Math.sin(i * 5.1)) * g.od * 0.86 * sk;
          let al = T.petla ? 1 : Math.min(1, q / 0.3, (T.dl - q) / 0.3);
          if (!lot && p[2] > 0) al *= 1 - Math.min(1, p[2] * 1.6);
          /* w obozie czuwa co trzeci, olifanty stoją obok */
          if (g.nc == "dom" || (g.nc == "oboz" && i % 3 && n != "mumak")) al *= 1 - cz;
          if (al <= 0.02) return;
          el.push([n, p[0] - (dy / m) * bz, p[1] + (dx / m) * bz * CS, Math.atan2(-dy, dx), al, p[2], i]);
        });
        if (g.nc == "oboz" && cz > 0.05)
          for (let j = 0, ile = Math.max(1, Math.round(g.skl.length / 7)); j < ile; j++) {
            const q = gl - (g.dl * sk * (j + 0.4)) / ile;
            if (!T.petla && (q < 0.05 || q > T.dl)) continue;
            const p = wTrasie(T, q),
              r1 = wTrasie(T, q + 0.09),
              m = Math.hypot(r1[0] - p[0], (r1[1] - p[1]) / CS) || 1,
              bz = (g.sz * 0.5 + 0.35) * g.od * sk;
            if (p[2] > 0.3) continue;
            const [X, Y] = E((p[0] - ((r1[1] - p[1]) / CS / m) * bz) * J, (p[1] + ((r1[0] - p[0]) / m) * bz * CS) * J);
            SWIATLA.push([X, Y, 0.03 * zs * cz * wid, 1]);
          }
        el.sort((a, b) => a[2] - b[2]);
        for (const [n, x, y, kat, al, wys, i] of el) {
          const a = arkusz(n);
          if (!a) continue;
          const [X, Y0] = E(x * J, y * J),
            bok = a.bok * zs * (LAT.has(n) ? 1.12 : 1);
          let Y = Y0;
          if (X < -bok || X > VW + bok || Y < -bok || Y > VH + bok + z) continue;
          let kl = 0;
          if (a.kl > 1) {
            if (LAT.has(n)) {
              /* kilka machnięć, potem szybowanie */
              const c = (s * (n == "orzel" ? 0.95 : 0.7) + i * 0.37) % 5;
              kl = c < 2.6 ? (((c * a.kl) | 0) + 1) % a.kl : 1;
              Y += Math.sin(s * 0.8 + i) * 0.03 * z;
            } else kl = g.r < 0.04 ? 0 : ((g.nc ? g.t : s) * g.v * sk * (a.kl == 8 ? 62 : 74) * (n == "mumak" || n == "ent" || n == "ent2" ? 0.42 : a.kl == 8 ? 0.62 : 1) + i * 2.3) | 0;
          }
          if (LAT.has(n)) {
            X2.globalAlpha = 0.2 * wid;
            rysuj(X2, a, X + wys * 0.5 * z, Y + (wys * 0.669 - wys * 0.2) * z, bok * 0.9, kat, kl, sylwetka(a));
          } else if (WOD.has(n)) {
            Y += Math.sin(s * 0.9 + i * 2) * 0.006 * z;
            const wx = Math.cos(kat),
              wy = -Math.sin(kat) * CS;
            X2.strokeStyle = "#eefaff";
            X2.lineWidth = Math.max(1, 0.008 * zs);
            for (const e of [-1, 1])
              for (const j of [0, 1]) {
                X2.globalAlpha = (0.42 - 0.2 * j) * al * wid * g.r;
                X2.beginPath();
                X2.moveTo(X + wx * bok * 0.2, Y + wy * bok * 0.2);
                X2.quadraticCurveTo(X - wx * bok * 0.16 - wy * e * bok * 0.1, Y - wy * bok * 0.16 + wx * e * bok * 0.07, X - wx * bok * (0.42 + 0.2 * j) - wy * e * bok * (0.17 + 0.07 * j), Y - wy * bok * (0.42 + 0.2 * j) + wx * e * bok * (0.12 + 0.05 * j));
                X2.stroke();
              }
            if (g.nc == "port" && cz > 0.05) SWIATLA.push([X, Y - bok * 0.3, 0.014 * zs * wid, 0]);
          } else if (a.kl == 8 && g.v > 0.09 && g.r > 0.3 && !lek()) {
            /* kurz spod kopyt */
            const f = (s * 1.3 + i * 0.31) % 1,
              r = (0.03 + 0.06 * f) * zs;
            X2.globalAlpha = 0.2 * (1 - f) * al * wid;
            X2.drawImage(kula("#d9c49a"), X - Math.cos(kat) * (0.05 + 0.08 * f) * zs - r, Y + Math.sin(kat) * (0.04 + 0.06 * f) * zs - r, 2 * r, 1.6 * r);
          }
          X2.globalAlpha = al * wid;
          rysuj(X2, a, X, Y, bok, kat, kl);
          WID.push([X, Y - bok * 0.16, bok * 0.3, g.k]);
        }
      }
      X2.globalAlpha = 1;
    };
    po(false);
    /* ogniska da się kliknąć także wtedy, gdy nie płoną */
    if (z > 50)
      D.wici.forEach(p => {
        const [X, Y] = E(p[0] * WW, p[1] * WH);
        WID.push([X, Y, 0.09 * zs, "wici"]);
      });
    if (wiciPala(s)) {
      D.wici.forEach((p, i) => {
        const u = s - wiciT - i * WICI_CO;
        if (u < 0) return;
        const [X, Y] = E(p[0] * WW, p[1] * WH),
          r = 0.055 * zs * Math.min(1, u * 1.6) * Math.min(1, (WICI_ILE - (s - wiciT)) / 5);
        for (let j = 0; j < 3; j++) {
          const f = (s * 0.16 + j / 3 + i * 0.2) % 1,
            q = (0.03 + 0.1 * f) * zs;
          X2.globalAlpha = 0.3 * Math.sin(Math.PI * f) * Math.min(1, u);
          X2.drawImage(kula("#4a4240"), X + 0.16 * f * f * zs - q, Y - f * 0.5 * zs - q, 2 * q, 2 * q);
        }
        plomien(X2, X, Y, r, s, i, kula);
      });
      X2.globalAlpha = 1;
    }
    po(true);
  }
  /* odsiecz Rohanu wyrusza dopiero po zapaleniu wszystkich wici */
  if (TR.wici) G.push({ k: "odsiecz", T: TR.wici, v: 0.2, skl: ["rohan2", ...x(17, "rohan", "rohan3", "rohan2", "rohan")], od: 0.16, sz: 3, f: 0, dl: 6 * 0.16 });

  /* ---- kliknięcia ---- */
  const KLU = "wyprawa-spotkani",
    WSZ = Object.keys(OPIS).length;
  let znani = [];
  try {
    znani = JSON.parse(localStorage.getItem(KLU)) || [];
  } catch (e) {}
  function spotkany(k) {
    if (!znani.includes(k)) {
      znani.push(k);
      try {
        localStorage.setItem(KLU, JSON.stringify(znani));
      } catch (e) {}
    }
    return [znani.length, WSZ];
  }
  function trafiony(X, Y, zapas = 1) {
    let n = null,
      o = 1e9;
    for (const [a, b, r, k] of WID) {
      const d = Math.hypot(a - X, b - Y);
      if (d < Math.max(17, r) * zapas && d < o) {
        o = d;
        n = [k, a, b];
      }
    }
    return n;
  }
  return {
    rys,
    rysNoc,
    postac,
    trafiony,
    spotkany,
    zapal,
    wiciPala,
    OPIS,
    noc: v => (v == null ? nocCel : (nocCel = v ? 1 : 0)),
    ciemno: () => noc,
    /* dopisek do podpisu, gdy grupa nocą odpoczywa */
    nocny: k => (nocCel && NOCP[(G.find(g => g.k == k) || {}).nc]) || "",
    /* gdzie jest teraz dana grupa (dymek z podpisem idzie za nią) */
    gdzie: (k, X, Y) => {
      let n = null,
        o = 160;
      for (const w of WID)
        if (w[3] == k) {
          const d = Math.hypot(w[0] - X, w[1] - Y);
          if (d < o) {
            o = d;
            n = w;
          }
        }
      return n;
    },
    ile: () => WID.length,
    grupy: () => [...new Set(WID.map(w => w[3]))]
  };
})();
