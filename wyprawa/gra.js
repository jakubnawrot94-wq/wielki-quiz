/* ===== Wyprawa przez Śródziemie ===== */
(function () {
  const KEY = "wrme",
    BEST = "wrmebest",
    UZ = "wrmeu",
    UZ2 = "wrmeu2",
    ZAP = "wrzap",
    MAXZ = 6 /* tyle zapisów mieści się na liście */,
    LIVES = 3,
    GWM = 3 * MES.length /* wszystkie gwiazdki */,
    APP = window.WQApp,
    ILE = (MEQ.reduce((a, x) => a + x.length, 0) + Object.values(MEZ).reduce((a, x) => a + x.length, 0))
      .toLocaleString("pl")
      .replace(/\s/g, "\u00a0");
  const IK = {
    pin: '<path d="M12 21.500s7-6.300 7-11.800A7 7 0 0 0 5 9.700C5 15.200 12 21.500 12 21.500z"/><circle cx="12" cy="9.700" r="2.400"/>',
    map: '<path d="M3 6.5l6-2.5 6 2.5 6-2.5v13.5l-6 2.5-6-2.5-6 2.5z"/><path d="M9 4v13.5M15 6.5V20"/>',
    dom: '<path d="M3.5 11.500L12 4l8.500 7.500M6 9.500V20h12V9.500M10 20v-5.500h4V20"/>',
    ust: '<circle cx="12" cy="12" r="3.2"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1"/>',
    fs: '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>',
    snd: '<path d="M4 9.5h3.5L12 6v12l-4.5-3.5H4z" fill="currentColor"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>',
    muz: '<path d="M9 18V5l11-2v13"/><circle cx="6.5" cy="18" r="2.5" fill="currentColor"/><circle cx="17.5" cy="16" r="2.5" fill="currentColor"/>',
    las: '<path d="M12 3l5 7h-3l4 6H6l4-6H7zM12 16v5"/>',
    lek: '<path d="M4 5h16v11H11l-5 4v-4H4z"/><path d="M8 9h8M8 12h5"/>',
    ruch: '<path d="M3 9h11a3 3 0 1 0-3-3M3 13h15a3 3 0 1 1-3 3M3 17h7"/>',
    tel: '<rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18.5h2"/>',
    pos: '<path d="M7 7h11l-3-3M17 17H6l3 3"/>',
    pol: '<circle cx="12" cy="12" r="9"/><path d="M12 3v18"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/>',
    cza: '<path d="M7 3h10M7 21h10M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9s8 4 8 9"/>',
    zap: '<path d="M5 3.500h11.500l4 4V19a1.500 1.500 0 0 1-1.500 1.500H5A1.500 1.500 0 0 1 3.500 19V5A1.500 1.500 0 0 1 5 3.500z"/><path d="M7.500 20.500V13.500h9v7M8 3.500V8h6.500V3.500"/>',
    kos: '<path d="M4.500 6.500h15M9.500 6.500v-3h5v3M6.500 6.500l1 14h9l1-14M10.500 10.500v6M13.500 10.500v6"/>',
    inn: '<path d="M4 12a8 8 0 0 1 14-5l2 2M20 4v5h-5M20 12a8 8 0 0 1-14 5l-2-2M4 20v-5h5"/>'
  };
  const ik = k => `<svg viewBox="0 0 24 24" aria-hidden="true">${IK[k]}</svg>`,
    GW = '<path d="M12 2.6l2.9 6 6.6.9-4.8 4.6 1.2 6.5L12 17.4l-5.9 3.2 1.2-6.5L2.5 9.5l6.6-.9z"/>';
  const gwi = on => `<svg viewBox="0 0 24 24" class="${on ? "on" : ""}" aria-hidden="true">${GW}</svg>`,
    serce = on =>
      `<svg viewBox="0 0 24 24" class="${on ? "on" : ""}" aria-hidden="true"><path d="M12 21s-7.5-4.6-9.5-9.3C1 8 3.2 4.5 6.7 4.5c2.1 0 4 1.1 5.3 3 1.3-1.9 3.2-3 5.3-3 3.5 0 5.7 3.5 4.2 7.2C19.5 16.4 12 21 12 21z"/></svg>`;
  const sum = a => a.reduce((x, y) => x + (y || 0), 0),
    starsOf = (g, ok) => (ok < g.need ? 0 : ok >= g.q ? 3 : ok >= g.q - 1 ? 2 : 1);
  /* ---- postęp: S = trwająca wyprawa (null = żadna); od 2.0: z = użyte zadania miejsc, po = pomoce [pół na pół, czas, inne pytanie], se = seria;
     od 3.2: r = rozpoczęte etapy {numer: układ pytań i odpowiedzi}, dzięki nim można przerwać w środku etapu ---- */
  const POM = [
      ["pol", "Dwie odpowiedzi mniej"],
      ["cza", "15 sekund więcej"],
      ["inn", "Inne pytanie"]
    ],
    MAXP = 3;
  /* starszy postęp dostaje nowe numery etapów, a nowe miejsca czekają na nadrobienie:
     v1 (do 3.1) – 9 etapów, bez Starego Lasu i Amon Sûl; v2 (3.2 i 3.3) – 11 etapów, bez Parth Galen; v3 (3.4) – 12 etapów, bez Jaskini Szeloby i Cirith Ungol; v4 – 14 etapów */
  const przenies = (s, v, M, st) => {
    const g = [],
      r = {};
    s.stars.forEach((x, i) => {
      if (i < M.length) g[M[i]] = x;
    });
    for (const e in s.r || {}) if (M[e] != null) r[M[e]] = s.r[e];
    return { ...s, v, st, stars: Array.from(g, x => x || 0), r };
  };
  /* od 3.4 zadania o całej Drużynie są w Parth Galen, a w Emyn Muil na ich numerach stoją nowe */
  const DO_PG = [4, 5, 6, 7, 8, 9, 12, 13, 14, 15, 18, 19, 20, 21, 22, 23],
    podziel = z =>
      !z || !Array.isArray(z.emynmuil) || z.parthgalen
        ? z
        : { ...z, parthgalen: z.emynmuil.map(i => DO_PG.indexOf(i)).filter(i => i >= 0), emynmuil: z.emynmuil.filter(i => !DO_PG.includes(i)) };
  const nowszy = s => {
    const ok = n => s && Array.isArray(s.stars) && s.st >= 0 && s.st < n;
    if (s && s.v == 1 && ok(9)) s = przenies(s, 2, [0, 2, 4, 5, 6, 7, 8, 9, 10], [0, 1, 3, 5, 6, 7, 8, 9, 10][s.st]);
    if (s && s.v == 2 && ok(11)) {
      const st = s.st < 7 || (s.st == 7 && !(s.r && s.r[7])) ? s.st : s.st + 1; /* droga z Lórien wiedzie teraz najpierw na Parth Galen */
      s = { ...przenies(s, 3, [0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11], st), z: podziel(s.z) };
    }
    if (s && s.v == 3 && ok(12)) {
      const st = s.st < 11 || !(s.r && s.r[11]) ? s.st : 13; /* droga z Ithilien wiedzie teraz najpierw do jaskini Szeloby; kto był już w środku Mordoru, zostaje w nim */
      s = przenies(s, 4, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13], st);
    }
    return s;
  };
  const zdrowe = s =>
    !!(
      s &&
      s.v == 4 &&
      Number.isInteger(s.st) &&
      s.st >= 0 &&
      s.st < MES.length &&
      s.lv > 0 &&
      s.lv <= LIVES &&
      Array.isArray(s.stars) &&
      Array.isArray(s.used) &&
      s.used.length == 6 &&
      s.used.every((u, c) => Array.isArray(u) && u.every(i => Number.isInteger(i) && i >= 0 && i < MEQ[c].length))
    );
  const pusto = () => [[], [], [], [], [], []],
    uzyte = () => {
      const u = ls.j(UZ);
      return Array.isArray(u) && u.length == 6 && u.every(Array.isArray) ? u : pusto();
    },
    zuz = () => {
      const u = ls.j(UZ2);
      return u && typeof u == "object" && !Array.isArray(u) ? podziel(u) : {};
    };
  const dobryR = (r, e) => {
    const g = MES[e];
    return !!(
      r &&
      Array.isArray(r.kr) &&
      Array.isArray(r.taken) &&
      Array.isArray(r.plan) &&
      r.plan.length == g.q &&
      r.kr.length <= g.q &&
      r.plan.every(p => p && (p.m == null || (MEZ[g.k] || [])[p.m]) && (!p.q || (MEQ[p.q[0]] || [])[p.q[1]]))
    );
  };
  const dopelnij = s => {
    if (!s) return s;
    if (!s.r || typeof s.r != "object" || Array.isArray(s.r)) s.r = {};
    for (const e in s.r) if (!MES[e] || +e > s.st || !dobryR(s.r[e], e)) delete s.r[e];
    if (!s.z || typeof s.z != "object") s.z = zuz();
    for (const k in s.z) if (!MEZ[k] || !Array.isArray(s.z[k])) delete s.z[k];
    if (!Array.isArray(s.po) || s.po.length != 3 || !s.po.every(x => x >= 0 && x <= MAXP)) s.po = [1, 1, 1];
    if (!(s.se >= 0)) s.se = 0;
    return s;
  };
  const best = () => {
      const b = ls.j(BEST);
      return b && typeof b.stars == "number" ? b : null;
    },
    lepszy = (a, b) => !!b && (!a || (!!b.done && !a.done) || (!!a.done == !!b.done && b.stars > a.stars));
  let S = nowszy(ls.j(KEY)),
    R = null,
    E = 0 /* numer etapu, w którym jest teraz drużyna */,
    widok = "tytul",
    skok = null;
  S = zdrowe(S) ? dopelnij(S) : null;
  const fresh = () => dopelnij({ v: 4, st: 0, lv: LIVES, stars: [], ok: 0, tot: 0, used: uzyte(), t0: Date.now() });
  function sv() {
    if (S) {
      dopelnij(S);
      ls.s(KEY, JSON.stringify(S));
      ls.s(UZ, JSON.stringify(S.used));
      ls.s(UZ2, JSON.stringify(S.z));
    } else ls.s(KEY, null);
    ls.s("wrmet", Date.now());
    CH.zapisz();
  }
  function saveBest(done) {
    const n = { stars: sum(S.stars), done: !!done, ok: S.ok, tot: S.tot, m: GWM, t: Date.now() };
    if (lepszy(best(), n)) ls.s(BEST, JSON.stringify(n));
  }
  /* ---- zapisy gry: [{t: kiedy, a: 1 = zrobiony sam przed wczytaniem innego, 2 = przed nową wyprawą, s: postęp bez list użytych pytań}] ---- */
  const zapisy = () => {
      const a = ls.j(ZAP);
      return Array.isArray(a) ? a.filter(x => x && x.s && x.t) : [];
    },
    zapiszL = a => {
      ls.s(ZAP, a.length ? JSON.stringify(a) : null);
      ls.s("wrmet", Date.now());
      CH.zapisz();
    },
    migawka = a => {
      const { used, z, ...s } = JSON.parse(JSON.stringify(S));
      return { t: Date.now(), a: a || 0, s };
    };
  function wczytajZ(x) {
    /* pytania, które już padły, zostają użyte także po wczytaniu */
    const s = nowszy({ ...JSON.parse(JSON.stringify(x.s)), used: uzyte(), z: zuz() });
    if (!zdrowe(s)) {
      toast("Tego zapisu nie da się wczytać");
      return false;
    }
    if (S) zapiszL([migawka(1), ...zapisy().filter(y => !y.a)]);
    przerwij();
    S = dopelnij(s);
    sv();
    render();
    toast("Wczytano: " + opisz(S));
    return true;
  }
  /* ---- w Claude: kopia postępu w prywatnej części bazy, wspólna dla wszystkich miejsc, w których Jakub otwiera Claude ---- */
  const CH = (() => {
    let doc = null,
      czek = 0,
      trwa = false,
      zn = false;
    const stan = () => ({
      v: 1,
      s: S ? JSON.stringify(S) : "",
      b: JSON.stringify(best()),
      u: JSON.stringify(uzyte()),
      z: JSON.stringify(zuz()),
      p: ls.g(ZAP, ""),
      t: +ls.g("wrmet", 0) || 0
    });
    async function wyslij() {
      if (!doc) return;
      if (trwa) {
        zn = true;
        return;
      }
      trwa = true;
      try {
        await doc.set(stan());
      } catch (e) {}
      trwa = false;
      if (zn) {
        zn = false;
        wyslij();
      }
    }
    async function pobierz() {
      if (!doc || R) return;
      try {
        const p = await doc.get();
        if (p.metadata && p.metadata.fromCache && !p.exists) return;
        if (!p.exists) {
          if (+ls.g("wrmet", 0)) wyslij();
          return;
        }
        const d = p.data(),
          b = JSON.parse(d.b || "null");
        if (b && typeof b.stars == "number" && lepszy(best(), b)) ls.s(BEST, JSON.stringify(b));
        const mt = +ls.g("wrmet", 0) || 0;
        if (R || !(d.t > mt)) {
          if (d.t < mt) wyslij();
          else odswiez();
          return;
        }
        const s = d.s ? nowszy(JSON.parse(d.s)) : null;
        if (s && !zdrowe(s)) return;
        S = dopelnij(s);
        ls.s(KEY, s ? JSON.stringify(s) : null);
        if (typeof d.p == "string") ls.s(ZAP, d.p || null);
        try {
          const u = JSON.parse(d.u);
          if (Array.isArray(u) && u.length == 6) ls.s(UZ, d.u);
        } catch (e) {}
        try {
          const u = JSON.parse(d.z || "null");
          if (u && typeof u == "object") ls.s(UZ2, d.z);
        } catch (e) {}
        ls.s("wrmet", d.t);
        if (widok == "mapa" || widok == "tytul") odswiez();
      } catch (e) {}
    }
    if (!window.APKA && window.claude && claude.use)
      (async () => {
        try {
          const db = await claude.use("db"),
            us = await claude.use("user"),
            id = db && us ? await us.id() : null;
          if (!id) return;
          doc = db.collection("data/users/" + id).doc("wyprawa");
          await pobierz();
          document.addEventListener("visibilitychange", () => {
            if (!document.hidden) pobierz();
          });
        } catch (e) {}
      })();
    return {
      zapisz() {
        if (!doc) return;
        clearTimeout(czek);
        czek = setTimeout(wyslij, 900);
      }
    };
  })();
  /* ---- lektor ---- */
  const LEK = (() => {
    const Y = window.speechSynthesis;
    let on = ls.g("wrtts", "0") === "1",
      CT = null,
      glos = null;
    (async () => {
      try {
        CT = await claude.use("tts");
      } catch (e) {}
    })();
    const wyb = () => {
      const v = Y ? Y.getVoices() || [] : [];
      glos = v.find(x => /^pl(-|_|$)/i.test(x.lang) && /natural|online/i.test(x.name)) || v.find(x => /^pl(-|_|$)/i.test(x.lang)) || null;
    };
    if (Y) {
      wyb();
      try {
        Y.addEventListener("voiceschanged", wyb);
      } catch (e) {}
    }
    const stop = () => {
        try {
          if (APP) APP.cicho();
          else {
            if (CT) CT.stop();
            if (Y) Y.cancel();
          }
        } catch (e) {}
      },
      gl = Math.max(0.2, Math.min(1, VOL / 60));
    const sys = t => {
      if (!Y) return;
      const u = new SpeechSynthesisUtterance(t);
      u.lang = "pl-PL";
      if (glos) u.voice = glos;
      u.volume = gl;
      Y.speak(u);
    };
    const mow = t => {
      stop();
      try {
        MUSIC.duck("win");
      } catch (e) {}
      if (APP) {
        try {
          APP.czytaj(t, gl);
        } catch (e) {}
        return;
      }
      if (CT) {
        CT.speak(t, { language: "pl" }).catch(e => {
          if (!/stop|replac|interrupt|cancel/.test(String(e && e.code))) sys(t);
        });
        return;
      }
      sys(t);
    };
    return {
      stop,
      get on() {
        return on;
      },
      jest: () => !!(APP || CT || Y),
      ust(v) {
        on = v;
        ls.s("wrtts", v ? 1 : 0);
        v ? mow("Lektor włączony.") : stop();
      },
      czytaj(q) {
        if (on) mow(q);
      }
    };
  })();
  /* ---- ekran ---- */
  const el = $("gra"),
    RUCHWL = () => document.documentElement.classList.contains("ruchwl");
  function theme(k) {
    TBL = k;
    document.body.dataset.tbl = k;
    try {
      drawScene();
    } catch (e) {}
    MUSIC.start();
  }
  function ekran(w) {
    widok = w;
    document.body.dataset.w = w;
    window.STOP = w == "mapa" || w == "tytul";
    el.className = w == "wynik" ? "gra" : w;
    if (w != "mapa" && w != "tytul") MAPA.stop();
  }
  const gora = w =>
    `<header><h1>Wyprawa przez Śródziemie</h1>${S ? `<div class="stan"><span class="serca" role="img" aria-label="Siły drużyny: ${S.lv} z 3">${[0, 1, 2].map(i => serce(i < S.lv)).join("")}</span><span class="gw" aria-label="Gwiazdki">${gwi(1)}${sum(S.stars)} z ${GWM}</span></div>` : ""}<div class="ik">${w ? `<button id="wroc" title="Wróć na mapę" aria-label="Wróć na mapę">${ik("map")}<span>Mapa</span></button>` : `<button id="bmen" title="Menu główne" aria-label="Menu główne">${ik("dom")}<span>Menu</span></button>`}<button id="bzap" title="Zapis gry" aria-label="Zapis gry">${ik("zap")}</button><button id="bust" title="Ustawienia" aria-label="Ustawienia">${ik("ust")}</button>${document.fullscreenEnabled || window.APKA ? `<button class="fs" id="bfs" title="Pełny ekran" aria-label="Pełny ekran">${ik("fs")}</button>` : ""}</div></header>`;
  function pod() {
    $("bust").onclick = ustawienia;
    $("bzap").onclick = zapisGry;
    const f = $("bfs");
    if (f)
      f.onclick = () => {
        try {
          document.fullscreenElement
            ? document.exitFullscreen()
            : document.documentElement.requestFullscreen().catch(() => toast("Pełny ekran nie jest tu dostępny"));
        } catch (e) {}
      };
    const w = $("wroc");
    if (w) w.onclick = naMape;
    const m = $("bmen");
    if (m) m.onclick = () => tytul();
  }
  function przerwij() {
    clearInterval(TMR);
    LEK.stop();
    const q = $("qov");
    if (q) q.remove();
    R = null;
  }
  /* wyjście w środku etapu niczego nie kasuje: odpowiedzi i układ pytań są już zapisane w S.r */
  function naMape() {
    const byl = !!R;
    przerwij();
    render();
    if (byl && S && S.r[E0] && S.r[E0].kr.length < MES[E0].q) toast(`Etap zapisany. Czeka pytanie ${S.r[E0].kr.length + 1} z ${MES[E0].q}`);
  }
  let E0 = 0; /* ostatnio otwarty etap */
  const wznow = e => {
    const r = S && S.r[e];
    return !r ? "" : r.kr.length >= MES[e].q ? "Dokończ etap" : `Wróć do pytania ${r.kr.length + 1} z ${MES[e].q}`;
  };
  const rekord = b => (b ? `<p class="rek">Najlepszy wynik: ${gwi(1)} ${b.stars} z ${b.m || 27}${b.done ? ", wyprawa ukończona" : ""}</p>` : "");
  /* progi do zasad, zebrane z miejsca.js */
  const PROGI = MES.reduce((a, g) => {
    const p = `${g.need} z ${g.q}`,
      o = a.find(x => x[0] == p);
    o ? o[1].push(g.n) : a.push([p, [g.n]]);
    return a;
  }, [])
    .map(([p, n], i) => `<li>${n.join(", ")} <b>${p}${i ? "" : " dobrych"}</b></li>`)
    .join("");
  const ZASADY = `<p>Pytania, prawda czy fałsz, układanie kolejności, łączenie par i zgadywanie po poszlakach. Czas biegnie, a im dalej, tym mniej wolno błędów.</p><ul class="zas">${PROGI}</ul><p>Nieudany etap kosztuje jedno z trzech serc, a po utracie wszystkich wyprawa zaczyna się od nowa. Bezbłędny etap to 3 gwiazdki, jeden błąd to 2.</p><p>Pomoce dostajesz za bezbłędny etap i za każde 5 dobrych odpowiedzi z rzędu.</p><p>Mapę przesuwa się myszą albo palcem, a przybliża kółkiem lub dwoma palcami. Kliknij miejsce, wędrowca, statek albo orła, żeby się czegoś dowiedzieć.</p><p>Gra zapisuje się sama po każdej odpowiedzi, więc możesz przerwać w środku etapu. Przyciskiem z dyskietką zachowasz wybrany moment i wrócisz do niego później.</p>`,
    zasady = () => `<details><summary>Jak grać</summary>${ZASADY}</details>`;
  const pomoce = () =>
    `<div class="pomo" aria-label="Pomoce">${POM.map(([k, n], i) => `<span title="${n}">${ik(k)}${n} <b>${S.po[i]}</b></span>`).join("")}</div>`;
  const gd = g => `<p class="gd">${ik("pin")}<span>${g.g}</span></p>`;
  /* opis w panelu zmienia się razem z miejscem wybranym na mapie; przycisk zawsze prowadzi do bieżącego etapu */
  const opisM = i => {
    const g = MES[i],
      st = S ? S.st : 0,
      k = (S && S.stars[i]) || 0;
    return `<div class="okl"><p>${i < st && k ? `Etap ${i + 1}, zaliczony ${"★".repeat(k)}` : i < st ? `Etap ${i + 1}, do nadrobienia` : `Etap ${i + 1} z ${MES.length}`}</p><h2>${g.n}</h2></div>${gd(g)}<p class="zw">${g.d}</p>${i < st && !k ? `<button class="ma zalb" data-e="${i}">${wznow(i) || "Zagraj ten etap"}</button>` : ""}`;
  };
  /* miejsce z mapy, które nie jest etapem (punkty.js) */
  const RODZ = { osada: "Osada", twierdza: "Twierdza", ruiny: "Dawne dzieje", las: "Las", gora: "Góry", woda: "Woda i przeprawy", mrok: "Kraina cienia" };
  const opisP = q => {
    const p = MEP.find(x => x[0] == q);
    return `<div class="okl"><p>${RODZ[p[2]]}</p><h2>${p[1]}</h2></div><p>${p[4]}</p>`;
  };
  let czMuz = 0;
  /* ---- ekran główny: nad żywą mapą tytuł gry i menu ---- */
  function tytul(nowo) {
    const jest = widok == "tytul" && !nowo && el.querySelector(".ram"),
      st = S ? S.st : 0,
      r = S && S.r[st],
      gdzie = S && `Etap ${st + 1} z ${MES.length}, ${MES[st].n}${r && r.kr.length && r.kr.length < MES[st].q ? `, pytanie ${r.kr.length + 1}` : ""}`,
      h =
        `<h1><span>Wyprawa</span><span>przez Śródziemie</span></h1>` +
        `<nav class="menu" aria-label="Menu główne">${S ? `<button class="b" id="go">Kontynuuj<small>${gdzie}</small></button><button class="mn" id="nw">Nowa wyprawa</button>` : `<button class="b" id="go">Rozpocznij wyprawę</button>`}<button class="mn" id="wz">Wczytaj grę</button><button class="mn" id="bust">Ustawienia</button><button class="mn" id="jg">Jak grać</button>${location.protocol == "gra:" ? '<button class="mn" id="wy">Wyjdź z gry</button>' : ""}</nav>` +
        rekord(best());
    clearTimeout(czMuz);
    if (jest) {
      const t = el.querySelector(".tyt");
      t.classList.add("bez");
      t.innerHTML = h;
    } else {
      ekran("tytul");
      scrollTo(0, 0);
      el.innerHTML = `<div class="ram" aria-hidden="true">${MAPA.tlo()}</div><main class="tyt">${h}</main>`;
      MAPA.wstaw(el.querySelector(".ram"), RUCHWL(), st, null, true);
      TBL = "tytul";
      MUSIC.start();
    }
    $("go").onclick = () => (S ? render() : nowa());
    $("wz").onclick = zapisGry;
    $("bust").onclick = ustawienia;
    $("jg").onclick = jakGrac;
    if ($("wy")) $("wy").onclick = () => window.close();
    const n = $("nw");
    if (n)
      n.onclick = () => {
        /* trwająca wyprawa nie przepada: trafia na listę zapisów */
        if (!n.classList.contains("pew")) {
          n.classList.add("pew");
          n.innerHTML = "Na pewno? Kliknij jeszcze raz<small>Obecna wyprawa zostanie w zapisach</small>";
          return;
        }
        saveBest(false);
        zapiszL([migawka(2), ...zapisy().filter(y => !y.a)]);
        przerwij();
        nowa();
      };
    if (APP) most();
  }
  /* rysuje od nowa to, co gracz właśnie widzi */
  const odswiez = () => (widok == "tytul" ? tytul() : render());
  function jakGrac() {
    if ($("ust")) return;
    const u = document.createElement("div");
    u.id = "ust";
    u.setAttribute("role", "dialog");
    u.setAttribute("aria-label", "Jak grać");
    u.innerHTML = `<section class="pan jak"><h2>Jak grać</h2>${ZASADY}<button class="b" id="uz">Zamknij</button></section>`;
    u.onclick = e => {
      if (e.target === u || e.target.id == "uz") u.remove();
    };
    document.body.appendChild(u);
  }
  function render() {
    const b = best(),
      g = MES[S ? S.st : 0],
      st = S ? S.st : 0,
      sk = skok;
    skok = null;
    const zal = S ? MES.map((_, i) => i).filter(i => i < st && !S.stars[i]) : [];
    clearTimeout(czMuz);
    ekran("mapa");
    const pan = `<div id="opis">${S ? opisM(st) : `<div class="okl"><h2>${MES.length} etapów</h2></div><p>Przejdź cały szlak, od zielonych wzgórz Shire po ogień Góry Przeznaczenia. Przesuwaj mapę i przybliżaj ją kółkiem myszy albo dwoma palcami, a kliknij miejsce, wędrowca, statek albo orła, żeby się czegoś o nich dowiedzieć.</p>`}</div><button class="b" id="go">${S ? wznow(st) || "Wyrusz " + g.do : "Rozpocznij wyprawę"}</button>${!S && zapisy().length ? '<button class="lnk" id="wz">Wczytaj zapis</button>' : ""}<div class="zw">${zal.length ? `<p class="m">Nowe etapy, które możesz nadrobić bez ryzyka utraty serca:</p>${zal.map(i => `<button class="ma zalb" data-e="${i}">${MES[i].n}</button>`).join("")}` : ""}${S ? `<p class="m">Do zaliczenia: <b>${g.need} z ${g.q} dobrych odpowiedzi</b></p>${pomoce()}` : ""}${rekord(b)}${zasady()}</div>`;
    el.innerHTML =
      gora() +
      `<main><div class="ram">${MAPA.html(MES, S, sk)}</div><section class="pan">${pan}<button class="wiec" id="wiec" aria-expanded="false">Szczegóły</button></section></main>`;
    pod();
    $("wiec").onclick = e => {
      const p = el.querySelector(".pan"),
        o = p.classList.toggle("otw");
      e.target.textContent = o ? "Zwiń" : "Szczegóły";
      e.target.setAttribute("aria-expanded", o);
    };
    TBL = g.k;
    pokazSzlak(sk != null ? sk : st);
    /* w drodze przycisk skraca wędrówkę: od razu otwiera następne miejsce */
    if (sk != null) MAPA.idz(el.querySelector(".ram"), st, () => {});
    $("go").onclick = () => rusz();
    if ($("wz")) $("wz").onclick = zapisGry;
    const cu = el.querySelector(".men.cur");
    if (cu) cu.onclick = () => rusz();
    theme(g.k);
    if (APP) most();
  }
  function pokazSzlak(nr, ruch = RUCHWL()) {
    let pierw = true;
    MAPA.wstaw(el.querySelector(".ram"), ruch, nr, i => {
      if (pierw) {
        pierw = false;
        return;
      }
      const o = $("opis");
      if (!o || widok != "mapa") return;
      const n = o.cloneNode(false);
      const pkt = typeof i == "string";
      n.innerHTML = pkt ? opisP(i) : opisM(i);
      o.replaceWith(n);
      if (pkt) return;
      /* muzyka miejsca wchodzi dopiero, gdy ktoś zatrzyma się tam na dłużej */ clearTimeout(czMuz);
      czMuz = setTimeout(() => {
        if (widok == "mapa" && TBL != MES[i].k) {
          TBL = MES[i].k;
          MUSIC.start();
        }
      }, 1100);
    });
  }
  /* przybycie: najpierw samo miejsce, dopiero potem pytania */
  el.addEventListener("click", e => {
    const b = e.target.closest(".zalb");
    if (b && S) rusz(+b.dataset.e);
  });
  function rusz(e) {
    clearTimeout(czMuz);
    if (!S) {
      S = fresh();
      sv();
    }
    scrollTo(0, 0);
    E = E0 = e >= 0 && e < S.st ? e : S.st;
    const g = MES[E];
    R = null;
    KAMERA.ust(1, 0.5, 1);
    ekran("wejscie");
    theme(g.k);
    el.innerHTML =
      gora(1) +
      `<section class="wej"><p class="nr">Etap ${E + 1} z ${MES.length}</p><h2>${g.n}</h2><p>${g.d}</p>${gd(g)}<p class="cel">Potrzeba ${g.need} dobrych odpowiedzi z ${g.q}</p><button class="b" id="start">${wznow(E) || "Zaczynamy"}</button></section>`;
    pod();
    requestAnimationFrame(() => KAMERA.ust(0.12, 0.4));
    $("start").onclick = zacznij;
    if (APP) most();
  }
  function zacznij() {
    const g = MES[E];
    /* R i S.r[E] to ten sam obiekt, więc każdy zapis postępu obejmuje też środek etapu */
    if (S.r[E]) {
      R = S.r[E];
      R.i = R.kr.length;
      R.ok = R.kr.filter(Boolean).length;
      if (R.i >= g.q) return end();
    } else {
      R = S.r[E] = { i: 0, ok: 0, kr: [], taken: [] };
      R.plan = plan(g);
      sv();
    }
    hud();
    if (APP) most();
    setTimeout(ask, 280);
  }
  function hud() {
    ekran("gra");
    const g = MES[E];
    el.innerHTML =
      gora(1) +
      `<div class="hud"><span>${g.n}</span><span class="kr" role="img" aria-label="Pytanie ${R.i + 1} z ${g.q}, dobrych ${R.ok}">${Array.from({ length: g.q }, (_, i) => `<i class="${i < R.kr.length ? (R.kr[i] ? "d" : "z") : i == R.i ? "t" : ""}"></i>`).join("")}</span><span>dobre ${R.ok} z ${g.need}<em> potrzebnych</em></span>${S.se > 1 ? `<span class="ser">seria ${S.se}</span>` : ""}</div>`;
    pod();
  }
  function pickQ(g) {
    const K = g.c.slice();
    for (let t = 0; t < 60; t++) {
      const c = K[rr(K.length)],
        L = MEQ[c];
      if (S.used[c].length >= L.length) S.used[c] = [];
      const U = new Set(S.used[c]),
        free = [];
      for (let i = 0; i < L.length; i++) if (!U.has(i) && !R.taken.some(x => x[0] == c && x[1] == i)) free.push(i);
      if (!free.length) {
        S.used[c] = [];
        continue;
      }
      const i = free[rr(free.length)];
      R.taken.push([c, i]);
      S.used[c].push(i);
      sv();
      return [c, i];
    }
    return [K[0], 0];
  }
  function tasuj(a) {
    for (let i = a.length - 1; i > 0; i--) {
      const j = rr(i + 1);
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }
  /* układ etapu: ok. 60% zadań z tego miejsca (różne rodzaje), reszta z dużej puli; pierwsze pytanie zawsze proste w obsłudze */
  function plan(g) {
    const L = MEZ[g.k] || [],
      n = Math.min(L.length, Math.round(g.q * 0.6));
    let u = S.z[g.k] || [];
    if (L.length - u.length < 1) u = [];
    S.z[g.k] = u.slice();
    const wol = tasuj(L.map((_, i) => i).filter(i => !u.includes(i))),
      W = [],
      wez = (...t) => {
        const i = wol.findIndex(x => t.includes(L[x][0]));
        if (i >= 0 && W.length < n) W.push(wol.splice(i, 1)[0]);
      };
    wez("kol", "par");
    wez("kto");
    wez("pf");
    if (n > 5) {
      const byl = L[W[0]] && L[W[0]][0];
      wez(byl == "kol" ? "par" : "kol");
    }
    while (W.length < n && wol.some(x => L[x][0] == "w")) wez("w");
    while (W.length < n && wol.length) W.push(wol.shift());
    const P = tasuj([...W.map(m => ({ m })), ...Array.from({ length: g.q - W.length }, () => ({}))]),
      pr = P.findIndex(x => x.m == null || ["w", "pf"].includes(L[x.m][0]));
    if (pr > 0) [P[0], P[pr]] = [P[pr], P[0]];
    return P;
  }
  let KL = null;
  function zadanie(g, p) {
    if (p.m != null) {
      const x = MEZ[g.k][p.m];
      if (!Array.isArray(S.z[g.k])) S.z[g.k] = [];
      if (!S.z[g.k].includes(p.m)) S.z[g.k].push(p.m);
      sv();
      const b = { kat: g.n, kol: "#ecc268", t: x[0], q: x[1], f: x[x.length - 1] };
      if (x[0] == "w") return { ...b, ok: x[2][0], o: tasuj(x[2].slice()), s: 20 };
      if (x[0] == "pf") return { ...b, ok: x[2] ? "Prawda" : "Fałsz", o: ["Prawda", "Fałsz"], s: 20, pod: "Prawda czy fałsz?" };
      if (x[0] == "kto") return { ...b, h: x[2], ok: x[3][0], o: tasuj(x[3].slice()), s: 30 };
      if (x[0] == "kol") return { ...b, ok: x[2], o: miesz(x[2]), s: 40, pod: "Klikaj po kolei, od pierwszego do ostatniego" };
      return { ...b, ok: x[2], o: miesz(x[2].map(y => y[1])), s: 50, pod: "Wybierz z lewej, potem z prawej" };
    }
    if (!p.q) {
      p.q = pickQ(g);
      sv();
    }
    const [c, i] = p.q,
      q = MEQ[c][i];
    return { kat: MEC[c][0], kol: MEC[c][1], t: "w", q: q[0], ok: q[1], o: tasuj(q.slice(1)), s: 20, f: "" };
  }
  const miesz = a => {
    let b;
    do b = tasuj(a.slice());
    while (b.every((x, i) => x === a[i]));
    return b;
  };
  function ask(zam) {
    if (!R) return;
    if (zam) R.plan[R.i] = {};
    const g = MES[E],
      z = (KL = zadanie(g, R.plan[R.i])),
      old = $("qov");
    if (old) old.remove();
    hud();
    KAMERA.etap(R.i, g.q);
    const T = z.t;
    let s = z.s;
    const lit = (x, k) => `<button class="o" data-k="${k}">${T == "pf" ? "" : `<span class="lt">${"ABCD"[k]}</span>`}<span>${esc(x)}</span></button>`;
    const cialo =
      T == "kol"
        ? `<div class="kol">${z.o.map((x, k) => `<button class="k" data-k="${k}"><span class="lt"></span><span>${esc(x)}</span></button>`).join("")}</div>`
        : T == "par"
          ? `<div class="par">${z.ok.map((x, k) => `<button class="pl" data-k="${k}" style="grid-row:${k + 1};grid-column:1"><span class="lt">${k + 1}</span><span>${esc(x[0])}</span></button><button class="pr" data-k="${k}" style="grid-row:${k + 1};grid-column:2"><span class="lt"></span><span>${esc(z.o[k])}</span></button>`).join("")}</div>`
          : `<div class="od">${z.o.map(lit).join("")}</div>`;
    const o = document.createElement("div");
    o.id = "qov";
    o.setAttribute("role", "dialog");
    o.setAttribute("aria-label", "Pytanie");
    o.innerHTML = `<div class="qc t-${T}" style="--cc:${z.kol}"><div class="qh"><span class="kat">${esc(z.kat)}</span><div class="pom">${POM.map(([k, n], i) => `<button data-p="${i}" title="${n}" aria-label="${n}, zostało ${S.po[i]}">${ik(k)}<b>${S.po[i]}</b></button>`).join("")}</div><div class="tmr"><svg viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15.9"/><circle class="cz" cx="18" cy="18" r="15.9" pathLength="100"/></svg><span>${s}</span></div></div><div class="qb"><p class="qt">${esc(z.q)}</p>${z.pod ? `<p class="pod">${z.pod}</p>` : ""}${z.h ? '<ul class="posz"></ul>' : ""}${cialo}${T == "kol" || T == "par" ? '<button class="b spr" id="spr" disabled>Sprawdź</button>' : ""}</div></div>`;
    document.body.appendChild(o);
    const qc = o.querySelector(".qc"),
      br = qc.querySelector(".cz"),
      lb = qc.querySelector(".tmr span"),
      A = x => [...o.querySelectorAll(x)];
    let t0 = performance.now(),
      pocz = t0,
      ostT = t0,
      pel = s,
      tk = 6,
      kon = false,
      hn = 0,
      wyb = [],
      akt = 0,
      pa = [null, null, null, null];
    const poszl = () => {
      if (!z.h || (kon && hn >= 3)) return;
      const u = o.querySelector(".posz");
      u.querySelector(".czeka")?.remove();
      if (hn < 3) {
        u.insertAdjacentHTML("beforeend", `<li>${esc(z.h[hn])}</li>`);
        hn++;
      }
      if (hn < 3) u.insertAdjacentHTML("beforeend", '<li class="czeka">kolejna poszlaka za chwilę</li>');
    };
    if (z.h) poszl();
    const pomSyn = () =>
      A(".pom button").forEach(b => {
        const i = +b.dataset.p;
        b.querySelector("b").textContent = S.po[i];
        b.disabled = kon || S.po[i] < 1 || (i == 0 && (z.pol || (T != "w" && T != "kto")));
      });
    pomSyn();
    const koniec = (good, czas) => {
      if (kon) return;
      kon = true;
      clearInterval(TMR);
      LEK.stop();
      qc.classList.add("done");
      qc.classList.remove("hurry");
      while (z.h && hn < 3) poszl();
      const sp = $("spr");
      if (sp) sp.remove();
      sfx(good ? "ok" : "bad");
      let nag = "";
      S.tot++;
      if (good) {
        R.ok++;
        S.ok++;
        S.se++;
        if (S.se % 5 == 0) nag = dajPomoc();
      } else S.se = 0;
      R.kr.push(good);
      sv();
      hud();
      pomSyn();
      const last = R.i + 1 >= g.q,
        pop = T == "kol" || T == "par" ? "" : " Poprawna odpowiedź: " + esc(z.ok);
      o.querySelector(".qb").insertAdjacentHTML(
        "beforeend",
        `<div class="dol" role="status"><div><p class="res ${good ? "ok" : "no"}">${good ? "Dobrze!" : czas ? "Czas minął." + pop : T == "kol" || T == "par" ? "Nie całkiem. Tak powinno być." : "Źle." + pop}</p>${z.f ? `<p class="fakt">${esc(z.f)}</p>` : ""}${nag ? `<p class="nag">${ik(POM[nag - 1][0])}Seria ${S.se}! Dodatkowa pomoc: ${POM[nag - 1][1].toLowerCase()}</p>` : ""}</div><button class="b" id="dalej">${last ? "Zakończ etap" : "Dalej"}</button></div>`
      );
      const d = $("dalej");
      d.onclick = () => {
        d.onclick = null;
        o.classList.add("out");
        setTimeout(() => {
          o.remove();
          if (!R) return;
          R.i++;
          R.i >= g.q ? end() : ask();
        }, 300);
      };
      if (matchMedia("(pointer:fine)").matches) d.focus({ preventScroll: true });
      d.scrollIntoView({ block: "nearest" });
    };
    const pick = b => {
      if (kon) return;
      const good = !!b && z.o[+b.dataset.k] === z.ok;
      A(".o").forEach(x => {
        x.onclick = null;
        x.classList.add(z.o[+x.dataset.k] === z.ok ? "good" : x === b ? "bad" : "dim");
      });
      koniec(good, !b);
    };
    const kolSyn = () => {
      A(".k").forEach(b => {
        const i = wyb.indexOf(+b.dataset.k);
        b.classList.toggle("wyb", i >= 0);
        b.querySelector(".lt").textContent = i >= 0 ? i + 1 : "";
      });
      $("spr").disabled = wyb.length < 4;
    };
    const kolKon = czas => {
      if (kon) return;
      const dob = !czas && wyb.length == 4 && wyb.every((k, i) => z.o[k] === z.ok[i]),
        moje = wyb.map(k => z.o[k]);
      o.querySelector(".kol").innerHTML = z.ok
        .map((x, i) => `<div class="k ${moje[i] === x ? "good" : "bad"}"><span class="lt">${i + 1}</span><span>${esc(x)}</span></div>`)
        .join("");
      koniec(dob, czas);
    };
    const parSyn = () => {
      A(".pl").forEach(b => {
        const k = +b.dataset.k;
        b.classList.toggle("akt", akt === k && !kon);
        pa[k] != null ? (b.dataset.c = k) : delete b.dataset.c;
      });
      A(".pr").forEach(b => {
        const l = pa.indexOf(+b.dataset.k);
        b.querySelector(".lt").textContent = l >= 0 ? l + 1 : "";
        l >= 0 ? (b.dataset.c = l) : delete b.dataset.c;
      });
      $("spr").disabled = pa.includes(null);
    };
    const parKon = czas => {
      if (kon) return;
      const d = z.ok.map((x, i) => pa[i] != null && z.o[pa[i]] === x[1]),
        dob = !czas && d.every(Boolean);
      o.querySelector(".par").innerHTML = z.ok
        .map(
          (x, i) =>
            `<div class="pl ${d[i] ? "good" : "bad"}"><span class="lt">${i + 1}</span><span>${esc(x[0])}</span></div><div class="pr ${d[i] ? "good" : "bad"}"><span class="lt">${i + 1}</span><span>${esc(x[1])}</span></div>`
        )
        .join("");
      koniec(dob, czas);
    };
    A(".o").forEach(b => (b.onclick = () => pick(b)));
    if (T == "kol") {
      A(".k").forEach(
        b =>
          (b.onclick = () => {
            const k = +b.dataset.k,
              i = wyb.indexOf(k);
            if (i >= 0) wyb.splice(i, 1);
            else if (wyb.length < 4) wyb.push(k);
            sfx("step");
            kolSyn();
          })
      );
      $("spr").onclick = () => kolKon();
    }
    if (T == "par") {
      parSyn();
      A(".pl").forEach(
        b =>
          (b.onclick = () => {
            const k = +b.dataset.k;
            pa[k] = null;
            akt = k;
            parSyn();
          })
      );
      A(".pr").forEach(
        b =>
          (b.onclick = () => {
            const r = +b.dataset.k,
              l = pa.indexOf(r);
            if (l >= 0) {
              pa[l] = null;
              akt = l;
            } else {
              if (akt == null || akt < 0) akt = pa.indexOf(null);
              if (akt < 0) return;
              pa[akt] = r;
              akt = pa.indexOf(null);
            }
            sfx("step");
            parSyn();
          })
      );
      $("spr").onclick = () => parKon();
    }
    A(".pom button").forEach(
      b =>
        (b.onclick = () => {
          const i = +b.dataset.p;
          if (kon || S.po[i] < 1) return;
          S.po[i]--;
          sv();
          if (i == 0) {
            z.pol = 1;
            tasuj(A(".o").filter(x => z.o[+x.dataset.k] !== z.ok))
              .slice(0, 2)
              .forEach(x => {
                x.classList.add("nie");
                x.onclick = null;
              });
          } else if (i == 1) {
            t0 += 15000;
            pel = Math.max(pel, s - (performance.now() - t0) / 1000);
            tk = 6;
            qc.classList.remove("hurry");
          } else {
            clearInterval(TMR);
            LEK.stop();
            o.classList.add("out");
            kon = true;
            setTimeout(() => {
              o.remove();
              ask(1);
            }, 280);
            return;
          }
          pomSyn();
        })
    );
    setTimeout(() => {
      if (o.isConnected && !kon)
        LEK.czytaj(
          z.q +
            (/[.?!:]$/.test(z.q) ? " " : ". ") +
            (z.h ? z.h[0] + " " : "") +
            (T == "pf" ? "Prawda czy fałsz?" : T == "par" ? "" : z.o.map((x, i) => (T == "kol" ? "" : "ABCD"[i] + ": ") + x + ".").join(" "))
        );
    }, 350);
    TMR = setInterval(
      () => {
        /* otwarte okno zapisu albo ustawień zatrzymuje czas */
        const te = performance.now();
        if ($("ust")) {
          t0 += te - ostT;
          pocz += te - ostT;
        }
        ostT = te;
        const left = Math.max(0, s - (te - t0) / 1000);
        br.style.strokeDashoffset = 100 - 100 * Math.min(1, left / pel);
        lb.textContent = Math.ceil(left);
        if (z.h && hn < 3 && performance.now() - pocz > hn * 7000) poszl();
        if (left <= 5) {
          qc.classList.add("hurry");
          if (Math.ceil(left) < tk && left > 0) {
            tk = Math.ceil(left);
            sfx("tick");
          }
        }
        if (left <= 0) {
          clearInterval(TMR);
          T == "kol" ? kolKon(1) : T == "par" ? parKon(1) : pick(null);
        }
      },
      LEKKO ? 200 : 100
    );
  }
  function dajPomoc() {
    const m = S.po
      .map((x, i) => [x, i])
      .filter(x => x[0] < MAXP)
      .sort((a, b) => a[0] - b[0]);
    if (!m.length) return "";
    const naj = m.filter(x => x[0] == m[0][0]),
      i = naj[rr(naj.length)][1];
    S.po[i]++;
    return i + 1;
  }
  const karta = (h, p) => {
    ekran("wynik");
    KAMERA.ust(0.5, 0.35);
    el.innerHTML = gora() + `<div class="wyn"><section class="pan">${h}</section></div>`;
    pod();
    Object.keys(p).forEach(k => {
      $(k).onclick = p[k];
    });
    if (APP) most();
  };
  function end() {
    const g = MES[E],
      ok = R.ok,
      k = starsOf(g, ok),
      zal = E < S.st; /* etap nadrabiany po drodze: nie przesuwa drużyny i nie zabiera serca */
    R = null;
    delete S.r[E];
    if (!k && zal) {
      S.se = 0;
      sfx("bad");
      sv();
      const e = E;
      return karta(
        `<h2>${g.n}: nie tym razem</h2><p>Dobre odpowiedzi: <b>${ok} z ${g.q}</b>, a trzeba było ${g.need}.</p><p>To etap do nadrobienia, więc drużyna nie traci serca.</p><button class="b" id="na">Jeszcze raz</button><button class="lnk" id="mp">Na mapę</button>`,
        { na: () => rusz(e), mp: render }
      );
    }
    if (k) {
      S.stars[E] = Math.max(S.stars[E] || 0, k);
      const nag = k == 3 ? dajPomoc() : "";
      if (zal) {
        sfx("wedge");
        sv();
        return karta(
          `<div class="gwi" role="img" aria-label="Gwiazdki: ${k} z 3">${[0, 1, 2].map(i => gwi(i < k)).join("")}</div><h2>${g.n}: etap nadrobiony</h2><p>Dobre odpowiedzi: <b>${ok} z ${g.q}</b></p>${nag ? `<p class="nag">${ik(POM[nag - 1][0])}Bezbłędnie! Pomoc: ${POM[nag - 1][1].toLowerCase()}</p>` : ""}<button class="b" id="na">Na mapę</button>`,
          { na: render }
        );
      }
      S.st++;
      sfx("wedge");
      if (S.st >= MES.length) return win();
      sv();
      const od = S.st - 1;
      return karta(
        `<div class="gwi" role="img" aria-label="Gwiazdki: ${k} z 3">${[0, 1, 2].map(i => gwi(i < k)).join("")}</div><h2>${g.n}: etap zaliczony</h2><p>Dobre odpowiedzi: <b>${ok} z ${g.q}</b></p>${nag ? `<p class="nag">${ik(POM[nag - 1][0])}Bezbłędnie! Pomoc: ${POM[nag - 1][1].toLowerCase()}</p>` : ""}<button class="b" id="na">Dalej, ${MES[S.st].do}</button>`,
        {
          na: () => {
            skok = od;
            scrollTo(0, 0);
            render();
          }
        }
      );
    }
    S.lv--;
    S.se = 0;
    sfx("bad");
    if (S.lv <= 0) return lose();
    sv();
    karta(
      `<h2>${g.n}: nie tym razem</h2><p>Dobre odpowiedzi: <b>${ok} z ${g.q}</b>, a trzeba było ${g.need}.</p><p>Drużyna traci jedno serce. Zostało: <b>${S.lv}</b>. Przy następnej próbie pytania będą inne.</p><button class="b" id="na">Na mapę</button>`,
      { na: render }
    );
  }
  const nowa = () => {
    S = fresh();
    sv();
    render();
  };
  function win() {
    saveBest(true);
    const t = sum(S.stars),
      ok = S.ok,
      tot = S.tot,
      pc = tot ? Math.round((100 * ok) / tot) : 0;
    S = null;
    sv();
    theme("przystanie");
    sfx("win");
    karta(
      `<div class="gwi" role="img" aria-label="Wyprawa ukończona">${gwi(1) + gwi(1) + gwi(1)}</div><h2>Pierścień zniszczony!</h2><p>Cały szlak za Tobą, od Shire po Górę Przeznaczenia. Czas odpocząć w Szarych Przystaniach.</p><p>Gwiazdki: <b>${t} z ${GWM}</b><br>Dobre odpowiedzi: <b>${ok} z ${tot}</b> (${pc}%)</p><button class="b" id="na">Nowa wyprawa</button><button class="lnk" id="mp">Na mapę</button>`,
      { na: nowa, mp: render }
    );
  }
  function lose() {
    const at = MES[S.st].n,
      t = sum(S.stars);
    saveBest(false);
    S = null;
    sv();
    karta(
      `<h2>Wyprawa przerwana</h2><p>Siły drużyny wyczerpały się w miejscu: <b>${at}</b>.</p><p>Zdobyte gwiazdki: <b>${t} z ${GWM}</b></p><button class="b" id="na">Spróbuj od nowa</button>${zapisy().length ? '<button class="ma" id="wz">Wczytaj zapis</button>' : ""}<button class="lnk" id="mp">Na mapę</button>`,
      { na: nowa, mp: render, ...(zapisy().length ? { wz: zapisGry } : {}) }
    );
  }
  /* ---- ustawienia ---- */
  const opisz = s => (s ? `etap ${s.st + 1} z ${MES.length} (${MES[s.st].n}), serca: ${s.lv}, gwiazdki: ${sum(s.stars)}` : "brak trwającej wyprawy");
  function wczytaj(t) {
    const m = String(t).match(/WP1\.([A-Za-z0-9+/=]+)/);
    if (!m) throw "To nie jest tekst z postępem wyprawy";
    let d;
    try {
      d = JSON.parse(atob(m[1]));
    } catch (e) {
      throw "Tekst jest niepełny, skopiuj go jeszcze raz";
    }
    if (d.s) d.s = nowszy(d.s);
    if (d.s && !zdrowe(d.s)) throw "Tekst jest uszkodzony, skopiuj go jeszcze raz";
    if (!d.s && !d.b) throw "W tym tekście nie ma postępu";
    if (d.b && typeof d.b.stars == "number" && lepszy(best(), d.b))
      ls.s(BEST, JSON.stringify({ stars: +d.b.stars, done: !!d.b.done, ok: +d.b.ok || 0, tot: +d.b.tot || 0, m: +d.b.m || 27, t: +d.b.t || 0 }));
    if (d.s) S = dopelnij(d.s);
    sv();
    return d.s ? "Wczytano: " + opisz(d.s) : "Wczytano najlepszy wynik";
  }
  async function kopiuj(t) {
    try {
      await navigator.clipboard.writeText(t);
      return true;
    } catch (e) {}
    const a = document.createElement("textarea");
    a.value = t;
    a.style.cssText = "position:fixed;left:-99px;top:0;width:10px";
    document.body.appendChild(a);
    a.select();
    let r = false;
    try {
      r = document.execCommand("copy");
    } catch (e) {}
    a.remove();
    return r;
  }
  /* ---- okno „Zapis gry” ---- */
  function zapisGry() {
    if ($("ust")) return;
    const u = document.createElement("div"),
      zam = () => u.remove(),
      kiedy = t => new Date(t).toLocaleString("pl", { day: "numeric", month: "long", hour: "2-digit", minute: "2-digit" });
    u.id = "ust";
    u.setAttribute("role", "dialog");
    u.setAttribute("aria-label", "Zapis gry");
    u.onclick = e => {
      if (e.target === u) zam();
    };
    const rys = () => {
      const L = zapisy(),
        pel = L.filter(x => !x.a).length >= MAXZ;
      u.innerHTML = `<section class="pan zaps"><h2>Zapis gry</h2><p class="m">Gra zapisuje się sama po każdej odpowiedzi. Tutaj możesz zachować wybrany moment i wrócić do niego, kiedy chcesz.</p>${
        S ? `<button class="b" id="zz"${pel ? " disabled" : ""}>Zapisz teraz</button><p class="m">${pel ? "Lista jest pełna. Usuń któryś zapis, żeby zrobić miejsce." : "Teraz: " + esc(opisz(S))}</p>` : `<p class="m">Nie ma teraz trwającej wyprawy, więc nie ma czego zapisać.</p>`
      }${L.map((x, i) => {
        const s = nowszy(x.s),
          g = MES[s.st] || MES[0],
          r = s.r && s.r[s.st];
        return `<div class="zp"><div><b>${s.st + 1}. ${esc(g.n)}</b><small>${x.a ? (x.a == 2 ? "Sprzed nowej wyprawy, " : "Sprzed ostatniego wczytania, ") : ""}${kiedy(x.t)}</small><small>serca: ${+s.lv}, gwiazdki: ${sum(s.stars)}${r && r.kr && r.kr.length ? `, pytanie ${Math.min(g.q, r.kr.length + 1)} z ${g.q}` : ""}</small></div><button class="ma" data-w="${i}">Wczytaj</button><button class="ma us" data-u="${i}" title="Usuń zapis" aria-label="Usuń zapis">${ik("kos")}</button></div>`;
      }).join("")}${L.length ? "" : '<p class="m">Lista zapisów jest pusta.</p>'}<button class="lnk" id="uz">Zamknij</button></section>`;
      $("uz").onclick = zam;
      if ($("zz"))
        $("zz").onclick = () => {
          zapiszL([migawka(0), ...zapisy()]);
          sfx("step");
          rys();
          toast("Gra zapisana");
        };
      u.querySelectorAll("[data-w]").forEach(
        b =>
          (b.onclick = () => {
            zam();
            wczytajZ(L[+b.dataset.w]);
          })
      );
      u.querySelectorAll("[data-u]").forEach(
        b =>
          (b.onclick = () => {
            /* usuwa dopiero drugie kliknięcie */
            if (!b.classList.contains("pew")) {
              b.classList.add("pew");
              b.setAttribute("aria-label", "Na pewno usunąć? Kliknij jeszcze raz");
              toast("Kliknij jeszcze raz, aby usunąć ten zapis");
              return;
            }
            const t = L[+b.dataset.u].t;
            zapiszL(zapisy().filter(x => x.t != t));
            rys();
          })
      );
    };
    document.body.appendChild(u);
    rys();
  }
  function ustawienia() {
    if ($("ust")) return;
    const u = document.createElement("div");
    u.id = "ust";
    u.setAttribute("role", "dialog");
    u.setAttribute("aria-label", "Ustawienia");
    const ru = (i, n, id, sl) =>
      `<div class="ru">${ik(i)}<b>${n}</b>${sl ? `<input type="range" id="${id}s" min="0" max="100" step="5" aria-label="${n}, głośność">` : ""}<button class="tg" id="${id}"></button></div>`;
    u.innerHTML = `<section class="pan"><h2>Ustawienia</h2>${ru("snd", "Dźwięk", "u1", 1)}${ru("muz", "Muzyka", "u2", 1)}${ru("las", "Odgłosy otoczenia", "u3", 1)}${APP && APP.muzyka ? ru("tel", "Muzyka po wygaszeniu ekranu", "u6") : ""}${ru("lek", "Lektor czyta pytania", "u4")}${ru("ruch", "Ruch w tle", "u5")}
   <div class="ru">${ik("pos")}<b>Postęp</b><small>${esc(opisz(S))}. Możesz go przenieść z innego urządzenia albo z Wielkiego Quizu: tam skopiuj, tu wklej.</small></div><div class="pp"><button class="ma" id="pz">Zapisy gry</button><button class="ma" id="pk">Skopiuj postęp</button><button class="ma" id="pw">Wklej postęp</button>${S ? `<button class="ma" id="pn">Zacznij od nowa</button>` : ""}<textarea id="pt" hidden placeholder="Wklej tu skopiowany tekst (zaczyna się od WP1)" aria-label="Skopiowany postęp"></textarea><button class="ma" id="po" hidden>Wczytaj</button></div>
   <button class="b" id="uz">Gotowe</button><p class="m" style="text-align:center;font-size:15px">Wersja ${esc(document.querySelector('meta[name="wq-version"]').content)} · ${ILE} pytań</p></section>`;
    document.body.appendChild(u);
    const zam = () => u.remove();
    u.onclick = e => {
      if (e.target === u) zam();
    };
    $("uz").onclick = zam;
    const P = [
      [
        "u1",
        () => SND,
        v => {
          SND = v;
          ls.s("wrsnd", v ? 1 : 0);
          MUSIC.start();
        },
        () => VOL,
        v => {
          VOL = v;
          ls.s("wrvol", v);
          MUSIC.start();
        }
      ],
      ["u2", () => MUSIC.on, v => MUSIC.wl(v), () => MUSIC.vol, v => MUSIC.setVol(v)],
      ["u3", () => DZW.ov > 0, v => DZW.setOv(v ? 50 : 0), () => DZW.ov, v => DZW.setOv(v)],
      [
        "u4",
        () => LEK.on,
        v => {
          if (v && !LEK.jest()) {
            toast("To urządzenie nie ma lektora");
            return;
          }
          LEK.ust(v);
        }
      ],
      ["u5", () => document.documentElement.classList.contains("ruchwl"), v => setRuch(v)],
      [
        "u6",
        () => wqTloOn,
        v => {
          wqTloOn = v;
          ls.s("wrmtlo", v ? 1 : 0);
          if (APP) most();
        }
      ]
    ].filter(p => $(p[0]));
    const syn = () =>
      P.forEach(([id, g, , sg]) => {
        const b = $(id),
          w = !!g();
        b.textContent = w ? "Wł." : "Wył.";
        b.classList.toggle("off", !w);
        b.setAttribute("aria-pressed", w);
        const s = $(id + "s");
        if (s && document.activeElement !== s) s.value = sg();
      });
    P.forEach(([id, g, st, sg, ss]) => {
      $(id).onclick = () => {
        st(!g());
        syn();
      };
      const s = $(id + "s");
      if (s)
        s.oninput = () => {
          const v = +s.value;
          ss(v);
          if (v > 0 && !g()) st(true);
          syn();
          if (id == "u3" && v > 0) ss(v);
        };
    });
    syn();
    $("pz").onclick = () => {
      zam();
      zapisGry();
    };
    $("pk").onclick = async () => {
      if (!S && !best()) {
        toast("Nie ma jeszcze postępu do skopiowania");
        return;
      }
      toast(
        (await kopiuj("WP1." + btoa(JSON.stringify({ s: S, b: best() })))) ? "Skopiowano. Wklej na drugim urządzeniu" : "Nie udało się skopiować"
      );
    };
    $("pw").onclick = () => {
      $("pt").hidden = $("po").hidden = false;
      $("pt").focus();
    };
    $("po").onclick = () => {
      try {
        const t = wczytaj($("pt").value);
        zam();
        przerwij();
        render();
        toast(t);
      } catch (e) {
        toast(String(e));
      }
    };
    const n = $("pn");
    if (n)
      n.onclick = () => {
        if (!n.dataset.c) {
          n.dataset.c = 1;
          n.textContent = "Na pewno? Kliknij jeszcze raz";
          return;
        }
        saveBest(false);
        przerwij();
        S = null;
        sv();
        zam();
        odswiez();
      };
  }
  /* ---- klawiatura ---- */
  addEventListener("keydown", e => {
    const t = e.target;
    if (t && /^(INPUT|TEXTAREA)$/.test(t.tagName) && e.key != "Escape") return;
    if (e.key == "Escape") {
      const u = $("ust");
      if (u) u.remove();
      else if (widok == "gra" || widok == "wejscie") naMape();
      else if (widok != "tytul") tytul();
      return;
    }
    if ($("ust")) return;
    if (widok == "tytul") {
      const d = { ArrowDown: 1, ArrowUp: -1 }[e.key];
      if (!d) return;
      e.preventDefault();
      const M = [...el.querySelectorAll(".menu button")],
        i = M.indexOf(document.activeElement);
      M[i < 0 ? (d > 0 ? 0 : M.length - 1) : (i + d + M.length) % M.length].focus();
      return;
    }
    if (widok == "wejscie" && e.key == "Enter" && document.activeElement !== $("start")) {
      e.preventDefault();
      $("start").click();
      return;
    }
    const o = $("qov");
    if (!o || e.ctrlKey || e.altKey || e.metaKey) return;
    const k = "abcd".indexOf(e.key.toLowerCase()),
      n = k >= 0 ? k : "1234".indexOf(e.key);
    if (n >= 0 && e.key.length == 1) {
      const b = o.querySelectorAll(".o,button.k")[n];
      if (b && b.onclick) b.click();
    } else if (e.key == "Enter") {
      const d = $("dalej") || $("spr");
      if (d && !d.disabled && document.activeElement !== d) {
        e.preventDefault();
        d.click();
      }
    }
  });
  /* ---- aplikacja na telefon (most WQApp) ---- */
  let mt = null;
  function most() {
    const w = (n, ...a) => {
      try {
        return APP[n](...a);
      } catch (e) {}
    };
    w("ekran", widok != "mapa" && widok != "tytul");
    if (typeof APP.muzyka == "function") {
      let v = false;
      try {
        v = !!(wqTloOn && DZW.slychac());
      } catch (e) {}
      if (v !== mt) {
        mt = v;
        w("muzyka", v);
      }
    }
  }
  if (APP) {
    try {
      APP.online(false, "");
    } catch (e) {}
    setInterval(most, 1500);
    window.wqCisza = v => {
      wqCiszaT = !!v;
      MUSIC.start();
    };
    let ost = 0;
    window.wqWstecz = () => {
      const u = $("ust");
      if (u) {
        u.remove();
        return 1;
      }
      if (widok == "gra") {
        naMape();
        return 1;
      }
      if (widok == "wynik" || widok == "wejscie") {
        render();
        return 1;
      }
      if (widok != "tytul") {
        tytul();
        return 1;
      }
      if (Date.now() - ost < 2600) return 0;
      ost = Date.now();
      toast("Naciśnij Wstecz jeszcze raz, aby zamknąć grę");
      return 1;
    };
    let nw = 0;
    window.wqNowaWersja = () => {
      if (nw) return;
      nw = 1;
      const t = setInterval(() => {
        if ((widok == "mapa" || widok == "tytul") && !$("ust")) {
          clearInterval(t);
          try {
            APP.uruchomNowa();
          } catch (e) {}
        }
      }, 1500);
    };
  }
  const up = (location.search.match(/[?&]upd=([\d.]+)/) || [])[1];
  tytul();
  if (up) setTimeout(() => toast("Gra zaktualizowana do wersji " + up), 900);
  const _sr = window.setRuch;
  window.setRuch = v => {
    _sr(v);
    if (widok == "tytul") tytul(1);
    else if (widok == "mapa" && el.querySelector(".ram")) render();
  };
  window.WYP = {
    MEZ,
    stan: () => ({ S, R, widok, E }),
    zapisy,
    wczytaj,
    MES,
    klucz: () => KL,
    tytul,
    skacz: n => {
      S = fresh();
      S.st = n;
      S.stars = Array(n).fill(3);
      sv();
      render();
    }
  };
})();
