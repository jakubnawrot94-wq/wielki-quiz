/* ===== GRAFIKA 3D: tła wyrenderowane w Blenderze, ruch w tle, faktury planszy, pionki, kostka, puchar =====
   Pliki: aplikacja (file:) czyta paczkę grafika.js; w Claude są osobne pliki grafika/*.webp. Od 3.34.0 nie ma już rysowanych teł i plansz: dopóki plansza motywu się nie pobierze, widać planszę 3D z paczki (ZAPAS). */
(function () {
  if (typeof window.drawScene != "function") return;
  const LISTA = ["shire", "bree", "rivendell", "moria", "lorien", "emynmuil", "bagna", "ithilien", "mordor", "przystanie"],
    SW = {
      bree: [
        [69, 434, 12],
        [1191, 477, 12],
        [190, 557, 6]
      ],
      moria: [
        [54, 556, 20],
        [1217, 446, 16],
        [332, 571, 7],
        [793, 532, 7]
      ],
      przystanie: [
        [77, 428, 11],
        [232, 520, 5],
        [154, 508, 5]
      ]
    },
    BLEDNE = [
      [389, 695, 20],
      [617, 562, 12],
      [920, 580, 9],
      [1173, 655, 20],
      [996, 604, 24],
      [1280, 621, 13],
      [227, 631, 10],
      [720, 549, 6],
      [1176, 562, 6],
      [493, 741, 15],
      [1304, 679, 22],
      [1481, 666, 15],
      [536, 560, 20]
    ];
  const R = ["#f7b6d0", "#fde3ec", "#ffffff"],
    JL = ["#d9541a", "#e8a51c", "#b8431a", "#f0903a"];
  /* ruch w tle: [rodzaj, liczba, kolory] */
  const OGNG = { starylasnoc: 0.42, jezioro: 0.46, meteory: 0.66 }; /* jak wysoko mogą wzlecieć świetliki (ułamek wysokości ekranu; domyślnie .2) */
  const FXT = {
    wood: [["pyl", 18, ["#fff2d0"]]],
    felt: [["pyl", 14, ["#ffe9c0"]]],
    kosmos: [["gwiazdy", 22], ["meteor"]],
    kosmos2: [["gwiazdy", 18], ["meteor"]],
    biblioteka: [["pyl", 22, ["#ffdca0"]]],
    sylwester: [["zloto", 26, ["#ffe08a", "#ffffff", "#f0c05a"]]],
    plaza: [],
    wiosna: [["platki", 14, R]],
    lato: [["pyl", 22, ["#fff7d0"]]],
    jesien: [["liscie", 13, JL]],
    zima: [["snieg", 112]],
    swieta: [["pyl", 14, ["#ffd890"]]],
    wielkanoc: [["platki", 8, R]],
    nocne: [["gwiazdy", 24], ["meteor"]],
    las: [["ogniki", 22, ["#e2ff6a"]]],
    zorza: [["snieg", 28]],
    burza: [],
    pustynia: [["iskry", 7]],
    mars: [["wiatr", 18, ["#ffc8a0"]]],
    czarnadziura: [["gwiazdy", 16]],
    walentynki: [["platki", 12, ["#c2183c", "#e8486a", "#a80f28"]]],
    synthwave: [["gwiazdy", 16]],
    cyberpunk: [["deszcz", 60]],
    kupala: [
      ["ogniki", 20, ["#e2ff6a"]],
      ["iskry", 5]
    ],
    karnawal: [["konfetti", 24, ["#ff3a6a", "#ffc21e", "#22c8e8", "#58d050", "#ff7a1e", "#b060ff"]]],
    steampunk: [["pyl", 20, ["#ffcf90"]]],
    szachy: [["pyl", 16, ["#ffe9c8"]]],
    jarmark: [["snieg", 84]],
    mikolajki: [["snieg", 84]],
    gory: [["snieg", 34]],
    marzanna: [["platki", 6, ["#ffffff", "#eaf6d8"]]],
    zaduszki: [["liscie", 5, JL]],
    szaruga: [["deszcz", 64]],
    shire: [
      ["dym", 6],
      ["pyl", 16, ["#ffffff"]]
    ],
    rivendell: [["liscie", 9, JL]],
    bree: [
      ["dym", 2],
      ["deszcz", 34]
    ],
    lorien: [
      ["ogniki", 18, ["#c8ecff"]],
      ["liscie", 7, ["#f2c43a", "#e0a820"]]
    ],
    moria: [["iskry", 13]],
    mordor: [["iskry", 34]],
    rohan: [["pyl", 18, ["#fff4c8"]]],
    gondor: [["platki", 7, ["#ffffff", "#f0f0fa"]]],
    ithilien: [["pyl", 16, ["#ffffff"]]],
    isengard: [
      ["dym", 4],
      ["iskry", 26]
    ],
    helmowy: [["deszcz", 80]],
    puszcza: [["ogniki", 13, ["#7dffb0"]]],
    bagna: [["bledne"], ["ogniki", 6, ["#a8ffe0"]]],
    grabow: [
      ["pyl", 16, ["#ffffff"]],
      ["platki", 5, ["#e83a4a", "#f0566a", "#ffc933"]]
    ],
    halloween: [
      ["liscie", 6, JL],
      ["ogniki", 12, ["#ffb45a", "#c59bff"]]
    ],
    niepodleglosc: [
      ["liscie", 7, JL],
      ["iskry", 7]
    ],
    pociag: [
      ["dym", 1],
      ["pyl", 12, ["#ffe2b0"]]
    ],
    korytarz: [["pyl", 12, ["#ffe2b0"]]],
    starylasnoc: [["ogniki", 15, ["#d4ff8a", "#9affc4"]]],
    starylas: [
      ["liscie", 7, ["#d8b04a", "#a8a03c", "#c07a2a"]],
      ["pyl", 16, ["#fff0b8"]]
    ],
    jezioro: [["ogniki", 20, ["#d8ff7a"]]],
    meteory: [["ogniki", 16, ["#d8ff7a"]]],
    fantasy: [
      ["dym", 1],
      ["pyl", 16, ["#ffffff", "#fff2c8"]],
      ["platki", 4, ["#ffffff", "#fde3ec", "#ffe9a8"]]
    ],
    peron: [],
    wydmy: [],
    tundra: []
  };
  /* wiatr na samym obrazie: jak daleko (px) przesuwają się chmury; drzewa, trawa i woda biorą siłę z maski ruch-<motyw> */
  const CHMURY = {
    plaza: 26,
    wiosna: 22,
    lato: 16,
    marzanna: 22,
    jesien: 18,
    gory: 20,
    burza: 36,
    szaruga: 26,
    zaduszki: 24,
    mordor: 26,
    isengard: 26,
    helmowy: 28,
    shire: 24,
    rivendell: 14,
    rohan: 26,
    gondor: 16,
    ithilien: 20,
    przystanie: 14,
    emynmuil: 20,
    bagna: 26,
    bree: 14,
    cyberpunk: 14,
    grabow: 20,
    niepodleglosc: 16,
    fantasy: 22
  };
  let skala = { k: 1, x: 0, y: 0 };
  let _og = null;
  function ognik() {
    if (_og) return _og;
    const c = (_og = document.createElement("canvas"));
    c.width = c.height = 192;
    const x = c.getContext("2d"),
      g = x.createRadialGradient(96, 96, 0, 96, 96, 96);
    for (const [p, q] of [
      [0, "rgba(246,255,252,1)"],
      [0.085, "rgba(220,255,243,.97)"],
      [0.17, "rgba(150,255,214,.62)"],
      [0.32, "rgba(104,255,190,.28)"],
      [0.5, "rgba(80,240,170,.1)"],
      [1, "rgba(70,220,160,0)"]
    ])
      g.addColorStop(p, q);
    x.fillStyle = g;
    x.fillRect(0, 0, 192, 192);
    return c;
  }
  const PRZEPLYW = {
    starylas: 0.55,
    ithilien: 0.8,
    rivendell: 0.7,
    grabow: 0.8,
    mordor: 0.1,
    czarnadziura: 0.13,
    stacja: 0.045,
    kosmos: 0.05,
    kosmos2: 0.05,
    retro: 0.3
  }; /* tempo przepływu wody, lawy, dysku (obiegi na sekundę) */
  const SILAW = {
    jesien: 1.9,
    wiosna: 1.5,
    zaduszki: 1.5,
    plaza: 1.4,
    burza: 1.8,
    bagna: 1.1,
    starylas: 0.8,
    emynmuil: 0.8,
    shire: 1.1,
    halloween: 1.4,
    niepodleglosc: 1.7,
    fantasy: 1.1
  };
  const FALE = { burza: 1 }; /* rozkołys morza (0 = zwykła woda) */
  const DYM = {
    isengard: [
      [152, 488, 1.05, "#8d8296", 0.2],
      [663, 584, 0.9, "#8d8296", 0.2],
      [462, 556, 0.6, "#8d8296", 0.18],
      [1545, 552, 1, "#8d8296", 0.22]
    ],
    shire: [
      [69, 150],
      [290, 154, 0.8],
      [467, 142, 0.8],
      [628, 138, 0.8],
      [1072, 153, 0.8],
      [1306, 160]
    ],
    bree: [
      [1145, 148, 0.9, "#c8d4e4", 0.26],
      [628, 372, 0.8, "#c8d4e4", 0.22]
    ],
    fantasy: [[176, 199, 0.52, "#6b7484", 0.55]],
    pociag: [[1478, 522, 0.62, "#e6ecf6", 0.2]],
    peron: [
      [1097, 372, 0.62, "#c4d2e6", 0.3],
      [1273, 372, 0.62, "#c4d2e6", 0.3]
    ],
    tundra: [[1247, 400, 0.7, "#b8d0dc", 0.26]],
    wydmy: [[1238, 600, 0.62, "#8a8498", 0.22]]
  }; /* [x,y,wielkość,kolor,krycie]: kominy w Shire, nozdrza smoka */
  let RUCH = true;
  try {
    localStorage.removeItem("wrgfx");
    const rv = localStorage.getItem("wrruch");
    RUCH = window.LEKKO && !window.WYPRAWA ? rv === "1" : rv !== "0";
  } catch (e) {}
  document.documentElement.classList.toggle("ruchwl", RUCH);
  const CICHO = matchMedia("(prefers-reduced-motion:reduce)").matches;
  const el = document.createElement("div");
  el.id = "tlo";
  el.setAttribute("aria-hidden", "true");
  el.innerHTML = "<i></i><i></i><canvas></canvas>";
  const cv = document.createElement("canvas");
  cv.id = "tfx";
  cv.setAttribute("aria-hidden", "true");
  (window.KAM || document.body).prepend(el, cv);
  document.body.classList.add("tlo", "p3");
  /* ---- pliki ---- */
  const mam = {};
  let PK = null,
    seq = 0,
    teraz = "";
  function paczka() {
    return (
      PK ||
      (PK = new Promise((ok, no) => {
        const s = document.createElement("script");
        s.src = "grafika.js";
        s.onload = () => (window.WQG ? ok(window.WQG) : no("pusta paczka"));
        s.onerror = () => no("brak grafika.js");
        document.head.appendChild(s);
      }))
    );
  }
  function adres(n) {
    if (mam[n]) return Promise.resolve(mam[n]);
    if (!window.APKA) return Promise.resolve((mam[n] = "grafika/" + n + ".webp"));
    return paczka().then(g => {
      if (mam[n]) return mam[n];
      if (!g[n]) throw n;
      const b = atob(g[n]),
        u = new Uint8Array(b.length);
      for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
      delete g[n];
      return (mam[n] = URL.createObjectURL(new Blob([u], { type: "image/webp" })));
    });
  }
  const obrazek = n =>
      (PL[n] ? plik3(n) : adres(n)).then(
        u =>
          new Promise((ok, no) => {
            const i = new Image();
            i.onload = () => ok(i);
            i.onerror = () => no(n);
            i.src = u;
          })
      ),
    obraz = n => obrazek(n).then(i => i.src);
  if (window.WYPRAWA) window.OBRAZY = { adres, obrazek };
  function bez() {
    seq++;
    teraz = "";
    wiatrStop();
    el.querySelectorAll("i").forEach(i => i.classList.remove("on"));
    fxStop();
  }
  function ustaw() {
    const t = TBL;
    if (!LISTA.includes(t)) {
      bez();
      return;
    }
    if (teraz == t) return;
    const my = ++seq;
    wiatrStop();
    if (RUCH && !CICHO && DWA.includes(t) && !NOC[t] && !(lasNie && t == "starylasnoc"))
      plik3("noc-" + t)
        .then(() => {
          NOC[t] = 1;
          if (TBL == t && RUCH) {
            teraz = "";
            ustaw();
          }
        })
        .catch(() => {});
    obraz(nazT(t))
      .then(u => {
        if (my != seq) return;
        teraz = t;
        const a = el.children[0],
          b = el.children[1],
          n = a.classList.contains("on") ? b : a,
          s = n == a ? b : a;
        n.style.backgroundImage = `url("${u}")`;
        n.classList.add("on");
        s.classList.remove("on");
        fxStart(t);
        wiatrStart(t, my);
      })
      .catch(() => {
        if (my == seq) bez();
      });
  }
  /* ---- plansza 3D: pliki plansze/*.webp (aplikacja pobiera je z GitHuba przy pierwszym użyciu i trzyma na dysku; do tego czasu widać planszę z paczki grafika.js) ---- */
  const PL = {
      "zyc-bree": ["zyc-bree.webp"],
      "zyc-ithilien": ["zyc-ithilien.webp"],
      "zyc-lorien": ["zyc-lorien.webp"],
      "zyc-mordor": ["zyc-mordor.webp"],
      "zyc-moria": ["zyc-moria.webp"],
      "zyc-przystanie": ["zyc-przystanie.webp"],
      "zyc-rivendell": ["zyc-rivendell.webp"],
      "zyc-shire": ["zyc-shire.webp"]
    },
    ZAPAS = [],
    NEON = ["night", "synthwave", "arcade", "cyberpunk"],
    PLBAZA = window.APKA ? window.PLBAZA || "https://raw.githubusercontent.com/jakubnawrot94-wq/wielki-quiz/main/game/plansze/" : "grafika/";
  window.MEDALE = !!PL["pola-emalia"]; // Wyprawa korzysta z tego samego modułu bez planszy 3D
  let gdb = null;
  const gbaza = () =>
    gdb ||
    (gdb = new Promise(ok => {
      try {
        const r = indexedDB.open("wqgrafika", 1);
        r.onupgradeneeded = () => r.result.createObjectStore("p");
        r.onsuccess = () => ok(r.result);
        r.onerror = r.onblocked = () => ok(null);
      } catch (e) {
        ok(null);
      }
    }));
  const gtx = (tr, f) =>
    gbaza().then(d =>
      d
        ? new Promise(ok => {
            try {
              const r = f(d.transaction("p", tr).objectStore("p"));
              r.onsuccess = () => ok(r.result);
              r.onerror = () => ok(null);
            } catch (e) {
              ok(null);
            }
          })
        : null
    );
  const pla = {};
  function plik3(n) {
    if (pla[n]) return pla[n];
    const f = PL[n] && PL[n][0];
    if (!f) return Promise.reject(n);
    return (pla[n] = (async () => {
      if (!window.APKA) return PLBAZA + f;
      if (ZAPAS.includes(n)) return adres(n);
      let b = await gtx("readonly", s => s.get(f));
      if (!b) {
        const c = new AbortController(),
          t = setTimeout(() => c.abort(), 30000);
        try {
          const r = await fetch(PLBAZA + f, { signal: c.signal });
          if (!r.ok) throw r.status;
          b = await r.arrayBuffer();
          if (b.byteLength < 500) throw "pusty";
          gtx("readwrite", s => s.put(b, f));
        } finally {
          clearTimeout(t);
        }
      }
      return URL.createObjectURL(new Blob([b], { type: "image/webp" }));
    })().catch(e => {
      delete pla[n];
      throw e;
    }));
  }
  const im3 = n =>
    plik3(n).then(async u => {
      const i = new Image();
      i.src = u;
      await i.decode();
      return i;
    });
  const stg = document.getElementById("stage"),
    p3 = document.createElement("div");
  p3.id = "p3";
  p3.setAttribute("aria-hidden", "true");
  p3.innerHTML = window.LEKKO ? '<img class="p3a" alt="">' : '<img class="p3a" alt=""><i></i><img class="p3b" alt=""><img class="p3c" alt="">';
  if (stg) stg.insertBefore(p3, stg.firstChild);
  let nr3 = 0,
    mam3 = "",
    proba3 = 0,
    lek3 = "",
    jest3 = "";
  /* wstawia planszę n (z polami i kołem); „ważne” pyta przed samą podmianą, czy nikt w tym czasie nie zmienił motywu */
  async function pokaz3(n, pola, wazne) {
    const [a, b, c] = await Promise.all([im3(n), im3(pola), im3("kolo")]);
    if (!wazne()) return;
    const I = p3.querySelectorAll("img");
    if (window.LEKKO) {
      const w = Math.min(1400, Math.round(innerWidth * Math.min(3, devicePixelRatio) * 1.12)),
        q = document.createElement("canvas");
      q.width = q.height = w;
      const x = q.getContext("2d");
      x.imageSmoothingQuality = "high";
      x.drawImage(a, 0, 0, w, w);
      x.drawImage(b, 0, 0, w, w);
      const k = w * 0.10508;
      x.drawImage(c, (w - k) / 2, (w - k) / 2, k, k);
      const bl = await new Promise(ok => q.toBlob(ok, "image/webp", 0.92));
      q.width = 0;
      if (!wazne() || !bl) return;
      const u = URL.createObjectURL(bl);
      I[0].src = u;
      await I[0].decode();
      if (lek3) URL.revokeObjectURL(lek3);
      lek3 = u;
    } else {
      I[0].src = a.src;
      I[1].src = b.src;
      I[2].src = c.src;
      await Promise.all([...I].map(i => i.decode()));
    }
    if (!wazne()) return;
    jest3 = n;
    p3.style.setProperty("--bok", PL[n][1]);
    p3.style.setProperty("--rog", PL[n][2] + "%");
  }
  function plansza3() {
    const t = TBL,
      n = PL["plansza-" + t] ? "plansza-" + t : "plansza-wood";
    if (!stg || !PL[n] || mam3 == t) return;
    const my = ++nr3,
      pola = NEON.includes(t) ? "pola-neon" : "pola-emalia";
    let mam = false;
    mam3 = t;
    const zapas = () => {
        if (my == nr3 && !mam && jest3 != "plansza-wood") pokaz3("plansza-wood", pola, () => my == nr3 && !mam).catch(() => {});
      },
      zw = setTimeout(zapas, 900);
    im3(n)
      .then(() => {
        mam = true;
        clearTimeout(zw);
        return pokaz3(n, pola, () => my == nr3);
      })
      .then(() => {
        if (my == nr3) proba3 = 0;
      })
      .catch(() => {
        mam = false;
        clearTimeout(zw);
        if (my != nr3) return;
        zapas();
        mam3 = "";
        if (++proba3 < 4)
          setTimeout(() => {
            if (TBL == t) plansza3();
          }, proba3 * 8000);
      });
  }
  addEventListener("online", () => {
    if (!mam3) {
      proba3 = 0;
      plansza3();
    }
  });
  /* ---- pionek 3D: puste przegródki i trójkąciki, złożone raz na każdy układ ---- */
  const pio = {},
    POB = {};
  let pioOK = false;
  for (const [k, u] of [
    ["pelny", ""],
    ["pusty", ""]
  ]) {
    const i = new Image();
    i.onload = () => {
      POB[k] = i;
      if (POB.pelny && POB.pusty) {
        pioOK = true;
        try {
          if (G) {
            board(G.R || null);
            pls();
          }
        } catch (e) {}
      }
    };
    i.src = u;
  }
  function pionek3(w, c) {
    if (!pioOK) return "";
    const key = w + c;
    if (pio[key]) return pio[key];
    const S = 160,
      mk = () => {
        const q = document.createElement("canvas");
        q.width = q.height = S;
        return q;
      },
      o = mk(),
      x = o.getContext("2d"),
      m = S / 2;
    const war = (kol, im) => {
      const q = mk(),
        y = q.getContext("2d");
      y.fillStyle = kol;
      y.beginPath();
      y.arc(m, m, m - 1, 0, 7);
      y.fill();
      y.globalCompositeOperation = "hard-light";
      y.drawImage(im, 0, 0, S, S);
      y.globalCompositeOperation = "destination-in";
      y.drawImage(im, 0, 0, S, S);
      return q;
    };
    x.drawImage(war(c, POB.pusty), 0, 0);
    for (let k = 0; k < 6; k++)
      if ((w >> k) & 1) {
        const a = ((k * 60 - 90) * Math.PI) / 180;
        x.save();
        x.beginPath();
        x.moveTo(m, m);
        x.arc(m, m, m * 0.815, a, a + Math.PI / 3);
        x.closePath();
        x.clip();
        x.drawImage(war(CATS[k][1], POB.pelny), 0, 0);
        x.restore();
      }
    return (pio[key] = o.toDataURL("image/png"));
  }
  const pio3 = () => pioOK;
  if (typeof board == "function") {
    const _b = board;
    board = function () {
      const r = _b.apply(this, arguments);
      if (G && G.p && pio3())
        G.p.forEach((p, i) => {
          const e = document.getElementById("pw" + i),
            u = e && pionek3(p.w, p.c);
          if (u) e.firstChild.style.background = `url(${u}) center/100% 100% no-repeat`;
        });
      return r;
    };
  }
  document.querySelectorAll("#leg .lg>svg").forEach((v, i) => {
    v.outerHTML = CIC(i, 30);
  });
  /* ---- ruch w tle (płótno pod planszą) ---- */
  let X = cv.getContext("2d"),
    W = 0,
    H = 0,
    Q = 1,
    P = [],
    bld = [],
    dym = [],
    raf = 0,
    ost = 0,
    FT = "",
    swt = [],
    met = null,
    nmet = 0,
    sprite = {};
  const los = (a, b) => a + Math.random() * (b - a),
    wyb = a => a[(Math.random() * a.length) | 0];
  function rozm() {
    const sw = window.KADR ? KADR[0] : innerWidth,
      sh = window.KADR ? KADR[1] : innerHeight,
      s = Math.min(1, 1400 / sw) * (window.LEKKO ? 0.8 : 1);
    W = cv.width = Math.max(1, (sw * s) | 0);
    H = cv.height = Math.max(1, (sh * s) | 0);
    Q = (W / 1400) * 1.0 || 1;
    Q = Math.max(0.55, Q);
    const k = Math.max(W / 1600, H / 900);
    swt = (SW[FT] || []).map(([x, y, r]) => ({
      x: (W - 1600 * k) / 2 + x * k,
      y: (H - 900 * k) * 0.42 + y * k,
      r: r * k * 3.2,
      f: los(0, 9),
      s: los(1.3, 2.6)
    }));
    skala = { k, x: (W - 1600 * k) / 2, y: (H - 900 * k) * 0.42 };
    const mx = x => (W - 1600 * k) / 2 + x * k,
      my = y => (H - 900 * k) * 0.42 + y * k;
    bld = FT == "bagna" ? BLEDNE.map(([x, y, r], i) => ({ x: mx(x), y: my(y), r: r * k, f: i * 2.399, s: 0.8 + ((i * 37) % 10) / 22 })) : [];
    dym = (DYM[FT] || []).flatMap(([x, y, q = 1, c = "#f4f6f8", a = 0.2], n) =>
      [0, 1, 2, 3, 4].map(i => ({ x: mx(x), y: my(y), k: k * q, c, a, f: i / 5 + n * 0.13 }))
    );
  }
  function plama(c) {
    if (sprite[c]) return sprite[c];
    const o = document.createElement("canvas");
    o.width = o.height = 64;
    const g = o.getContext("2d"),
      d = g.createRadialGradient(32, 32, 0, 32, 32, 32);
    d.addColorStop(0, c);
    d.addColorStop(0.25, c + "aa");
    d.addColorStop(1, c + "00");
    g.fillStyle = d;
    g.fillRect(0, 0, 64, 64);
    return (sprite[c] = o);
  }
  function nowa(k, c, start) {
    const p = { k, c: c ? wyb(c) : "#ffffff", x: los(0, W), y: start ? los(0, H) : -12, f: los(0, 6.3), s: los(0.6, 1.4) };
    if (k == "snieg") {
      p.r = los(0.8, 2.7) * Q;
      p.v = (5 + p.r * 6.5) * Q;
    } else if (k == "deszcz") {
      p.v = los(330, 470) * Q;
      p.l = los(8, 15) * Q;
      if (!start) p.y = -30;
    } else if (k == "iskry") {
      p.r = los(1.2, 2.8) * Q;
      p.v = los(8, 24) * Q;
      p.c = wyb(["#ff7a20", "#ffb040", "#ff5a14"]);
      if (!start) p.y = H + 8;
      p.z = los(0.4, 1);
    } else if (k == "ogniki") {
      p.r = los(5, 11) * Q;
      p.g = (OGNG[TBL] || 0.2) * H;
      p.y = los(p.g, H);
      p.vx = los(-3, 3) * Q;
      p.vy = los(-2, 2) * Q;
    } else if (k == "platki" || k == "liscie" || k == "konfetti" || k == "zloto") {
      p.r = (k == "liscie" ? los(5, 9) : k == "platki" ? los(3.4, 6) : los(2, 4.2)) * Q;
      p.v = los(7, 17) * Q;
      p.w = los(-0.45, 0.45);
    } else if (k == "pyl") {
      p.r = los(0.7, 1.8) * Q;
      p.vx = los(-2.2, 2.2) * Q;
      p.vy = los(-2.4, 1.2) * Q;
      p.y = los(0, H);
    } else if (k == "wiatr") {
      p.r = los(0.8, 1.8) * Q;
      p.v = los(16, 46) * Q;
      p.y = los(H * 0.15, H);
      if (!start) p.x = -20;
    } else if (k == "gwiazdy") {
      p.y = los(0, H * 0.15);
      p.r = los(0.7, 1.7) * Q;
    }
    return p;
  }
  /* ===== ŻYCIE W TLE (3.29.0): fajerwerki, ptaki, motyle, latarnia, zębatki, błyski…  Wszystko ma być delikatne i powolne.
    Współrzędne jak w obrazku tła: 1600×900. Źródło: grafika/zycie.js, maski światła i przepływu: grafika/zycie.py ===== */
  const DWA = []; // motywy z osobnym tłem „noc-” (bez elementów, które gra rusza sama)
  const NOC = {},
    nazT = t => (RUCH && !CICHO && NOC[t] ? "noc-" + t : "tlo-" + t);
  const TAU = 6.2832,
    zakl = (a, b, x) => Math.max(0, Math.min(1, (x - a) / (b - a))),
    gl3 = (a, b, x) => {
      x = zakl(a, b, x);
      return x * x * (3 - 2 * x);
    };
  /* czy w tym miejscu widać tło (nie zasłania go plansza, panel ani okno) */
  function wolny(x, y) {
    const q = (window.KADR ? KADR[0] : innerWidth) / W,
      o = window.KADR ? cv.getBoundingClientRect() : { left: 0, top: 0 },
      e = document.elementFromPoint((x * skala.k + skala.x) * q + o.left, (y * skala.k + skala.y) * q + o.top);
    return !!e && !e.closest("#p3,.bdbg,#stage svg,.fill>*,.tools,#setup,#startrow,#prefs,#hero,.ov,.modal,dialog,#qov,#chp,.logo,button");
  }
  function miejsce(x0, x1, y0, y1, r = 0) {
    let p = null,
      b = -1;
    for (let i = 0; i < 14; i++) {
      const q = [los(x0, x1), los(y0, y1)];
      let w = wolny(q[0], q[1]) ? 2 : 0;
      if (w && r)
        for (const [a, c] of [
          [-r, 0],
          [r, 0],
          [0, r],
          [0, -r]
        ])
          if (q[1] + c < 2 || wolny(q[0] + a, q[1] + c)) w++;
      if (w > b) {
        b = w;
        p = q;
      }
      if (b >= (r ? 6 : 2)) break;
    }
    return p;
  }
  const gwz = {};
  function gwiazdka(c) {
    if (gwz[c]) return gwz[c];
    const o = document.createElement("canvas");
    o.width = o.height = 96;
    const g = o.getContext("2d");
    g.globalCompositeOperation = "lighter";
    const d = g.createRadialGradient(48, 48, 0, 48, 48, 20);
    d.addColorStop(0, "#fff");
    d.addColorStop(0.3, c + "88");
    d.addColorStop(1, c + "00");
    g.fillStyle = d;
    g.fillRect(0, 0, 96, 96);
    for (const r of [0, 1]) {
      g.save();
      g.translate(48, 48);
      g.rotate((r * TAU) / 4);
      const l = g.createLinearGradient(-46, 0, 46, 0);
      l.addColorStop(0, c + "00");
      l.addColorStop(0.5, "#ffffff");
      l.addColorStop(1, c + "00");
      g.fillStyle = l;
      g.beginPath();
      g.moveTo(-46, 0);
      g.quadraticCurveTo(0, -2.6, 46, 0);
      g.quadraticCurveTo(0, 2.6, -46, 0);
      g.fill();
      g.restore();
    }
    return (gwz[c] = o);
  }
  const swiatlo = (c, x, y, rx, ry, a) => {
    if (a <= 0.004) return;
    X.globalAlpha = Math.min(1, a);
    X.drawImage(plama(c), x - rx, y - ry, 2 * rx, 2 * ry);
  };
  const PERON = {}; // „Stacyjka w lesie”: arkusz pociągu, wymiary, ruch i gwiazdy (wbudowane/kraj-peron.json)
  const WYDMY = {},
    TUNDRA = {}; // „Pustka pod gwiazdami” i „Zimna pustka”: karawana, gwiazdy, układ nieba (wbudowane/kraj-wydmy.json, niebo-tundra.json; składa je grafika/pustka/dane.py)
  const BU = { bl: 0, x: 800 }; // „Burza”: siła błysku w tej chwili (0–1) i miejsce uderzenia – korzysta z tego też plansza i deszcz
  const AKTY = {
    /* sztuczne ognie: chryzantema, wierzba i pierścień; wznoszą się nad miastem, rozkwitają i gasną */
    fajerwerki(x0, x1, y0, y1, co = [1.5, 3.2]) {
      const F = [],
        K = [
          ["#ffb93a", "#fff0c4"],
          ["#ff4f86", "#ffe2ec"],
          ["#4fa8ff", "#e4f4ff"],
          ["#5cf08c", "#eaffe6"],
          ["#a874ff", "#f0e6ff"],
          ["#ff8a3c", "#fff0d8"],
          ["#5de8e0", "#ecffff"]
        ];
      let n = 0.4,
        ost = -1;
      return (s, dt) => {
        n -= dt;
        if (n < 0 && F.length < 4) {
          n = los(co[0], co[1]);
          const [x, y] = miejsce(x0, x1, y0, y1, 52);
          let k;
          do {
            k = (Math.random() * K.length) | 0;
          } while (k == ost);
          ost = k;
          const r = Math.random(),
            typ = r < 0.62 ? 0 : r < 0.84 ? 1 : 2,
            R = los(46, document.body.classList.contains("ingame") ? 74 : 96) * (typ == 1 ? 0.9 : 1),
            N = typ == 2 ? 34 : (58 + R * 0.3) | 0,
            I = [];
          for (let i = 0; i < N; i++) {
            const a = i * 2.39996 + los(-0.1, 0.1),
              z = typ == 2 ? 1 : Math.sqrt(1 - Math.pow(1 - (2 * (i + 0.5)) / N, 2)),
              q = typ == 2 ? 1 : los(0.84, 1.05);
            I.push([Math.cos(a) * z * q, (typ == 2 ? Math.sin(a) * 0.42 : Math.sin(a) * z) * q, los(0, TAU)]);
          }
          F.push({ x, y, R, typ, I, c: typ == 1 ? ["#ffc65a", "#fff2cc"] : K[k], t: -los(0.9, 1.25), x1: x + los(-26, 26) });
        }
        X.globalCompositeOperation = "lighter";
        X.lineCap = "round";
        for (let i = F.length; i--;) {
          const f = F[i];
          f.t += dt;
          const t = f.t;
          if (t < 0) {
            const u = t + 1.1,
              h = Math.max(0, -t),
              g = h * h * 190,
              yy = f.y + g,
              xx = f.x + (f.x1 - f.x) * h;
            if (yy < 345) {
              const L = X.createLinearGradient(xx, yy, xx + (f.x1 - f.x) * 0.12, yy + 34 + h * 50);
              L.addColorStop(0, "rgba(255,232,180,.75)");
              L.addColorStop(1, "rgba(255,190,110,0)");
              X.globalAlpha = 0.8;
              X.strokeStyle = L;
              X.lineWidth = 1.7;
              X.beginPath();
              X.moveTo(xx, yy);
              X.lineTo(xx + (f.x1 - f.x) * 0.12, yy + 34 + h * 50);
              X.stroke();
              swiatlo("#ffe6b0", xx, yy, 6, 6, 0.8);
            }
            continue;
          }
          const zy = f.typ == 1 ? 3.4 : 2.7;
          if (t > zy) {
            F.splice(i, 1);
            continue;
          }
          const ga = t < 0.12 ? t / 0.12 : 1 - gl3(zy * 0.42, zy, t),
            e = u => 1 - Math.exp(-Math.max(0, u) * (f.typ == 1 ? 1.7 : 2.3)),
            G = f.typ == 1 ? 21 : 11,
            b = Math.max(0, t - (f.typ == 1 ? 0.62 : 0.3)),
            e0 = e(b),
            e1 = e(t),
            y0 = G * b * b,
            y1 = G * t * t;
          swiatlo(f.c[0], f.x, f.y + y1 * 0.5, f.R * 2.5, f.R * 2.1, 0.34 * ga * Math.exp(-t * 0.55));
          if (t < 0.35) swiatlo("#ffffff", f.x, f.y, f.R * 0.5 * (1 - t), f.R * 0.5 * (1 - t), (1 - t / 0.35) * 0.9);
          X.beginPath();
          for (const p of f.I) {
            X.moveTo(f.x + p[0] * f.R * e0, f.y + p[1] * f.R * e0 + y0);
            X.lineTo(f.x + p[0] * f.R * e1, f.y + p[1] * f.R * e1 + y1);
          }
          X.strokeStyle = f.c[0];
          X.globalAlpha = 0.2 * ga;
          X.lineWidth = 5;
          X.stroke();
          X.globalAlpha = 0.74 * ga;
          X.lineWidth = 1.5;
          X.stroke();
          X.globalAlpha = 0.95 * ga;
          X.fillStyle = f.c[1];
          X.beginPath();
          for (const p of f.I) {
            if (t > 1 && Math.sin(s * 13 + p[2] * 9) < -0.1) continue;
            const x = f.x + p[0] * f.R * e1,
              y = f.y + p[1] * f.R * e1 + y1,
              r = 1.55 * (1 - (0.35 * t) / zy);
            X.moveTo(x + r, y);
            X.arc(x, y, r, 0, 7);
          }
          X.fill();
        }
        X.globalCompositeOperation = "source-over";
      };
    },
    /* ptaki w oddali: przelatują co jakiś czas; g=1 szybują (orły, bociany) */
    ptaki(o) {
      const { n = 5, y = [40, 150], r = [5, 8], kol = "#2a3040", v = 30, co = [14, 34], g = 0, a = 0.75 } = o;
      let S = null,
        cz = los(2, 7);
      return (s, dt) => {
        if (!S) {
          cz -= dt;
          if (cz > 0) return;
          const L = Math.random() < 0.5 ? 1 : -1,
            yy = los(y[0], y[1]);
          S = {
            x: L > 0 ? -90 : 1690,
            y: yy,
            L,
            vy: los(-3, 1.2),
            B: Array.from({ length: Math.max(1, Math.round(n * los(0.6, 1.15))) }, (_, i) => ({
              x: -L * (i % 2 ? i : i + 1) * los(10, 17) * (r[1] / 7),
              y: (i % 2 ? 1 : -1) * i * los(3, 6.5) * (r[1] / 7),
              r: los(r[0], r[1]),
              f: los(0, TAU),
              w: los(0.88, 1.14)
            }))
          };
        }
        S.x += S.L * v * dt;
        S.y += S.vy * dt;
        X.strokeStyle = X.fillStyle = kol;
        X.lineCap = "round";
        X.lineJoin = "round";
        X.globalAlpha = a;
        for (const b of S.B) {
          const x = S.x + b.x + Math.sin(s * 0.3 + b.f) * 4,
            y = S.y + b.y + Math.sin(s * 0.45 * b.w + b.f) * 3.5,
            szyb = g ? gl3(0.35, 0.8, Math.sin(s * 0.33 * b.w + b.f * 2)) : 1,
            w = g ? 0.34 + szyb * 0.55 * Math.sin(s * 5 * b.w + b.f) : 0.22 + 0.72 * Math.sin(s * (7.4 - b.r * 0.28) * b.w + b.f),
            R = b.r;
          X.lineWidth = Math.max(0.9, R * 0.17);
          X.beginPath();
          X.moveTo(x - R * 1.5, y - R * 0.62 * w);
          X.quadraticCurveTo(x - R * 0.72, y - R * (0.52 * w + 0.24), x, y);
          X.quadraticCurveTo(x + R * 0.72, y - R * (0.52 * w + 0.24), x + R * 1.5, y - R * 0.62 * w);
          X.stroke();
          X.beginPath();
          X.ellipse(x + S.L * R * 0.12, y + R * 0.05, R * 0.38, R * 0.13, 0, 0, 7);
          X.fill();
        }
        if (S.x < -220 || S.x > 1820) {
          S = null;
          cz = los(co[0], co[1]);
        }
      };
    },
    /* nietoperze: krążą i trzepoczą */
    nietoperze(n, y, r, kol = "#1a0f22") {
      const B = Array.from({ length: n }, (_, i) => ({
        f: los(0, TAU),
        g: los(0, TAU),
        v: los(0.05, 0.09) * (i % 2 ? 1 : -1),
        r: los(r[0], r[1]),
        x: los(150, 1450),
        y: los(y[0], y[1])
      }));
      return s => {
        X.fillStyle = kol;
        X.globalAlpha = 0.9;
        for (const b of B) {
          const x = b.x + Math.sin(s * b.v * 2.1 + b.f) * 330 + Math.sin(s * 0.5 + b.g) * 26,
            y = b.y + Math.sin(s * b.v * 3.3 + b.g) * 46 + Math.sin(s * 1.1 + b.f) * 9,
            w = Math.sin(s * 8.5 + b.f),
            R = b.r;
          X.save();
          X.translate(x, y);
          X.rotate(Math.sin(s * 0.4 + b.f) * 0.22);
          X.beginPath();
          X.moveTo(0, -R * 0.18);
          X.lineTo(-R * 0.1, -R * 0.36);
          X.lineTo(-R * 0.16, -R * 0.1);
          for (const q of [-1, 1]) {
            const T = -R * (0.1 + 0.5 * w);
            if (q < 0) {
              X.quadraticCurveTo(-R * 0.62, -R * 0.3 + T * 0.5, -R * 1.35, T);
              X.quadraticCurveTo(-R * 1.02, T * 0.55 + R * 0.1, -R * 0.88, T * 0.4 + R * 0.3);
              X.quadraticCurveTo(-R * 0.66, T * 0.2 + R * 0.12, -R * 0.45, R * 0.32);
              X.quadraticCurveTo(-R * 0.25, R * 0.16, 0, R * 0.42);
            } else {
              X.quadraticCurveTo(R * 0.25, R * 0.16, R * 0.45, R * 0.32);
              X.quadraticCurveTo(R * 0.66, T * 0.2 + R * 0.12, R * 0.88, T * 0.4 + R * 0.3);
              X.quadraticCurveTo(R * 1.02, T * 0.55 + R * 0.1, R * 1.35, T);
              X.quadraticCurveTo(R * 0.62, -R * 0.3 + T * 0.5, R * 0.16, -R * 0.1);
            }
          }
          X.lineTo(R * 0.1, -R * 0.36);
          X.closePath();
          X.fill();
          X.restore();
        }
      };
    },
    /* motyle: przelatują z miejsca na miejsce i przysiadają */
    motyle(n, x, y, K) {
      const M = [];
      return (s, dt) => {
        while (M.length < n) {
          const [a, b] = miejsce(x[0], x[1], y[0], y[1]);
          M.push({ x: a, y: b, cx: a, cy: b, f: los(0, TAU), c: K[M.length % K.length], cz: los(2, 9), r: los(6.5, 9.5), k: 0 });
        }
        for (const m of M) {
          m.cz -= dt;
          if (m.cz < 0) {
            m.cz = los(9, 20);
            [m.cx, m.cy] = miejsce(x[0], x[1], y[0], y[1]);
          }
          const dx = m.cx - m.x,
            dy = m.cy - m.y,
            d = Math.hypot(dx, dy),
            v = Math.min(34, d * 0.55);
          if (d > 1) {
            m.x += (dx / d) * v * dt;
            m.y += (dy / d) * v * dt;
          }
          const lot = gl3(6, 40, d);
          m.k += ((dx > 0 ? 0.35 : -0.35) * lot - m.k) * dt * 1.5;
          const px = m.x + Math.sin(s * 0.9 + m.f) * 9 * lot,
            py = m.y + (Math.sin(s * 1.7 + m.f) * 8 + Math.sin(s * 3.1 + m.f * 2) * 3) * lot,
            skr = lot > 0.2 ? 0.28 + 0.72 * Math.abs(Math.cos(s * 5.4 + m.f)) : 0.5 + 0.5 * Math.abs(Math.cos(s * 0.8 + m.f)),
            R = m.r;
          X.save();
          X.translate(px, py);
          X.rotate(m.k);
          X.globalAlpha = 0.94;
          for (const q of [-1, 1]) {
            X.save();
            X.scale(q * skr, 1);
            X.fillStyle = m.c[0];
            X.beginPath();
            X.ellipse(R * 0.62, -R * 0.34, R * 0.66, R * 0.5, -0.62, 0, 7);
            X.fill();
            X.fillStyle = m.c[1];
            X.beginPath();
            X.ellipse(R * 0.46, R * 0.42, R * 0.42, R * 0.36, 0.6, 0, 7);
            X.fill();
            X.fillStyle = "rgba(255,255,255,.55)";
            X.beginPath();
            X.arc(R * 0.82, -R * 0.48, R * 0.13, 0, 7);
            X.fill();
            X.restore();
          }
          X.fillStyle = "#2a1c14";
          X.beginPath();
          X.ellipse(0, 0, R * 0.1, R * 0.52, 0, 0, 7);
          X.fill();
          X.restore();
        }
      };
    },
    /* latarnia morska: obracający się snop światła */
    latarnia(x, y, L = 1150) {
      return s => {
        const A = s * 0.42;
        X.globalCompositeOperation = "lighter";
        for (const o of [0, Math.PI]) {
          const c = Math.cos(A + o),
            z = Math.sin(A + o),
            ex = x + c * L,
            ey = y + z * 95 + 10,
            w = 26 + 46 * (1 + z) * (0.4 + 0.6 * Math.abs(c)),
            a = 0.05 + 0.23 * Math.abs(c);
          const g = X.createLinearGradient(x, y, ex, ey);
          g.addColorStop(0, `rgba(255,244,214,${a})`);
          g.addColorStop(0.45, `rgba(255,240,205,${a * 0.42})`);
          g.addColorStop(1, "rgba(255,240,205,0)");
          X.fillStyle = g;
          X.globalAlpha = 1;
          const nx = -(ey - y),
            ny = ex - x,
            d = Math.hypot(nx, ny) || 1;
          for (const q of [1, 0.55]) {
            X.beginPath();
            X.moveTo(x + (nx / d) * 5 * q, y + (ny / d) * 5 * q);
            X.lineTo(ex + (nx / d) * w * q, ey + (ny / d) * w * q);
            X.lineTo(ex - (nx / d) * w * q, ey - (ny / d) * w * q);
            X.lineTo(x - (nx / d) * 5 * q, y - (ny / d) * 5 * q);
            X.fill();
          }
          if (z > 0) swiatlo("#fff2cc", x, y, 90 + 120 * Math.pow(z, 6), 70 + 80 * Math.pow(z, 6), 0.1 + 0.42 * Math.pow(z, 6));
        }
        X.globalCompositeOperation = "source-over";
      };
    },
    /* kołyszące się reflektory: [x,y,kąt,wychylenie,długość,szerokość,kolor,moc] */
    reflektory(...L) {
      return s => {
        X.globalCompositeOperation = "lighter";
        L.forEach(([x, y, k, d, l, w, c, m = 0.16], i) => {
          const a = k + d * Math.sin(s * 0.31 + i * 1.9),
            ex = x + Math.sin(a) * l,
            ey = y + Math.cos(a) * l,
            g = X.createLinearGradient(x, y, ex, ey),
            mo = m * (0.8 + 0.2 * Math.sin(s * 0.5 + i));
          g.addColorStop(0, c + "ff");
          g.addColorStop(0.5, c + "66");
          g.addColorStop(1, c + "00");
          X.fillStyle = g;
          for (const q of [1, 0.6]) {
            X.globalAlpha = mo * 0.6;
            X.beginPath();
            X.moveTo(x - 3, y);
            X.lineTo(ex - Math.cos(a) * w * q, ey + Math.sin(a) * w * q);
            X.lineTo(ex + Math.cos(a) * w * q, ey - Math.sin(a) * w * q);
            X.lineTo(x + 3, y);
            X.fill();
          }
        });
        X.globalCompositeOperation = "source-over";
      };
    },
    /* zajączki z kuli lustrzanej */
    dysko(n, y0, y1, K) {
      return s => {
        X.globalCompositeOperation = "lighter";
        for (let i = 0; i < n; i++) {
          const u = (i * 0.61803 + s * 0.0105) % 1,
            q = (i * 0.7548) % 1,
            x = -60 + 1720 * u,
            y = y0 + (y1 - y0) * q + Math.sin(u * TAU + i) * 16,
            r = 8 + 9 * ((i * 0.37) % 1);
          swiatlo(K[i % K.length], x, y, r * 1.5, r, 0.34 * Math.sin(Math.PI * u) * (0.6 + 0.4 * Math.sin(s * 0.8 + i)));
        }
        X.globalCompositeOperation = "source-over";
      };
    },
    /* pojedyncze błyski na podanych punktach [x,y] albo w prostokątach [x0,y0,x1,y1] */
    blask(P, c = "#ffffff", co = [0.8, 2.6], r = 17) {
      const B = [];
      let n = 0.5;
      return (s, dt) => {
        n -= dt;
        if (n < 0) {
          n = los(co[0], co[1]);
          const p = wyb(P);
          B.push({
            x: p.length > 2 ? los(p[0], p[2]) : p[0],
            y: p.length > 2 ? los(p[1], p[3]) : p[1],
            t: 0,
            r: r * los(0.6, 1.1),
            k: los(-0.25, 0.25)
          });
        }
        X.globalCompositeOperation = "lighter";
        for (let i = B.length; i--;) {
          const b = B[i];
          b.t += dt / 1.35;
          if (b.t > 1) {
            B.splice(i, 1);
            continue;
          }
          const q = Math.sin(Math.PI * b.t),
            R = b.r * (0.45 + 0.55 * q);
          X.save();
          X.translate(b.x, b.y);
          X.rotate(b.k + b.t * 0.35);
          X.globalAlpha = q * 0.92;
          X.drawImage(gwiazdka(c), -R, -R, 2 * R, 2 * R);
          X.restore();
        }
        X.globalCompositeOperation = "source-over";
      };
    },
    /* bąbelki: [x,y dołu,y góry,szerokość,liczba,kolor,promień] */
    bable(...L) {
      return s => {
        L.forEach(([x, y0, y1, w, n, c, r = 1.6], j) => {
          X.fillStyle = c;
          for (let i = 0; i < n; i++) {
            const u = (s * (0.16 + 0.05 * ((i * 0.37) % 1)) + i * 0.618) % 1;
            X.globalAlpha = 0.75 * Math.sin(Math.PI * Math.min(1, u * 1.05));
            X.beginPath();
            X.arc(
              x + (((i * 0.713 + j * 0.3) % 1) - 0.5) * w + Math.sin(s * 1.4 + i * 2) * 1.2,
              y0 + (y1 - y0) * u,
              r * (0.6 + 0.6 * ((i * 0.51) % 1)) * (0.6 + 0.5 * u),
              0,
              7
            );
            X.fill();
          }
        });
      };
    },
    /* światła pojazdów na torach: [x0,y0,x1,y1,czas,wielkość,kolor] */
    pojazdy(...L) {
      return s => {
        X.globalCompositeOperation = "lighter";
        L.forEach(([x0, y0, x1, y1, T, r, c], i) => {
          const u = (s / T + i * 0.37) % 1.25;
          if (u > 1) return;
          const x = x0 + (x1 - x0) * u,
            y = y0 + (y1 - y0) * u + Math.sin(s * 0.5 + i) * 2,
            a = gl3(0, 0.08, u) * (1 - gl3(0.92, 1, u)),
            d = Math.hypot(x1 - x0, y1 - y0),
            ux = (x1 - x0) / d,
            uy = (y1 - y0) / d,
            g = X.createLinearGradient(x - ux * r * 9, y - uy * r * 9, x, y);
          g.addColorStop(0, c + "00");
          g.addColorStop(1, c + "cc");
          X.globalAlpha = a * 0.6;
          X.strokeStyle = g;
          X.lineWidth = r * 0.7;
          X.lineCap = "round";
          X.beginPath();
          X.moveTo(x - ux * r * 9, y - uy * r * 9);
          X.lineTo(x, y);
          X.stroke();
          swiatlo(c, x, y, r * 2.6, r * 2.6, a * 0.95);
          swiatlo("#ffffff", x, y, r, r, a);
        });
        X.globalCompositeOperation = "source-over";
      };
    },
    /* mrugające lampki kontrolne: [x,y,promień,kolor,okres] */
    lampki(...L) {
      return s => {
        X.globalCompositeOperation = "lighter";
        L.forEach(([x, y, r, c, T], i) => swiatlo(c, x, y, r, r, 0.9 * Math.pow(Math.max(0, Math.sin((s * TAU) / T + i * 1.7)), 3)));
        X.globalCompositeOperation = "source-over";
      };
    },
    /* satelita sunący po niebie */
    satelita(y = [20, 130], co = [16, 38]) {
      let S = null,
        n = los(3, 9);
      return (s, dt) => {
        if (!S) {
          n -= dt;
          if (n > 0) return;
          const L = Math.random() < 0.5 ? 1 : -1;
          S = { x: L > 0 ? -10 : 1610, y: los(y[0], y[1]), L, v: los(20, 32), vy: los(-2, 3) };
        }
        S.x += S.L * S.v * dt;
        S.y += S.vy * dt;
        X.globalAlpha = 0.9;
        X.fillStyle = "#eef4ff";
        X.beginPath();
        X.arc(S.x, S.y, 1.5, 0, 7);
        X.fill();
        X.globalCompositeOperation = "lighter";
        swiatlo("#ff6a5a", S.x, S.y, 9, 9, 0.8 * Math.pow(Math.max(0, Math.sin(s * 2.6)), 6));
        X.globalCompositeOperation = "source-over";
        if (S.x < -20 || S.x > 1620) {
          S = null;
          n = los(co[0], co[1]);
        }
      };
    },
    /* żaglówki na horyzoncie: [x,y,wielkość,prędkość] */
    zaglowki(...L) {
      return s => {
        for (const [x0, y, r, v] of L) {
          const x = ((((x0 + s * v) % 1760) + 1760) % 1760) - 80,
            k = v > 0 ? 1 : -1;
          X.save();
          X.translate(x, y + Math.sin(s * 0.7 + x0) * 0.8);
          X.rotate(Math.sin(s * 0.55 + x0) * 0.035);
          X.scale(k, 1);
          X.globalAlpha = 0.92;
          X.fillStyle = "#fdfdfb";
          X.beginPath();
          X.moveTo(0, -r * 2.5);
          X.quadraticCurveTo(r * 1.25, -r * 1.1, r * 1.15, -r * 0.18);
          X.lineTo(0.06 * r, -r * 0.18);
          X.closePath();
          X.fill();
          X.fillStyle = "#e8a33a";
          X.beginPath();
          X.moveTo(-0.12 * r, -r * 2.2);
          X.quadraticCurveTo(-r * 0.7, -r * 0.9, -r * 0.82, -r * 0.2);
          X.lineTo(-0.12 * r, -r * 0.2);
          X.closePath();
          X.fill();
          X.fillStyle = "#7a4a34";
          X.beginPath();
          X.moveTo(-r * 1.05, -r * 0.12);
          X.lineTo(r * 1.3, -r * 0.12);
          X.lineTo(r * 0.9, r * 0.24);
          X.lineTo(-r * 0.75, r * 0.24);
          X.closePath();
          X.fill();
          X.globalAlpha = 0.25;
          X.fillStyle = "#fff";
          X.fillRect(-r * 1.3, r * 0.27, r * 2.9, 1);
          X.restore();
        }
      };
    },
    /* kręgi po kroplach deszczu na mokrej ziemi */
    kregi(n, y0, y1, c = "#dfe8f6") {
      const K = [];
      return (s, dt) => {
        while (K.length < n) {
          const [x, y] = miejsce(0, 1600, y0, y1);
          K.push({ x, y, t: los(-1.6, 0) });
        }
        X.strokeStyle = c;
        for (const k of K) {
          k.t += dt * 1.15;
          if (k.t > 1) {
            const [x, y] = miejsce(0, 1600, y0, y1);
            k.x = x;
            k.y = y;
            k.t = los(-1.2, 0);
            continue;
          }
          if (k.t < 0) continue;
          const g = 0.45 + (0.75 * (k.y - y0)) / (y1 - y0),
            r = (2 + 15 * k.t) * g;
          X.globalAlpha = 0.42 * (1 - k.t);
          X.lineWidth = 1.1;
          X.beginPath();
          X.ellipse(k.x, k.y, r, r * 0.4, 0, 0, 7);
          X.stroke();
        }
      };
    },
    /* snujące się pasma mgły: [y,wysokość,krycie,prędkość] */
    mgla(c, ...L) {
      return s => {
        L.forEach(([y, h, a, v], j) => {
          for (let i = 0; i < 4; i++) {
            const x = ((((i * 560 + j * 230 + s * v) % 2240) + 2240) % 2240) - 320,
              q = 0.75 + 0.25 * Math.sin(s * 0.09 + i * 2 + j);
            swiatlo(c, x, y + Math.sin(s * 0.07 + i + j) * 8, 390, h, a * q);
          }
        });
      };
    },
    /* snop ciepłego światła lampy, która lekko się kołysze */
    lampa(x, y, rx, ry, c, a = 0.1, d = 34) {
      return s => {
        X.globalCompositeOperation = "lighter";
        swiatlo(c, x + Math.sin(s * 0.5) * d, y + Math.cos(s * 1) * d * 0.12, rx, ry, a * (1 + 0.12 * Math.sin(s * 0.83)));
        X.globalCompositeOperation = "source-over";
      };
    },
    /* przybój: jasna, cienka piana wchodzi na piasek i cofa się */
    przyboj(y) {
      return s => {
        const p = 0.5 + 0.5 * Math.sin(s * 0.42);
        for (const [o, a, w] of [
          [0, 0.55, 3.4],
          [5, 0.22, 7]
        ]) {
          X.globalAlpha = a * (0.55 + 0.45 * p);
          X.strokeStyle = "#ffffff";
          X.lineWidth = w;
          X.lineCap = "round";
          X.beginPath();
          for (let x = -20; x <= 1620; x += 20) {
            const yy = y + p * 13 - o + Math.sin(x * 0.011 + 1) * 3.2 + Math.sin(x * 0.027 + s * 0.16) * 2.2;
            x < 0 ? X.moveTo(x, yy) : X.lineTo(x, yy);
          }
          X.stroke();
        }
      };
    },
    /* sanie Mikołaja na tle nieba */
    sanie(y) {
      let S = null,
        n = los(6, 14);
      const ren = (x, b) => {
        X.save();
        X.translate(x, b);
        X.beginPath();
        X.ellipse(0, 0, 7.4, 3.1, -0.08, 0, 7);
        X.fill();
        X.beginPath();
        X.moveTo(5, -1.5);
        X.quadraticCurveTo(8, -4, 8.6, -7.6);
        X.lineTo(12.4, -6.6);
        X.quadraticCurveTo(12.8, -5, 10, -4.6);
        X.quadraticCurveTo(9, -1, 6, 2);
        X.closePath();
        X.fill();
        X.lineWidth = 0.9;
        X.beginPath();
        X.moveTo(9, -7.5);
        X.quadraticCurveTo(7.4, -10.5, 8.2, -13);
        X.moveTo(8.3, -10);
        X.lineTo(5.9, -12.2);
        X.moveTo(9.4, -7.7);
        X.quadraticCurveTo(10, -10.4, 12, -12);
        X.stroke();
        return () => X.restore();
      };
      return (s, dt) => {
        if (!S) {
          n -= dt;
          if (n > 0) return;
          S = { x: -260, y: los(y[0], y[1]) };
        }
        S.x += 46 * dt;
        const yy = x => S.y + Math.sin(x * 0.006 + s * 0.5) * 9 - Math.sin(Math.PI * zakl(-100, 1700, x)) * 26;
        X.fillStyle = X.strokeStyle = "#0b1230";
        X.lineCap = "round";
        X.globalAlpha = 0.95;
        const Rn = [];
        swiatlo("#7f9ae0", S.x + 70, yy(S.x + 70) - 4, 150, 34, 0.22);
        X.globalAlpha = 0.95;
        for (let i = 0; i < 4; i++) {
          const x = S.x + 66 + i * 27,
            b = yy(x),
            k = ren(x, b),
            f = s * 6.4 + i * 1.3;
          X.lineWidth = 1.25;
          X.beginPath();
          for (const [u, q] of [
            [-5.4, 0],
            [-4.2, 2.4],
            [3.8, 1.1],
            [5, 3.4]
          ]) {
            const a = Math.sin(f + q) * 3.4;
            X.moveTo(u, 2);
            X.lineTo(u + a * 0.5, 5.6);
            X.lineTo(u + a, 9.2);
          }
          X.stroke();
          k();
          Rn.push([x, b]);
        }
        const sy = yy(S.x);
        X.lineWidth = 0.8;
        X.beginPath();
        X.moveTo(S.x + 16, sy - 2);
        for (const [x, b] of Rn) X.lineTo(x, b - 2.6);
        X.stroke();
        X.save();
        X.translate(S.x, sy);
        X.beginPath();
        X.moveTo(-19, -10);
        X.quadraticCurveTo(-15, 4, -5, 4);
        X.lineTo(11, 4);
        X.quadraticCurveTo(18, 3, 17, -5);
        X.quadraticCurveTo(13, -1, 7, -1.4);
        X.quadraticCurveTo(-3, -1, -6, -7);
        X.quadraticCurveTo(-12, -9, -19, -10);
        X.fill();
        X.lineWidth = 1.3;
        X.beginPath();
        X.moveTo(-17, 8.4);
        X.lineTo(15, 8.4);
        X.quadraticCurveTo(21, 8, 20, 3);
        X.moveTo(-8, 4);
        X.lineTo(-9, 8);
        X.moveTo(8, 4);
        X.lineTo(8, 8);
        X.stroke();
        X.beginPath();
        X.ellipse(-11, -13, 7.2, 8, 0, 0, 7);
        X.fill();
        X.beginPath();
        X.ellipse(2, -7, 4.4, 6, 0, 0, 7);
        X.fill();
        X.beginPath();
        X.arc(2.6, -14.4, 2.9, 0, 7);
        X.fill();
        X.beginPath();
        X.moveTo(0, -16);
        X.lineTo(5.4, -16);
        X.quadraticCurveTo(2, -21, -3.4, -19);
        X.closePath();
        X.fill();
        X.restore();
        X.globalCompositeOperation = "lighter";
        for (let i = 0; i < 16; i++) {
          const u = (s * 0.32 + i * 0.0625) % 1;
          swiatlo(
            "#ffe6a0",
            S.x - 22 - u * 120,
            yy(S.x - 22 - u * 120) + 4 + ((i * 37) % 13) - 6 + u * 14,
            3.4,
            3.4,
            (1 - u) * 0.85 * (0.5 + 0.5 * Math.sin(s * 7 + i * 2))
          );
        }
        X.globalCompositeOperation = "source-over";
        if (S.x > 1800) {
          S = null;
          n = los(26, 52);
        }
      };
    },
    /* mały wir pyłu wędrujący po Marsie */
    wir(x0, x1, y, h) {
      return s => {
        const u = 0.5 + 0.5 * Math.sin(s * 0.035),
          x = x0 + (x1 - x0) * u;
        for (let i = 0; i < 16; i++) {
          const q = i / 15,
            r = ((5 + 19 * q * q) * h) / 90,
            xx = x + Math.sin(s * 1.5 + q * 4) * 5 * q + q * q * 10;
          swiatlo("#e8a274", xx + Math.sin(s * 3.4 - q * 9) * r * 0.5, y - h * q, r * 1.5, h * 0.075, 0.3 * (1 - q * 0.75));
        }
      };
    },
    /* krople fontanny: [x,y środka,promień,wysokość] */
    /* mała fontanna (Gondor): cienkie strużki spadają z krawędzi czaszy; [środek x, y krawędzi, promienie, wysokość spadania] */
    struzki(...F) {
      return s => {
        X.strokeStyle = "#f4fbff";
        X.lineCap = "round";
        for (const [x, y, rx, ry, h] of F)
          for (let i = 0; i < 30; i++) {
            const u = (s * 0.82 + i * 0.618) % 1,
              a = (TAU * ((i % 15) + 0.5)) / 15,
              q = Math.sin(a);
            if (q < -0.35) continue;
            const xx = x + Math.cos(a) * rx * (1 + 0.05 * u),
              yy = y + q * ry + h * u * u;
            X.globalAlpha = 0.6 * Math.min(1, u * 7) * (1 - u * 0.45);
            X.lineWidth = 1.2;
            X.beginPath();
            X.moveTo(xx, yy);
            X.lineTo(xx, yy + 2 + 9 * u);
            X.stroke();
          }
      };
    },
    /* oczy w ciemności (Mroczna Puszcza): otwierają się powoli, chwilę patrzą, mrugną i znikają; M = [x, y, wielkość] w ciemnych miejscach */
    slepia(M, c = "#d6f08a") {
      let t = -3,
        k = 0,
        cz = 6,
        mr = 2,
        ost = -1;
      return (s, dt) => {
        t += dt;
        if (t > cz + 3) {
          t = -los(3, 8);
          cz = los(4, 7);
          mr = los(1.6, cz - 1);
          const w = M.map((m, i) => i).filter(i => i != ost && wolny(M[i][0], M[i][1]));
          k = w.length ? w[(Math.random() * w.length) | 0] : 0;
          ost = k;
        }
        if (t < 0 || !M[k]) return;
        let o = gl3(0, 1.4, t) * (1 - gl3(cz, cz + 1.2, t));
        const b = Math.abs(t - mr);
        if (b < 0.16) o *= b / 0.16;
        const [x, y, r] = M[k],
          d = r * 1.5,
          px = Math.sin(s * 0.5) * r * 0.18;
        swiatlo(c, x, y, r * 5, r * 3.4, 0.16 * o);
        for (const q of [-1, 1]) {
          X.save();
          X.translate(x + q * d, y);
          X.rotate(q * 0.22);
          X.fillStyle = c;
          X.globalAlpha = 0.85 * Math.min(1, o * 1.6);
          X.beginPath();
          X.ellipse(0, 0, r, r * 0.62 * o + 0.01, 0, 0, 7);
          X.fill();
          X.fillStyle = "#0a120a";
          X.globalAlpha = 0.9 * Math.min(1, o * 1.4);
          X.beginPath();
          X.ellipse(px, 0, r * 0.22, r * 0.56 * o + 0.01, 0, 0, 7);
          X.fill();
          X.restore();
        }
      };
    },
    /* duża fontanna (Grabów): krople lecą po łukach z obrzeża do środka i w górę w pióropuszu; x,y = środek lustra, rx,ry = basen, h = wysokość łuku, px,py,ph = pióropusz */
    basen(x, y, rx, ry, h, px, py, ph) {
      return s => {
        X.fillStyle = "#ffffff";
        for (let i = 0; i < 88; i++) {
          const u = (s * 0.34 + i * 0.618) % 1,
            a = (Math.PI * 2 * ((i % 44) + 0.5)) / 44,
            d = 1 - 0.7 * u,
            xx = x + Math.cos(a) * rx * d,
            yy = y + Math.sin(a) * ry * d - h * 4 * u * (1 - u) * (1 - 0.18 * u);
          X.globalAlpha = 0.55 * Math.min(1, u * 6) * (1 - u * 0.35);
          X.beginPath();
          X.arc(xx, yy, 1.35, 0, 7);
          X.fill();
        }
        for (let i = 0; i < 40; i++) {
          const u = (s * 0.42 + i * 0.618) % 1,
            k = (((i * 0.37) % 1) - 0.5) * 2,
            z = 0.62 + 0.38 * ((i * 0.53) % 1);
          X.globalAlpha = 0.6 * (1 - u * 0.6);
          X.beginPath();
          X.arc(px + k * 26 * u, py - ph * z * 4 * u * (1 - u), 1.4, 0, 7);
          X.fill();
        }
      };
    },
    fontanna(x, y, r, h) {
      return s => {
        X.fillStyle = "#ffffff";
        for (let i = 0; i < 64; i++) {
          const u = (s * 0.62 + i * 0.618) % 1,
            a = i * 2.39996,
            d = r * (0.35 + 0.65 * ((i * 0.37) % 1)),
            xx = x + Math.cos(a) * d * u,
            yy = y - h * 4 * u * (1 - u) * (0.62 + 0.38 * ((i * 0.53) % 1)) + Math.sin(a) * d * 0.22 * u;
          X.globalAlpha = 0.62 * (1 - u * 0.55);
          X.beginPath();
          X.arc(xx, yy, 1.25, 0, 7);
          X.fill();
        }
      };
    },
    /* śnieg padający za szybą: O = wielokąty szyb, trzy plany (dalekie drobne i wolne, bliskie większe i trochę rozmyte) */
    snieg_w_oknie(O, n = 96) {
      const x0 = Math.min(...O.flat().map(p => p[0])) - 14,
        x1 = Math.max(...O.flat().map(p => p[0])) + 14,
        y1 = Math.max(...O.flat().map(p => p[1])) + 6,
        D = new Path2D();
      for (const o of O) {
        o.forEach(([x, y], i) => (i ? D.lineTo(x, y) : D.moveTo(x, y)));
        D.closePath();
      }
      const F = Array.from({ length: n }, (_, i) => {
        const z = i < n * 0.5 ? 0 : i < n * 0.85 ? 1 : 2;
        return {
          z,
          x: los(x0, x1),
          y: los(-12, y1),
          r: [los(0.55, 0.9), los(0.95, 1.5), los(1.7, 2.5)][z],
          v: [los(7, 11), los(12, 18), los(20, 29)][z],
          f: los(0, TAU),
          g: los(0.5, 1.1)
        };
      });
      return (s, dt) => {
        X.save();
        X.clip(D);
        const w = 5 + 5 * Math.sin(s * 0.17) + 3 * Math.sin(s * 0.43 + 1);
        for (const z of [0, 1, 2]) {
          X.fillStyle = "#ffffff";
          X.globalAlpha = [0.62, 0.9, 0.85][z];
          if (z < 2) X.beginPath();
          for (const p of F) {
            if (p.z != z) continue;
            p.y += p.v * dt;
            p.x += (w * [0.35, 0.7, 1.1][z] + Math.sin(s * p.g + p.f) * [2.5, 4.5, 7][z]) * dt;
            if (p.y > y1 + 4) {
              p.y = -los(6, 14);
              p.x = los(x0, x1);
            }
            if (p.x > x1) p.x -= x1 - x0;
            if (z < 2) {
              X.moveTo(p.x + p.r, p.y);
              X.arc(p.x, p.y, p.r, 0, 7);
            } else swiatlo("#ffffff", p.x, p.y, p.r * 2.1, p.r * 2.1, 0.95);
          }
          if (z < 2) X.fill();
        }
        X.restore();
      };
    },
    /* ulewa: ukośne smugi w trzech planach (każdy plan jednym pociągnięciem) i gęsta, drobna zasłona w oddali; wiatr zmienia pochylenie */
    ulewa(n = [430, 270, 96]) {
      const ml = window.LEKKO ? 0.45 : 1,
        L = [
          [n[0], 760, 18, 0.95, 0.3],
          [n[1], 1120, 35, 1.3, 0.33],
          [n[2], 1650, 68, 2, 0.25]
        ].map(([k, v, l, w, a]) => ({ v, l, w, a, k: Math.round(k * ml), P: [] }));
      const T = document.createElement("canvas");
      T.width = T.height = 384;
      {
        const g = T.getContext("2d");
        g.strokeStyle = "#d4e2f4";
        g.lineWidth = 1;
        for (let i = 0; i < 300; i++) {
          const x = los(0, 384),
            y = los(0, 384),
            l = los(9, 22);
          g.globalAlpha = los(0.1, 0.34);
          for (const a of [-384, 0, 384])
            for (const b of [-384, 0, 384]) {
              g.beginPath();
              g.moveTo(x + a, y + b);
              g.lineTo(x + a - l * 0.2, y + b + l);
              g.stroke();
            }
        }
      }
      let k = 0.2;
      return (s, dt) => {
        const x0 = -skala.x / skala.k,
          x1 = x0 + W / skala.k,
          sz = x1 - x0,
          g = 0.84 + 0.16 * Math.sin(s * 0.31) * Math.sin(s * 0.13 + 2);
        k += (0.2 + 0.07 * Math.sin(s * 0.21) + 0.05 * Math.sin(s * 0.57 + 1) - k) * Math.min(1, dt * 2);
        for (const [m, v, a] of [
          [1, 560, 0.52],
          [1.6, 820, 0.46]
        ]) {
          const w = 384 * m,
            q = (s * v) % w,
            p = (-s * v * 0.2) % w;
          X.globalAlpha = a * g;
          for (let y = q - w; y < 900; y += w)
            for (let x = x0 + p - (((x0 % w) + w) % w) - w; x < x1 + w; x += w) if (x + w > x0) X.drawImage(T, x, y, w + 0.5, w + 0.5);
        }
        X.strokeStyle = "#dbe7f7";
        X.lineCap = "round";
        for (const l of L) {
          const N = Math.round(l.k * Math.min(1.15, 0.35 + sz / 2000));
          while (l.P.length < N) l.P.push([los(0, 1), los(-80, 940), los(0.75, 1.25)]);
          X.lineWidth = l.w;
          X.globalAlpha = Math.min(1, l.a * g + 0.1 * BU.bl);
          X.beginPath();
          for (let i = 0; i < N; i++) {
            const p = l.P[i];
            p[1] += l.v * p[2] * dt;
            if (p[1] > 940) {
              p[1] = -los(10, 90);
              p[0] = los(0, 1);
            }
            const y = p[1],
              x = x0 + p[0] * (sz + 190) - y * k,
              h = l.l * p[2];
            X.moveTo(x, y);
            X.lineTo(x + h * k, y - h);
          }
          X.stroke();
        }
      };
    },
    /* pioruny: o.obr – ta sama scena oświetlona błyskawicą z lewej i z prawej, o.hor – horyzont, o.przed – kształty stojące przed piorunem.
     Trzy rodzaje: 0 blisko (gruby, głośny grzmot zaraz po błysku), 1 dalej (cieńszy, grzmot po 1,5–3 s), 2 sam rozbłysk w chmurach i daleki pomruk.
     Najwyżej dwa błyski w jednym uderzeniu i co najmniej kilka sekund przerwy: szybkie migotanie bywa groźne dla osób z padaczką światłoczułą. */
    pioruny(o) {
      const im = [];
      o.obr.forEach((n, i) =>
        obrazek(n)
          .then(q => (im[i] = q))
          .catch(() => {})
      );
      const za = new Path2D();
      za.rect(-60, -60, 1720, 1020);
      for (const p of o.przed) {
        p.forEach(([x, y], i) => (i ? za.lineTo(x, y) : za.moveTo(x, y)));
        za.closePath();
      }
      let n = los(2.4, 3.6),
        B = null,
        ile = 0;
      BU.bl = 0;
      const lam = (a, b, d, k) => {
        let P = [a, b];
        for (let i = 0; i < k; i++) {
          const N = [P[0]];
          for (let j = 1; j < P.length; j++) {
            const [u, v] = P[j - 1],
              [x, y] = P[j],
              t = los(0.4, 0.6),
              e = (Math.random() + Math.random() + Math.random() - 1.5) * 1.25 * d;
            N.push([u + (x - u) * t - (y - v) * e, v + (y - v) * t + (x - u) * e], P[j]);
          }
          P = N;
        }
        return P;
      };
      const gdzie = () => {
        let b = -1,
          X0 = 300;
        for (let i = 0; i < 34; i++) {
          const x = los(40, 1560);
          if (x > o.lat[0] && x < o.lat[1]) continue;
          let w = Math.random() * 0.9;
          for (let y = 70; y < 330; y += 42) for (const u of [-42, 0, 42]) if (wolny(x + u, y)) w += u ? 0.3 : 0.5;
          if (w > b) {
            b = w;
            X0 = x;
          }
        }
        return X0;
      };
      const nowy = () => {
        const r = Math.random(),
          py = document.getElementById("qov"),
          typ = !ile ? 0 : py ? (r < 0.4 ? 1 : 2) : r < 0.4 ? 0 : r < 0.72 ? 1 : 2,
          x = gdzie(),
          G = [],
          D = [];
        ile++;
        if (typ < 2) {
          const y0 = typ ? los(120, 175) : los(34, 64),
            x1 = x + los(-46, 46),
            M = lam([x, y0], [x1, o.hor + (typ ? -1 : los(0, 5))], 0.3, typ ? 6 : 7);
          D.push([M, typ ? 1.35 : 2.5, typ ? 1 : 1.7]);
          const m = typ ? 4 : 9;
          for (let i = 0; i < m; i++) {
            const j = (los(0.08, 0.76) * M.length) | 0,
              p = M[j],
              z = Math.random() < 0.5 ? -1 : 1,
              L = los(36, 120) * (typ ? 0.6 : 1),
              a = los(0.35, 1.05),
              g = lam(p, [p[0] + z * Math.sin(a) * L, p[1] + Math.cos(a) * L], 0.28, 5);
            D.push([g, typ ? 0.8 : 1.25, 0.35, j / M.length]);
            if (Math.random() < 0.55) {
              const q = g[g.length >> 1];
              D.push([lam(q, [q[0] + z * los(8, 38), q[1] + los(14, 44)], 0.28, 4), 0.7, 0.3, j / M.length + 0.05]);
            }
          }
        }
        const op = [los(0.35, 0.9), los(1.5, 3), los(2.4, 4.6)][typ];
        try {
          window.DZW && DZW.grzmot(x / 1600, typ, op);
        } catch (e) {}
        return {
          t: 0,
          typ,
          x,
          D,
          dr: los(0.13, 0.2),
          m2: los(0.55, 0.85),
          dwa: Math.random() < 0.7,
          moc: [1, 0.62, 0.55][typ],
          str: x < 800 ? 0 : 1
        };
      };
      return (s, dt) => {
        n -= dt;
        if (n < 0 && !B) {
          B = nowy();
          n = document.getElementById("qov") ? los(11, 20) : los(6.5, 14);
        }
        if (!B) {
          BU.bl = 0;
          return;
        }
        B.t += dt;
        const t = B.t,
          p = u => (u < 0 ? 0 : Math.min(1, u / 0.035) * (0.62 * Math.exp(-u / 0.085) + 0.38 * Math.exp(-u / 0.42)));
        let f =
          B.typ == 2
            ? 0.75 * Math.sin(Math.min(1, t / 0.9) * Math.PI) * (0.75 + 0.25 * Math.sin(t * 9 + B.x))
            : Math.max(p(t), B.dwa ? B.m2 * p(t - B.dr) : 0);
        f *= B.moc;
        BU.bl = f;
        BU.x = B.x;
        if (t > (B.typ == 2 ? 0.92 : 1.7) || (t > 0.4 && f < 0.012)) {
          B = null;
          BU.bl = 0;
          return;
        }
        const q = im[B.str];
        if (q) {
          X.globalAlpha = Math.min(0.94, f * 1.05);
          X.drawImage(q, 0, 0, 1600, 900);
        }
        X.save();
        X.clip(za, "evenodd");
        X.globalCompositeOperation = "lighter";
        swiatlo("#c9d6ff", B.x, B.typ == 2 ? 150 : 120, B.typ == 2 ? 330 : 300, B.typ == 2 ? 120 : 190, f * (B.typ == 2 ? 0.38 : 0.42));
        if (B.D.length) {
          const od = Math.min(1, t / 0.05 + 0.25),
            g = Math.min(1, (f * 1.7) / B.moc);
          X.lineCap = X.lineJoin = "round";
          for (const [w, a, c] of [
            [9, 0.1, "#7f9dff"],
            [4.2, 0.24, "#a9c0ff"],
            [1.7, 0.75, "#dce6ff"],
            [1, 1, "#ffffff"]
          ]) {
            X.strokeStyle = c;
            for (const [P, m, z, od0 = 0] of B.D) {
              if (od < od0) continue;
              const N = P.length,
                K = Math.ceil(N * (od0 ? 1 : od)),
                C = 6;
              for (let i = 0; i < C; i++) {
                const a0 = ((i * N) / C) | 0,
                  a1 = Math.min(K, ((((i + 1) * N) / C) | 0) + 1);
                if (a1 - a0 < 2) break;
                X.globalAlpha = a * g * Math.min(1, m * 0.8) * (od0 || i ? 1 : 0.6);
                X.lineWidth = w * (m + ((z - m) * i) / C) * 0.62;
                X.beginPath();
                for (let j = a0; j < a1; j++) j > a0 ? X.lineTo(P[j][0], P[j][1]) : X.moveTo(P[j][0], P[j][1]);
                X.stroke();
              }
            }
          }
        }
        X.restore();
      };
    },
    /* „Nocny pociąg”: las przesuwa się za oknami. Pasy z arkusza kraj-pociag (daleki grzbiet, ściana lasu, polana z leśniczówką, skarpa) i pojedyncze drzewa przy torach jadą z różną prędkością;
     okno-pociag: RGB = odbicie wnętrza w szybie, A = kształt szyb (przycina las do okien). P – układ arkusza, U – prędkości i wysokości pasów (grafika/pociag/warstwy.json) */
    pociag(P, U) {
      let K = null,
        O = null;
      obrazek("kraj-pociag")
        .then(i => (K = i))
        .catch(() => {});
      obrazek("okno-pociag")
        .then(i => (O = i))
        .catch(() => {});
      const c = document.createElement("canvas"),
        g = c.getContext("2d"),
        HG = 440,
        D = [],
        S = [],
        M = U.pasy.map(p => {
          const [k, y, h, a] = p[3],
            m = g.createLinearGradient(0, y - 2 * h, 0, y + 2 * h);
          for (let i = 0; i <= 12; i++) {
            const u = i / 6 - 1;
            m.addColorStop(
              i / 12,
              k +
                Math.round(255 * a * Math.exp(-u * u * 4))
                  .toString(16)
                  .padStart(2, "0")
            );
          }
          return [m, y - 2 * h, 4 * h];
        });
      let r = 0,
        dr = los(0, 4000),
        nd = -150,
        ost = -1,
        lat = null,
        nl = los(9, 18),
        slup = los(200, 900);
      const kaw = (n, x, y) => {
        const [a, b, w, h] = P[n];
        g.drawImage(K, a, b, w, h, x, y, w, h);
      };
      return (s, dt) => {
        if (!K || !O) return;
        const q = Math.min(1.25, Math.max(0.5, skala.k));
        if (Math.abs(q - r) > 0.01) {
          r = q;
          c.width = Math.round(1600 * r);
          c.height = Math.round(HG * r);
        }
        dr += dt;
        const T = dr,
          bu = 0.8 * Math.sin(s * 4.6) + 0.5 * Math.sin(s * 7.9 + 1);
        g.setTransform(r, 0, 0, r, 0, 0);
        g.globalAlpha = 1;
        g.globalCompositeOperation = "source-over";
        kaw("niebo", 0, 0);
        U.pasy.forEach(([n, v, y], i) => {
          const w = P[n][2] - 1;
          let x = -((v * T) % w);
          const yy = y + bu * Math.min(1, v / 44);
          for (; x < 1600; x += w) kaw(n, x, yy);
          const m = M[i];
          g.fillStyle = m[0];
          g.fillRect(0, m[1], 1600, m[2]);
        });
        /* druty telegraficzne na słupach */
        const vs = U.drzewa[0] * 0.8,
          od = 940;
        slup -= vs * dt;
        if (slup < -od) slup += od;
        g.strokeStyle = "#0d1626";
        g.fillStyle = "#0d1626";
        g.lineCap = "round";
        for (let x = slup - od; x < 1600 + od; x += od) {
          g.globalAlpha = 0.85;
          g.fillRect(x - 4, 34 + bu, 8, 400);
          g.fillRect(x - 34, 50 + bu, 68, 5);
          g.fillRect(x - 26, 76 + bu, 52, 5);
          g.globalAlpha = 0.6;
          g.lineWidth = 1.3;
          g.beginPath();
          for (const [a, y, z] of [
            [-30, 46, 66],
            [30, 46, 72],
            [-22, 72, 64]
          ]) {
            g.moveTo(x + a, y + bu);
            g.quadraticCurveTo(x + a + od / 2, y + z * 2 + bu, x + a + od, y + bu);
          }
          g.stroke();
        }
        /* drzewa tuż przy torach */
        g.globalAlpha = 1;
        const vd = U.drzewa[0];
        while (nd < 1700) {
          let k;
          do {
            k = (Math.random() * 8) | 0;
          } while (k == ost);
          ost = k;
          D.push([k, nd]);
          nd += los(250, 620);
        }
        nd -= vd * dt;
        for (let i = D.length; i--;) {
          D[i][1] -= vd * dt;
          if (D[i][1] < -420) D.splice(i, 1);
        }
        for (const [k, x] of D) kaw("drzewo" + k, x, U.drzewa[1] + bu);
        /* co jakiś czas mija nas latarnia przy przejeździe */
        nl -= dt;
        if (nl < 0 && !lat) {
          lat = { x: 1700, k: Math.random() < 0.7 ? "#ffc46a" : "#6affa8" };
          try {
            window.DZW && DZW.raz("pociag", "przejazd", -7, 0);
          } catch (e) {}
        }
        if (lat) {
          lat.x -= U.skarpa[0] * dt;
          const x = lat.x,
            y = 150 + bu;
          g.fillStyle = "#0a111e";
          g.fillRect(x - 3.5, y, 7, 300);
          g.fillRect(x - 12, y - 4, 24, 6);
          const X0 = X;
          X = g;
          X.globalCompositeOperation = "lighter";
          swiatlo(lat.k, x, y + 12, 150, 130, 0.42);
          swiatlo(lat.k, x, y + 12, 34, 30, 0.9);
          swiatlo("#ffffff", x, y + 12, 12, 11, 1);
          X = X0;
          if (x < -160) {
            lat = null;
            nl = los(24, 50);
          }
        }
        g.globalCompositeOperation = "source-over";
        g.globalAlpha = 1;
        {
          const w = P.skarpa[2] - 1;
          for (let x = -((U.skarpa[0] * T) % w); x < 1600; x += w) kaw("skarpa", x, U.skarpa[1] + bu);
        }
        g.globalCompositeOperation = "lighter";
        g.drawImage(O, 0, 0, 1600, HG);
        g.globalCompositeOperation = "destination-in";
        g.drawImage(O, 0, 0, 1600, HG);
        X.drawImage(c, 0, 0, 1600, HG);
        if (lat) {
          X.globalCompositeOperation = "lighter";
          const a = gl3(-160, 200, lat.x) * (1 - gl3(1300, 1660, lat.x));
          swiatlo(lat.k, lat.x, 560, 430, 190, 0.13 * a);
        }
      };
    },
    /* „Korytarz w pociągu”: las za oknami w prawdziwej perspektywie (punkt zbiegu na końcu korytarza). Dalekie pasy (arkusz kraj-pociag) i ziemia są kreślone paskami, bliższe drzewa i krzaki (arkusz kraj-korytarz) to osobne obrazki
     rosnące w miarę zbliżania. okno-korytarz: RGB = odbicie w szybie, A = kształt szyb. P, S – układy arkuszy, R – grafika/pociag/korytarz.json (rzut, rozstaw drzew, mgła; z tych samych liczb zloz_korytarz.py składa obraz nieruchomy) */
    korytarz(P, S, R) {
      let K = null,
        D = null,
        O = null;
      obrazek("kraj-pociag")
        .then(i => (K = i))
        .catch(() => {});
      obrazek("kraj-korytarz")
        .then(i => (D = i))
        .catch(() => {});
      obrazek("okno-korytarz")
        .then(i => (O = i))
        .catch(() => {});
      const { f: F, vx: VX, vy: VY, oko: H, v: V } = R,
        [SW, SH] = R.plotno,
        c = document.createElement("canvas"),
        g = c.getContext("2d"),
        hx = (k, a) =>
          k +
          Math.round(255 * Math.max(0, Math.min(1, a)))
            .toString(16)
            .padStart(2, "0");
      /* mgła przed każdym dalekim pasem, liczona raz na małym płótnie */
      const mg = R.plany.map(([L, n, ppm, wys, kol, Dm, Hm, mx]) => {
        const o = document.createElement("canvas"),
          w = (o.width = SW / 4),
          h = (o.height = SH / 4),
          q = o.getContext("2d"),
          I = q.createImageData(w, h),
          C = [1, 3, 5].map(i => parseInt(kol.slice(i, i + 2), 16));
        for (let y = 0, i = 0; y < h; y++)
          for (let x = 0; x < w; x++, i += 4) {
            const Z = (F * L) / (VX - 4 * x - 2),
              hh = H + ((VY - 4 * y - 2) * Z) / F;
            I.data[i] = C[0];
            I.data[i + 1] = C[1];
            I.data[i + 2] = C[2];
            I.data[i + 3] = 255 * mx * (1 - Math.exp(-Z / Dm)) * Math.exp(-Math.max(0, hh) / Hm);
          }
        q.putImageData(I, 0, 0);
        return o;
      });
      const zy0 = VY + R.ziemia[0],
        mz = g.createLinearGradient(0, zy0, 0, SH);
      for (let i = 0; i <= 20; i++) {
        const y = zy0 + (SH - zy0) * (i / 20) ** 2;
        mz.addColorStop((i / 20) ** 2, hx(R.mgkol, 1 - Math.exp(-Math.pow((F * H) / (y - VY) / R.ziemia[2], 1.2))));
      }
      const mb = R.mgly.map(([Z, a]) => {
        const y = VY + (F * H) / Z,
          m = g.createLinearGradient(0, 0, 0, y + 60);
        for (let i = 0; i <= 10; i++) {
          const u = (y * i) / 10;
          m.addColorStop(u / (y + 60), hx(R.mgkol, a * Math.exp(-(y - u) / 190)));
        }
        m.addColorStop(1, R.mgkol + "00");
        return [Z, m, y + 60];
      });
      const RZ = R.rzedy.map(q => ({ ...q, n: -los(0, q.co[0]) + ((q.L * F) / VX) * 0.7 })),
        T = [],
        los1 = a => a[(Math.random() * a.length) | 0];
      let dr = los(0, 3000),
        r = 0,
        lat = null,
        nl = los(9, 18);
      /* daleki pas: skośne paski (ścięcie wyrównuje czubki drzew między paskami), rysowane tylko do ziemi */
      const pan = (sr, U, L, ppm, wys, kr) => {
        const [a, b, w, h] = U,
          w1 = w - 2,
          yd = zy0 + 6;
        for (let x = 0; x < SW - 12; x += kr) {
          if (x > 500) kr = 22;
          const Z0 = (F * L) / (VX - x),
            Z1 = (F * L) / (VX - x - kr),
            q = (1 / L) * (VX - x),
            dq = 1 / L,
            sw = Math.min(w1, Math.max(1, (Z1 - Z0) * ppm)),
            yb = VY + (H - wys) * q,
            hh = (h / ppm) * q,
            wi = Math.min(1, (yd + 4 - yb + hh) / hh);
          let sx = ((Z0 + dr * V) * ppm) % w1;
          if (sx + sw > w1) sx = w1 - sw;
          const y = yb - hh,
            k = ((h / ppm) * 0.72 + wys - H) * dq;
          g.setTransform(r, r * k, 0, r, r * x, r * y);
          g.drawImage(sr, a + sx, b, sw, h * wi, 0, 0, kr + 0.6, hh * wi);
        }
        g.setTransform(r, 0, 0, r, 0, 0);
      };
      return (s, dt) => {
        if (!K || !D || !O) return;
        const q0 = Math.min(1.25, Math.max(0.5, skala.k));
        if (Math.abs(q0 - r) > 0.01) {
          r = q0;
          c.width = Math.round(SW * r);
          c.height = Math.round(SH * r);
        }
        dr += dt;
        const bu = 0.8 * Math.sin(s * 4.6) + 0.5 * Math.sin(s * 7.9 + 1);
        g.setTransform(r, 0, 0, r, 0, 0);
        g.globalAlpha = 1;
        g.globalCompositeOperation = "source-over";
        {
          const [a, b, w, h] = P.niebo,
            [dx, dy, k] = R.niebo,
            e = dx + (w - 4) * k;
          g.drawImage(K, a, b, w - 4, 2, dx, -2, (w - 4) * k, dy + 4);
          g.drawImage(K, a, b, w - 4, h, dx, dy, (w - 4) * k, h * k);
          g.save();
          g.translate(2 * e, 0);
          g.scale(-1, 1);
          g.drawImage(K, a, b, w - 4, 2, dx, -2, (w - 4) * k, dy + 4);
          g.drawImage(K, a, b, w - 4, h, dx, dy, (w - 4) * k, h * k);
          g.restore();
        }
        R.plany.forEach(([L, n, ppm, wys], i) => {
          pan(K, P[n], L, ppm, wys, [13, 10][i]);
          g.drawImage(mg[i], 0, 0, SW / 4, (zy0 + 8) / 4, 0, 0, SW, zy0 + 8);
        });
        g.setTransform(r, 0, 0, r, 0, bu * r);
        {
          const [a, b, w, h] = S.ziemia,
            gz = 30,
            l0 = R.ziemia[1];
          for (let y = zy0; y < SH;) {
            const k = Math.max(1, Math.min(5, (y - VY) / 24)),
              Z = (F * H) / (y + k / 2 - VY),
              q = F / Z,
              z2 = ((Z + dr * V) * gz) % h,
              sh = Math.max(1, Math.min(h / 2, ((F * H) / (y - VY)) * gz - ((F * H) / (y + k - VY)) * gz)),
              sy = Math.max(0, Math.min(h - sh, h - z2 - sh / 2)),
              x1 = VX - l0 * q,
              x0 = VX - (l0 + w / gz) * q;
            g.drawImage(D, a, b + sy, w, sh, x0, y, x1 - x0, k + 0.6);
            if (x1 < SW) g.drawImage(D, a, b + sy, 1, sh, x1 - 1, y, SW - x1 + 2, k + 0.6);
            y += k;
          }
          g.fillStyle = mz;
          g.fillRect(0, zy0, SW, SH - zy0);
        }
        /* drzewa, krzaki, trawa: od najdalszych do najbliższych, między nimi warstwy mgły */
        const je = V * dt;
        for (const q of RZ) {
          q.n -= je;
          while (q.n < q.do) {
            T.push({ z: q.n, L: q.L + los(-0.5, 0.5) * q.roz, k: los1(q.k), s: los(q.s[0], q.s[1]), p: q.ppm });
            q.n += los(q.co[0], q.co[1]);
          }
        }
        for (let i = T.length; i--;) {
          const t = T[i];
          t.z -= je;
          if (t.z < 1.2 || VX - (F * (t.L - 2.6 * t.s)) / t.z < -4) T.splice(i, 1);
        }
        T.sort((a, b) => b.z - a.z);
        let m = 0;
        for (const t of T) {
          while (m < mb.length && t.z < mb[m][0]) {
            g.fillStyle = mb[m][1];
            g.fillRect(0, 0, SW, mb[m][2]);
            m++;
          }
          const u = S[t.k],
            k = F / t.z,
            q = (k / t.p) * t.s,
            w = u[2] * q,
            h = u[3] * q,
            x = VX - (F * t.L) / t.z - w / 2;
          if (x > SW || w < 1) continue;
          const a = gl3(120, 90, t.z * (t.p > 100 ? 2.6 : 1));
          g.globalAlpha = a;
          g.drawImage(D, u[0], u[1], u[2], u[3], x, VY + k * (H + 0.04) - h, w, h);
        }
        g.globalAlpha = 1;
        /* latarnia przy torach: najpierw daleki punkt, potem mija okno i oświetla korytarz */
        nl -= dt;
        if (nl < 0 && !lat) lat = { z: 64, g: 0, k: Math.random() < 0.75 ? "#ffc46a" : "#6affa8" };
        let po = 0;
        const LL = 5;
        if (lat) {
          lat.z -= je;
          const z = lat.z,
            x = VX - (F * LL) / z,
            y = VY - (F * 1.25) / z,
            k = F / z;
          po = 1 / (1 + ((z - 5) / 4.2) ** 2);
          if (!lat.g && z < 15) {
            lat.g = 1;
            try {
              window.DZW && DZW.raz("korytarz", "przejazd", -7, 0);
            } catch (e) {}
          }
          g.fillStyle = "#0a111e";
          g.fillRect(x - 0.05 * k, y, 0.1 * k, (F * H) / z + (F * 1.25) / z);
          g.fillRect(x - 0.17 * k, y - 0.12 * k, 0.34 * k, 0.09 * k);
          const X0 = X;
          X = g;
          X.globalCompositeOperation = "lighter";
          const f = gl3(64, 50, z);
          swiatlo(lat.k, x, y, 1.5 * k + 16, 1.3 * k + 14, 0.42 * f);
          swiatlo(lat.k, x, y, 0.34 * k + 4, 0.3 * k + 4, 0.9 * f);
          swiatlo("#ffffff", x, y, 0.12 * k + 1.6, 0.11 * k + 1.6, f);
          X = X0;
          if (z < 1.4) {
            lat = null;
            nl = los(24, 50);
          }
        }
        g.setTransform(r, 0, 0, r, 0, 0);
        g.globalCompositeOperation = "lighter";
        g.drawImage(O, 0, 0, SW, SH);
        g.globalCompositeOperation = "destination-in";
        g.drawImage(O, 0, 0, SW, SH);
        X.drawImage(c, 0, 0, SW, SH);
        /* światło latarni wpada przez okna: jasne prostokąty suną po ścianie przedziałów */
        if (lat && po > 0.05) {
          const W1 = R.sz,
            zl = R.okoP + 1.25,
            t = (LL + W1) / (LL - W1),
            pk = (u, z) => {
              const y = Math.max(0.75, lat.z + (u - lat.z) * t),
                h = zl + (z - zl) * t;
              return [VX + (F * W1) / y, VY + (F * (R.okoP - h)) / y];
            };
          X.save();
          X.beginPath();
          X.rect(870, 0, 740, 900);
          X.clip();
          X.globalCompositeOperation = "lighter";
          for (const [a, b] of R.okna) {
            if (lat.z + (b - lat.z) * t < 0.8) continue;
            const x1 = pk(a, 1)[0],
              x0 = pk(b, 1)[0],
              G = X.createLinearGradient(x0, 0, x1, 0);
            for (const [u, v] of [
              [0, 0],
              [0.12, 0.35],
              [0.28, 0.9],
              [0.5, 1],
              [0.72, 0.9],
              [0.88, 0.35],
              [1, 0]
            ])
              G.addColorStop(
                u,
                lat.k +
                  Math.round(255 * v)
                    .toString(16)
                    .padStart(2, "0")
              );
            X.fillStyle = G;
            for (const z1 of [2, 1.94, 1.88]) {
              X.globalAlpha = 0.065 * po;
              X.beginPath();
              [
                [a, 1],
                [b, 1],
                [b, z1],
                [a, z1]
              ].forEach(([u, z], j) => {
                const p = pk(u, z);
                j ? X.lineTo(p[0], p[1]) : X.moveTo(p[0], p[1]);
              });
              X.fill();
            }
          }
          X.restore();
          X.globalCompositeOperation = "lighter";
          swiatlo(lat.k, 760, 620, 430, 250, 0.12 * po);
          swiatlo(lat.k, 330, 330, 150, 330, 0.1 * po);
        }
      };
    },
    /* obracające się nocne niebo: tarcza gwiazd (gwiazdy-<n>, środek = Gwiazda Polarna w [bx,by], promień R) krąży za drzewami; maska-<n> mówi, gdzie widać niebo, a ob to stopnie na sekundę.
     J – najjaśniejsze gwiazdy [promień, kąt, jasność, ciepła?], które migoczą. Niebo odświeżane kilkanaście razy na sekundę, bo ruch jest bardzo powolny. Nadaje się do każdego motywu z gwiazdami (grafika/peron/tarcza.py) */
    gwiazdozbior(n, [bx, by], R, ob, J, yh, o = {}) {
      let T = null,
        M = null,
        B = null,
        L = null;
      for (const [p, f] of [["gwiazdy-", i => (T = i)], ["maska-", i => (M = i)], ["noc-", i => (B = i)], ...(o.lod ? [["lod-", i => (L = i)]] : [])])
        obrazek(p + n)
          .then(f)
          .catch(() => {});
      /* o.dod(g,s) – dodatek rysowany na niebie (np. zorza), o.lod={y0,h,a} – lód lub woda odbijająca to samo niebo: przy kamerze bez pochylenia odbicie to dokładnie niebo odwrócone względem horyzontu y0 (maska lod-<n>) */
      const G = J.map(([r, a, m, w]) => [r, a, m, w ? "#ffe0b4" : "#d2e2ff", los(0, TAU), los(0.55, 1.6)]),
        mk = () => {
          const c = document.createElement("canvas");
          return [c, c.getContext("2d")];
        },
        [c, g] = mk(),
        [d, e] = o.lod ? mk() : [];
      let r = 0,
        t = 1,
        k = 0;
      const niebo = (g, s, q) => {
        g.globalCompositeOperation = "screen";
        g.save();
        g.translate(bx, by);
        g.rotate(-k);
        g.globalAlpha = q;
        g.drawImage(T, -R, -R, 2 * R, 2 * R);
        g.restore();
        g.globalCompositeOperation = "lighter";
        for (const [ro, a, m, w, f, v] of G) {
          const x = bx + ro * Math.cos(a - k),
            y = by + ro * Math.sin(a - k);
          if (x < -9 || x > 1609 || y < -9 || y > yh) continue;
          const z = 0.5 + 0.5 * Math.sin(s * v * 1.9 + f),
            d = (9 + 19 * m) * (0.72 + 0.5 * z);
          g.globalAlpha = q * (0.1 + 0.8 * z * z * z) * (0.35 + 0.65 * m);
          g.drawImage(gwiazdka(w), x - d, y - d, 2 * d, 2 * d);
        }
        g.globalAlpha = q;
        if (o.dod) o.dod(g, s, q);
        g.globalAlpha = 1;
      };
      return (s, dt) => {
        if (!T || !M || !B || (o.lod && !L)) return;
        k += (ob * dt * TAU) / 360;
        t += dt;
        if (t > (o.lod ? 0.1 : 0.075)) {
          t = 0;
          const q = Math.min(1.25, Math.max(0.5, skala.k));
          if (Math.abs(q - r) > 0.01) {
            r = q;
            c.width = Math.round(1600 * r);
            c.height = Math.round(yh * r);
            if (d) {
              d.width = c.width;
              d.height = Math.round(o.lod.h * r);
            }
          }
          g.setTransform(r, 0, 0, r, 0, 0);
          g.globalAlpha = 1;
          g.globalCompositeOperation = "source-over";
          g.drawImage(B, 0, 0, 1600, 900);
          niebo(g, s, 1);
          g.globalCompositeOperation = "destination-in";
          g.drawImage(M, 0, 0, 1600, yh);
          if (d) {
            const { y0, h, a } = o.lod;
            e.setTransform(r, 0, 0, r, 0, -y0 * r);
            e.globalAlpha = 1;
            e.globalCompositeOperation = "source-over";
            e.drawImage(B, 0, 0, 1600, 900);
            e.setTransform(r, 0, 0, -r, 0, y0 * r);
            niebo(e, s, a);
            e.setTransform(r, 0, 0, r, 0, 0);
            e.globalCompositeOperation = "destination-in";
            e.drawImage(L, 0, 0, 1600, h);
          }
        }
        X.globalAlpha = 1;
        X.drawImage(c, 0, 0, 1600, yh);
        if (d) X.drawImage(d, 0, o.lod.y0, 1600, o.lod.h);
      };
    },
    /* zasłony zorzy na niebie (dodatek do gwiazdozbior): P – [dolny brzeg, falowanie, wysokość, x0, x1, moc, faza]; te same wzory liczy nieruchomy obraz w grafika/pustka/zloz.py */
    zorza(P) {
      const T = document.createElement("canvas"),
        W0 = 48,
        H0 = 128;
      T.width = W0;
      T.height = H0;
      {
        const g = T.getContext("2d"),
          I = g.createImageData(W0, H0);
        for (let y = 0, i = 0; y < H0; y++)
          for (let x = 0; x < W0; x++, i += 4) {
            const v = (H0 * 0.86 - y) / (H0 * 0.86),
              b = v < 0 ? Math.exp(-((v / 0.055) ** 2)) : Math.exp(-v * 2.6) * (1 - v),
              u = ((x + 0.5) / W0) * 2 - 1,
              k = Math.min(1, Math.max(0, v * 1.6)),
              q = Math.max(0, Math.cos(u * 1.5708)) ** 2;
            I.data[i] = 255 * (0.3 + 0.15 * k);
            I.data[i + 1] = 255 * (1 - 0.62 * k);
            I.data[i + 2] = 255 * (0.62 + 0.38 * k);
            I.data[i + 3] = 255 * b * q;
          }
        g.putImageData(I, 0, 0);
      }
      const kr = 11;
      return (g, t, q) => {
        g.globalCompositeOperation = "lighter";
        for (const [yb, am, wy, x0, x1, mo, f] of P)
          for (let x = x0; x < x1; x += kr) {
            if (x < -30 || x > 1630) continue;
            const u = (x - x0) / (x1 - x0),
              I =
                Math.pow(Math.sin(Math.PI * u), 1.2) *
                (0.5 + 0.3 * Math.sin(x * 0.011 + t * 0.11 + f) + 0.2 * Math.sin(x * 0.031 - t * 0.16 + f * 3)) *
                mo;
            if (I < 0.01) continue;
            const y = yb + am * Math.sin(x * 0.0047 + t * 0.05 + f) + am * 0.45 * Math.sin(x * 0.0121 - t * 0.07 + f * 2),
              h = wy * (0.75 + 0.35 * Math.sin(x * 0.017 - t * 0.09 + f));
            g.globalAlpha = Math.min(1, I * q * 0.5);
            g.drawImage(T, x - kr * 2, y - h, kr * 4, h / 0.86);
          }
      };
    },
    /* iskry i dymek nad ogniskiem [x,y] */
    iskry([x, y], n = 14) {
      const I = Array.from({ length: n }, () => ({ t: los(0, 3) }));
      const od = i => {
        i.t = 0;
        i.T = los(1.4, 3.4);
        i.x = los(-9, 9);
        i.v = los(20, 42);
        i.f = los(0, TAU);
        i.w = los(0.8, 1.9);
        i.r = los(0.7, 1.4);
        i.k = wyb(["#ffb04a", "#ffd27a", "#ff7a2a"]);
      };
      I.forEach(i => {
        const t = i.t;
        od(i);
        i.t = t % i.T;
      });
      return (s, dt) => {
        X.globalCompositeOperation = "lighter";
        for (const i of I) {
          i.t += dt;
          if (i.t > i.T) od(i);
          const u = i.t / i.T,
            px = x + i.x * (1 + u) + Math.sin(i.t * i.w * 2 + i.f) * (3 + 9 * u) + 16 * u * u,
            py = y - i.v * i.t;
          swiatlo(i.k, px, py, i.r * 3.2, i.r * 3.2, 0.75 * Math.min(1, u * 8) * (1 - u) * (1 - u));
        }
        X.globalCompositeOperation = "source-over";
      };
    },
    /* karawana idzie grzbietem dalekiej wydmy: K = wbudowane/kraj-wydmy.json (p – fazy kroku w arkuszu, droga – [x, y, px na metr], sklad – kto po kim i w jakiej fazie) */
    karawana(K) {
      let A = null,
        F = null;
      obrazek("kraj-wydmy")
        .then(i => (A = i))
        .catch(() => {});
      obrazek("przod-wydmy")
        .then(i => (F = i))
        .catch(() => {});
      const D = K.droga,
        x0 = D[0][0],
        kr = D[1][0] - x0,
        L = K.sklad.length * K.odstep;
      let x = los(120, 430),
        dz = 0,
        cz = los(4, 10);
      return (s, dt) => {
        if (!A) return;
        x += K.v * dt;
        if (x - L > 1660) x = -40 - los(20, 160);
        cz -= dt;
        if (cz < 0) {
          cz = los(16, 34);
          if (x > -20 && x - L < 1620)
            try {
              window.DZW && DZW.raz("wydmy", "dzwonki", -16, Math.max(-0.7, Math.min(0.7, (x - L / 2) / 800 - 1)));
            } catch (e) {}
        }
        K.sklad.forEach(([n, f], i) => {
          const px = x - i * K.odstep - (i > 1 ? 6 * Math.sin(i * 4.1) : 0);
          if (px < -60 || px > 1660) return;
          const j = Math.min(D.length - 2, Math.max(0, ((px - x0) / kr) | 0)),
            u = (px - D[j][0]) / kr,
            y = D[j][1] + (D[j + 1][1] - D[j][1]) * u,
            m = D[j][2] + (D[j + 1][2] - D[j][2]) * u,
            k = m / K.ppm,
            a = Math.atan2(D[j + 1][1] - D[j][1], kr),
            kl = K.p[n],
            q = (((px / (m * (n == "c" ? 1.3 : 2.35)) + f) % 1) + 1) % 1,
            e = kl[(q * kl.length) | 0];
          X.save();
          X.translate(px, y + 1.5);
          X.rotate(a * 0.7);
          X.drawImage(A, e[0], e[1], e[2], e[3], (-e[2] / 2) * k, -e[3] * k, e[2] * k, e[3] * k);
          X.restore();
          if (n == "c") {
            X.globalCompositeOperation = "lighter";
            const lx = px + 0.42 * m,
              ly = y - 1.72 * m;
            swiatlo("#ffb050", lx, ly, 34, 28, 0.36 + 0.05 * Math.sin(s * 7));
            swiatlo("#ffe6b0", lx, ly, 6, 6, 0.9);
            X.globalCompositeOperation = "source-over";
          }
        });
        if (F) X.drawImage(F, 0, K.py, 1600, K.ph);
      };
    },
    /* „Stacyjka w lesie”: semafor podnosi ramię, parowóz z wagonami wjeżdża z lewej, hamuje, stoi i odjeżdża w prawo. K = wbudowane/kraj-peron.json (arkusz, wymiary składu w metrach, ruch z grafika/peron/uklad.json –
     z tych samych liczb dzwiek/peron.py liczy odgłosy, a arkusz.py składa obraz nieruchomy) */
    peron(K) {
      const { p: P, s: S, rz: Z, u: U } = K,
        { skala: M, y: YT } = U.tor,
        V = U.ruch,
        k = M / S.ppm,
        q = S.parowoz,
        Wg = S.wagon,
        kr = S.r.kolod,
        xs = U.stoi - V.v0 * (V.tj + V.th / 2),
        L = (q.przod - q.tyl + U.sklad.length * 2 * Wg.pol) * M,
        tv = V.vmax / V.a;
      let A = null,
        F = null;
      obrazek("kraj-peron")
        .then(i => (A = i))
        .catch(() => {});
      obrazek("przod-peron")
        .then(i => (F = i))
        .catch(() => {});
      const el = (n, x, y, f = 0, ax, ay) => {
        const e = P[n];
        ax = ax ?? e[2] / 2;
        ay = ay ?? e[3] / 2;
        if (f) {
          X.save();
          X.translate(x, y);
          X.rotate(f);
          X.drawImage(A, e[0], e[1], e[2], e[3], -ax * k, -ay * k, e[2] * k, e[3] * k);
          X.restore();
        } else X.drawImage(A, e[0], e[1], e[2], e[3], x - ax * k, y - ay * k, e[2] * k, e[3] * k);
      };
      /* światło z okien wagonu na śniegu, narysowane raz */
      const sn = document.createElement("canvas");
      sn.width = 520;
      sn.height = 130;
      {
        const X0 = X;
        X = sn.getContext("2d");
        X.globalCompositeOperation = "lighter";
        for (let i = 0; i < 10; i++) {
          const x = 260 + (i < 8 ? -4.35 + (i * 8.7) / 7 : i == 8 ? -5.55 : 5.55) * M;
          swiatlo("#ff9a48", x, 22, 40, 18, 0.22);
          swiatlo("#ff9440", x, 44, 58, 46, 0.14);
        }
        X = X0;
      }
      const raz = (n, d) => {
          try {
            window.DZW && DZW.raz("peron", n, d, 0);
          } catch (e) {}
        },
        ruch = t => (t < V.tj ? xs + V.v0 * t : ((t = Math.min(V.th, t - V.tj)), xs + V.v0 * (V.tj + t - (t * t) / 2 / V.th))),
        odj = t => (t < tv ? U.stoi + (V.a * t * t) / 2 : U.stoi + (V.a * tv * tv) / 2 + V.vmax * (t - tv));
      const O = [];
      let st = 0,
        t = -los(5, 9),
        x = xs,
        ra = 0,
        vr = 0,
        ob = 0,
        np = 0;
      const pus = (px, py, vx, vy, T, r0, r1, a, g = 0) => {
        if (O.length < 64)
          O.push({ x: px, y: py, vx, vy, t: 0, T, r0, r1, a, g, k: "para" + ((Math.random() * 3) | 0), f: los(0, TAU), w: los(-0.35, 0.35) });
      };
      const klab = (g, dt) => {
        for (const o of O) {
          if (o.g != g) continue;
          const u = o.t / o.T,
            r = o.r0 + (o.r1 - o.r0) * Math.pow(u, 0.6),
            e = P[o.k];
          X.globalAlpha = o.a * Math.min(1, u * 9) * Math.pow(1 - u, 1.5);
          X.save();
          X.translate(o.x, o.y);
          X.rotate(o.f + o.w * o.t);
          X.drawImage(A, e[0], e[1], e[2], e[3], -r, -r, 2 * r, 2 * r);
          X.restore();
        }
        X.globalAlpha = 1;
      };
      return (s, dt) => {
        if (!A) return;
        t += dt;
        const x0 = x;
        if (st == 0 && t > 0) {
          st = 1;
          t = 0;
        } else if (st == 1 && t > 4.2) {
          st = 2;
          t = 0;
          x = xs;
          raz("przyjazd", -10);
        } else if (st == 2 && t > V.tj + V.th) {
          st = 3;
          t = -los(V.postoj[0], V.postoj[1]);
          np = 0;
        } else if (st == 3 && t > 0) {
          st = 4;
          t = 0;
          raz("odjazd", -9);
        } else if (st == 4 && x - L > 1660) {
          st = 0;
          t = -los(V.przerwa[0], V.przerwa[1]);
        }
        if (st == 2) x = ruch(t);
        else if (st == 3) x = U.stoi;
        else if (st == 4) x = t < V.gw ? U.stoi : odj(t - V.gw);
        const jest = st > 1,
          v = jest && dt > 0 ? Math.max(0, x - x0) / dt : 0,
          fi = (x - xs) / (kr * M) + 0.6,
          X_ = x - q.przod * M;
        /* semafor: ramię w górę przed wjazdem, w dół, gdy pociąg go minie */
        const cel = st == 1 || (st == 2 && x - L * 0.45 < Z.semafor[0]) ? 0.8 : 0;
        vr += ((cel - ra) * 46 - vr * 7) * dt;
        ra += vr * dt;
        {
          const e = P.ramie,
            m = 0.61;
          X.save();
          X.translate(Z.semafor[0], Z.semafor[1]);
          X.scale(-1, 1);
          X.rotate(-ra);
          X.drawImage(A, e[0], e[1], e[2], e[3], -0.2 * S.ppm * m, (-e[3] / 2) * m, e[2] * m, e[3] * m);
          X.restore();
          X.globalCompositeOperation = "lighter";
          const c = ra > 0.4 ? "#4affa0" : "#ff4a34",
            [a, b] = Z.swiatlo;
          swiatlo(c, a, b, 17, 17, 0.55);
          swiatlo(c, a, b, 5, 5, 1);
          swiatlo("#ffffff", a, b, 2.2, 2.2, 0.8);
          X.globalCompositeOperation = "source-over";
        }
        /* para: obłok z komina przy każdym suwie, przy ruszaniu także z cylindrów, w czasie postoju tylko lekki dymek */
        for (let i = O.length; i--;) {
          const o = O[i];
          o.t += dt;
          if (o.t > o.T) {
            O.splice(i, 1);
            continue;
          }
          o.vx += (-8 - o.vx) * dt * 1.1;
          o.vy += ((o.g ? -3 : -11) - o.vy) * dt * 0.9;
          o.x += o.vx * dt;
          o.y += o.vy * dt;
        }
        if (jest) {
          const kx = X_ + q.komin[0] * M,
            ky = YT - q.komin[1] * M,
            cx = X_ + q.cyl[0] * M,
            cy = YT - q.cyl[1] * M,
            su = Math.floor(fi / (TAU / 4)),
            pr = st == 4 || (st == 2 && t < V.tj + 1.5);
          if (su != ob) {
            ob = su;
            if (v > 2)
              for (let i = 0; i < (pr ? 2 : 1); i++)
                pus(
                  kx + los(-3, 3),
                  ky - 3 - i * 7,
                  v * los(0.34, 0.5),
                  -los(50, 84) * (pr ? 1 : 0.6),
                  los(3.8, 5.8),
                  9,
                  pr ? los(60, 92) : los(34, 48),
                  pr ? 0.92 : 0.55
                );
          }
          np -= dt;
          if (np < 0) {
            np = st == 3 ? los(0.7, 1.3) : 0.16;
            if (st == 3) pus(kx, ky - 2, los(-4, 2), -los(24, 36), los(3.4, 5), 6, los(28, 42), 0.58);
            if (st == 4 && t > V.gw && t < V.gw + 3.4) {
              pus(cx + 8, cy, los(16, 52), -los(2, 14), los(1.6, 2.8), 5, los(38, 64), 0.72, 1);
              pus(cx - 26, cy + 4, los(-44, -8), -los(2, 10), los(1.6, 2.6), 5, los(30, 50), 0.55, 1);
            }
            if (st == 3 && t < -V.postoj[0] + 1.2) pus(cx + los(-24, 14), cy + 4, los(-26, 34), -los(2, 9), los(1.6, 2.6), 4, los(26, 46), 0.55, 1);
            if (st == 4 && t > 0.15 && t < V.gwizd)
              pus(X_ + q.gwizd[0] * M, YT - q.gwizd[1] * M, los(-6, 6), -los(34, 54), los(0.7, 1.2), 2, los(12, 20), 0.8);
          }
        }
        klab(0, dt);
        if (jest) {
          const tl = X_ + q.tyl * M;
          {
            const G = X.createLinearGradient(0, YT - 26, 0, YT + 6);
            G.addColorStop(0, "rgba(3,7,16,0)");
            G.addColorStop(0.6, "rgba(3,7,16,.62)");
            G.addColorStop(1, "rgba(3,7,16,0)");
            X.fillStyle = G;
            X.fillRect(x - L + 6, YT - 26, L - 16, 32);
          }
          const kola = (X1, O_, n, r) => {
            const f = (fi * kr) / r;
            for (const o of O_) {
              const px = X1 + o * M;
              if (px > -30 && px < 1630) el(n, px, YT - r * M, f % TAU);
            }
          };
          let xw = tl - Wg.pol * M;
          for (const n of U.sklad) {
            if (xw > -260 && xw < 1860) {
              el(n, xw, YT + 0.35 * Math.sin(s * 5.1 + xw * 0.01) * Math.min(1, v / 90), 0, -Wg.x0 * S.ppm, Wg.z1 * S.ppm);
              kola(xw, Wg.osie, "kolot", S.r.kolot);
              X.globalCompositeOperation = "lighter";
              X.drawImage(sn, xw - 260, YT + 8);
              X.globalCompositeOperation = "source-over";
            }
            xw -= 2 * Wg.pol * M;
          }
          if (X_ < 2100) {
            el("parowoz", X_, YT, 0, -q.x0 * S.ppm, q.z1 * S.ppm);
            kola(X_, q.osT, "kolot", S.r.kolot);
            kola(X_, q.osM, "kolom", S.r.kolom);
            kola(X_, q.osD, "kolod", kr);
            const c = S.korba * Math.cos(fi),
              d = kr - S.korba * Math.sin(fi),
              xk = q.osD[1] + c + Math.sqrt(S.korbowod ** 2 - (S.krz - d) ** 2),
              a = 0.2 * S.ppm;
            el("krzyzulec", X_ + xk * M, YT - S.krz * M, 0, 0.3 * S.ppm, a);
            el("wiazar", X_ + (q.osD[0] + c) * M, YT - d * M, 0, a, a);
            el("korbowod", X_ + (q.osD[1] + c) * M, YT - d * M, -Math.atan2(S.krz - d, xk - q.osD[1] - c), a, a);
            X.globalCompositeOperation = "lighter";
            for (const [a, b] of q.lampy) {
              const px = X_ + a * M,
                py = YT - b * M;
              swiatlo("#ffe2a0", px + 3, py, 30, 26, 0.55);
              swiatlo("#fff6dc", px + 1, py, 8, 8, 0.95);
            }
            swiatlo("#ffdf9c", X_ + (q.przod + 2.6) * M, YT - 14, 120, 46, 0.2);
            swiatlo("#ffdf9c", X_ + (q.przod + 3.2) * M, YT + 16, 150, 24, 0.26);
            swiatlo("#ffa040", X_ + q.budka[0] * M, YT - q.budka[1] * M, 34, 28, 0.24);
            X.globalCompositeOperation = "source-over";
          }
        }
        klab(1, dt);
        if (F && (jest || O.length)) X.drawImage(F, 0, 430, 1600, 210);
      };
    },
    /* rój meteorów: smugi rozbiegają się z jednego punktu nieba (radiantu), zwykle pojedyncze i krótkie, czasem dwa naraz, a raz na pół minuty jasny bolid. [x,y] – radiant, yh – linia, pod którą meteor już nie schodzi */
    meteory([rx, ry], yh, omin, rz = 1) {
      const M = [];
      let n = 0.6 * rz,
        nb = los(14, 26) * rz;
      const nowy = b => {
        for (let i = 0; i < 24; i++) {
          const a = los(0, TAU),
            d = los(150, 900),
            x = rx + Math.cos(a) * d,
            y = ry + Math.sin(a) * d * 0.75,
            L = (b ? los(330, 470) : los(150, 330)) * (0.45 + 0.55 * Math.min(1, d / 520)),
            q = Math.hypot(x - rx, y - ry),
            ux = (x - rx) / q,
            uy = (y - ry) / q,
            x1 = x + ux * L,
            y1 = y + uy * L;
          if (x < 10 || x > 1590 || y < 8 || y1 < 4 || y1 > yh || x1 < -40 || x1 > 1640) continue;
          if (omin.some(([a0, b0, a1, b1]) => x1 > a0 && x1 < a1 && y1 > b0 && y1 < b1)) continue;
          if (i < 18 && !wolny((x + x1) / 2, (y + y1) / 2)) continue;
          M.push({
            x,
            y,
            ux,
            uy,
            L,
            t: 0,
            T: b ? los(1.6, 2.1) : los(0.75, 1.25),
            b,
            w: b ? 2.8 : los(1.2, 2.2),
            k: b ? "#d8fff0" : wyb(["#dff2ff", "#e8f4ff", "#fff2d8", "#d4ffe8"])
          });
          return;
        }
      };
      return (s, dt) => {
        n -= dt;
        nb -= dt;
        if (n < 0) {
          nowy(0);
          if (Math.random() < 0.3) setTimeout(() => nowy(0), los(150, 600));
          n = (document.getElementById("qov") ? los(2.6, 5.5) : los(0.5, 2.1)) * rz;
        }
        if (nb < 0) {
          nowy(1);
          nb = los(24, 46) * rz;
        }
        X.globalCompositeOperation = "lighter";
        X.lineCap = "round";
        for (let i = M.length; i--;) {
          const m = M[i];
          m.t += dt;
          const u = m.t / m.T;
          if (u > 1.9) {
            M.splice(i, 1);
            continue;
          }
          const h = Math.min(1, u * (2 - u)),
            o = m.L * (m.b ? 0.72 : 0.62),
            h0 = Math.max(0, h * m.L - o),
            x1 = m.x + m.ux * h * m.L,
            y1 = m.y + m.uy * h * m.L,
            x0 = m.x + m.ux * h0,
            y0 = m.y + m.uy * h0,
            a = (m.b ? 1 : 0.92) * (u < 1 ? gl3(0, 0.16, u) : 1) * (1 - gl3(0.72, 1.9, u)),
            G = X.createLinearGradient(x0, y0, x1, y1);
          G.addColorStop(0, "#7fffd000");
          G.addColorStop(0.55, m.k + "50");
          G.addColorStop(1, m.k + "ff");
          X.globalAlpha = a;
          X.strokeStyle = G;
          for (const [w, q] of [
            [3.4, 0.16],
            [1, 1]
          ]) {
            X.globalAlpha = a * q;
            X.lineWidth = m.w * w;
            X.beginPath();
            X.moveTo(x0, y0);
            X.lineTo(x1, y1);
            X.stroke();
          }
          const g = a * (1 - gl3(0.8, 1.15, u));
          swiatlo("#ffffff", x1, y1, m.w * 3.4, m.w * 3.4, g);
          swiatlo("#9fe8ff", x1, y1, m.w * (m.b ? 26 : 13), m.w * (m.b ? 26 : 13), g * (m.b ? 0.42 : 0.26));
          if (m.b) swiatlo("#a8dcff", x1, y1 + 120, 420, 300, g * 0.07);
        }
        X.globalCompositeOperation = "source-over";
      };
    },
    /* ryba plusnęła: kilka kropel i rozchodzące się kręgi w perspektywie jeziora. P – [x0,y0,x1,y1] kawałki wody, yh – horyzont */
    plusk(yh, ho, ...P) {
      const K = [];
      let n = los(4, 9);
      return (s, dt) => {
        n -= dt;
        if (n < 0) {
          n = los(9, 24);
          let q = null;
          for (let i = 0; i < 20; i++) {
            const [a, b, c, d] = wyb(P),
              x = los(a, c),
              y = los(b, d);
            if (wolny(x, y) || i > 18) {
              q = [x, y];
              break;
            }
          }
          if (q) {
            const k = (q[1] - ho) / (yh - ho);
            K.push({ x: q[0], y: q[1], k, t: 0, D: Array.from({ length: 9 }, () => [los(-1, 1), los(0.5, 1), los(0.6, 1.4)]) });
            try {
              window.DZW && DZW.raz("jezioro", "plusk", -13 + 4 * k, Math.max(-0.8, Math.min(0.8, q[0] / 800 - 1)));
            } catch (e) {}
          }
        }
        for (let i = K.length; i--;) {
          const b = K[i];
          b.t += dt;
          if (b.t > 5.2) {
            K.splice(i, 1);
            continue;
          }
          const sk = 0.3 + 1.15 * b.k;
          X.strokeStyle = "#cfe4ff";
          for (let j = 0; j < 4; j++) {
            const u = (b.t - j * 0.42) / 3.6;
            if (u <= 0 || u >= 1) continue;
            const R = (6 + 92 * Math.sqrt(u)) * sk;
            X.globalAlpha = 0.46 * (1 - u) * (1 - u) * (1 - j * 0.16) * gl3(0, 0.06, u);
            X.lineWidth = (1.7 - u) * Math.min(1.4, 0.6 + sk);
            X.beginPath();
            X.ellipse(b.x, b.y, R, R * (0.17 + 0.16 * b.k), 0, 0, 7);
            X.stroke();
          }
          if (b.t < 0.75) {
            X.fillStyle = "#e4f0ff";
            const u = b.t / 0.75;
            for (const [d, h, r] of b.D) {
              const y = b.y - h * 62 * sk * u * (1 - u) * (0.7 + 0.3 * h);
              X.globalAlpha = 0.85 * (1 - u * u);
              X.beginPath();
              X.arc(b.x + d * 24 * sk * u, y, r * (0.6 + 0.8 * sk), 0, 7);
              X.fill();
            }
          }
        }
        X.globalAlpha = 1;
      };
    },
    /* wskazówki zegarka kieszonkowego (prawdziwa godzina): środek i dwa wektory tarczy */
    zegarek([x, y, a, b, c, d]) {
      return () => {
        const t = new Date(),
          se = t.getSeconds() + t.getMilliseconds() / 1000,
          mi = t.getMinutes() + se / 60,
          h = (t.getHours() % 12) + mi / 60;
        X.save();
        X.transform(a, b, -c, -d, x, y);
        X.lineCap = "round";
        for (const [k, L, w, q] of [
          [h / 12, 0.5, 0.085, "#1a1612"],
          [mi / 60, 0.78, 0.055, "#1a1612"],
          [se / 60, 0.84, 0.018, "#a01c20"]
        ]) {
          const u = k * TAU;
          X.strokeStyle = q;
          X.lineWidth = w;
          X.beginPath();
          X.moveTo(-Math.sin(u) * 0.12, Math.cos(u) * 0.12);
          X.lineTo(Math.sin(u) * L, -Math.cos(u) * L);
          X.stroke();
        }
        X.fillStyle = "#c9983e";
        X.beginPath();
        X.arc(0, 0, 0.055, 0, 7);
        X.fill();
        X.restore();
      };
    },
    /* fala rozbija się o skałę: mgiełka i krople lecą w górę i opadają; [x,y,szerokość,wysokość,co ile sekund] */
    bryzgi(...L) {
      const S = L.map(([x, y, w, h, T]) => ({ x, y, w, h, T, t: -los(0, T), K: [] }));
      return (s, dt) => {
        for (const b of S) {
          b.t += dt;
          if (b.t < 0) continue;
          if (!b.K.length) for (let i = 0; i < 34; i++) b.K.push([los(-0.5, 0.5), los(-0.55, 0.55), los(0.45, 1), los(0.7, 1.7), los(0, 0.22)]);
          const t = b.t,
            Z = 1.9;
          if (t > Z) {
            b.t = -los(b.T * 0.7, b.T * 1.4);
            b.K = [];
            continue;
          }
          const u = t / Z,
            m = Math.sin(Math.PI * Math.min(1, u * 1.15)) * (1 - u * 0.35);
          for (let i = 0; i < 5; i++) {
            const c = b.K[i];
            swiatlo(
              "#c4d2e0",
              b.x + c[0] * b.w * (1 + u * 0.5),
              b.y - b.h * (0.12 + 0.55 * Math.sin(Math.PI * 0.62 * Math.min(1, u * 1.3)) * c[2]) + u * u * b.h * 0.3,
              b.w * (0.24 + 0.22 * u),
              b.h * (0.24 + 0.2 * u),
              0.34 * m
            );
          }
          X.fillStyle = "#e6eef6";
          X.globalAlpha = 0.8 * (1 - u * 0.7);
          X.beginPath();
          for (const c of b.K) {
            const q = t - c[4];
            if (q < 0) continue;
            const x = b.x + c[0] * b.w * 0.7 + c[1] * b.w * q * 0.9,
              y = b.y - b.h * c[2] * (2.5 * q - 1.72 * q * q);
            if (y > b.y + 5) continue;
            X.moveTo(x + c[3], y);
            X.arc(x, y, c[3], 0, 7);
          }
          X.fill();
        }
      };
    },
    /* zegar pokazujący prawdziwą godzinę i obracające się koła (steampunk) */
    maszyna(o) {
      let im = null;
      obrazek("zeb-steampunk")
        .then(i => (im = i))
        .catch(() => {});
      return s => {
        if (!im) return;
        const M = (a, f) => {
          X.save();
          X.transform(a[2], a[3], a[4], a[5], a[0], a[1]);
          f();
          X.restore();
        };
        for (const g of o.k) {
          const f = s * g.w + g.f;
          X.save();
          X.translate(3.5, 6);
          M(g.m, () => {
            X.rotate(f);
            X.globalAlpha = 0.42;
            X.drawImage(im, g.s[0] + o.cx, g.s[1], g.s[2], g.s[2], -1.06, -1.06, 2.12, 2.12);
          });
          X.restore();
          M(g.m, () => {
            X.rotate(f);
            X.globalAlpha = 1;
            X.drawImage(im, g.s[0], g.s[1], g.s[2], g.s[2], -1.06, -1.06, 2.12, 2.12);
          });
        }
        X.globalAlpha = 1;
        for (const p of o.p) X.drawImage(im, p[0], p[1], p[2], p[3], p[4], p[5], p[2], p[3]);
        const d = new Date(),
          mi = d.getMinutes() + (d.getSeconds() + d.getMilliseconds() / 1000) / 60,
          h = (d.getHours() % 12) + mi / 60,
          wsk = (a, L, w, c) => {
            X.save();
            X.rotate(-a);
            X.beginPath();
            for (const [x, y] of [
              [-w * 0.5, -L * 0.18],
              [w * 0.5, -L * 0.18],
              [w * 0.35, L * 0.55],
              [w * 0.95, L * 0.68],
              [0, L],
              [-w * 0.95, L * 0.68],
              [-w * 0.35, L * 0.55]
            ])
              X.lineTo(x, y);
            X.closePath();
            X.fillStyle = c;
            X.fill();
            X.restore();
          };
        X.globalAlpha = 1;
        const G = (a, L, w) => {
          X.save();
          X.translate(3, 4);
          M(o.t, () => wsk(a, L, w, "rgba(120,70,20,.28)"));
          X.restore();
          M(o.t, () => wsk(a, L, w, "#6b4318"));
        };
        G((h * TAU) / 12, 0.52, 0.077);
        G((mi * TAU) / 60, 0.8, 0.062);
        M(o.t, () => {
          X.fillStyle = "#c98d3e";
          X.beginPath();
          X.arc(0, 0, 0.065, 0, 7);
          X.fill();
          X.fillStyle = "#f0c47a";
          X.beginPath();
          X.arc(-0.012, 0.016, 0.028, 0, 7);
          X.fill();
        });
      };
    }
  };
  const MOT = {
    wiosna: [
      ["#ff9a3c", "#ffd08a"],
      ["#5aa8ff", "#cfe6ff"],
      ["#fff6d8", "#ffe08a"],
      ["#ff7ab0", "#ffd0e4"]
    ],
    lato: [
      ["#ffd23a", "#fff2b0"],
      ["#ff7a2e", "#ffc890"],
      ["#5aa8ff", "#d6eaff"]
    ]
  };
  /* co się rusza w którym motywie (dokłada się do cząsteczek z FXT i do masek światła) */
  const AKT = {
    sylwester: () => [
      ...(NOC.sylwester ? [AKTY.fajerwerki(40, 1560, 30, 175)] : []),
      AKTY.bable([78, 418, 345, 15, 9, "#fff0c0", 1.5], [1250, 408, 335, 14, 8, "#fff0c0", 1.4], [10, 520, 440, 15, 8, "#fff0c0", 1.6])
    ],
    swieta: () => [
      ...(NOC.swieta
        ? [
            AKTY.snieg_w_oknie([
              [
                [501, -6],
                [636, -6],
                [642, 150],
                [600, 149],
                [560, 145],
                [517, 140],
                [510, 141]
              ],
              [
                [643, -6],
                [780, -6],
                [780, 139],
                [772, 139],
                [742, 144],
                [700, 149],
                [651, 150]
              ]
            ])
          ]
        : []),
      AKTY.blask(
        [
          [205, 40],
          [150, 120],
          [250, 180],
          [180, 210],
          [230, 95],
          [120, 170],
          [1270, 540],
          [1335, 735],
          [1245, 585],
          [165, 810],
          [245, 835]
        ],
        "#ffe9b8",
        [0.7, 2]
      ),
      AKTY.lampa(1358, 300, 330, 200, "#ff9a4a", 0.12, 8)
    ],
    jarmark: () => [
      AKTY.blask(
        [
          [770, 40],
          [745, 130],
          [790, 155],
          [760, 190],
          [985, 790],
          [1350, 820]
        ],
        "#fff0c0",
        [1, 3]
      )
    ],
    mikolajki: () => [
      AKTY.sanie([62, 120]),
      AKTY.blask(
        [
          [1085, 790],
          [1030, 825],
          [1150, 790],
          [90, 800],
          [150, 790],
          [1110, 470]
        ],
        "#dfeaff",
        [1.4, 3.6]
      )
    ],
    zima: () => [
      AKTY.blask(
        [
          [1100, 330, 1290, 760],
          [0, 360, 150, 480],
          [0, 640, 200, 860],
          [1090, 520, 1290, 850]
        ],
        "#dff0ff",
        [0.5, 1.4],
        13
      )
    ],
    gory: () => [
      AKTY.ptaki({ n: 2, y: [30, 110], r: [8, 12], kol: "#27303f", v: 26, g: 1, co: [18, 40] }),
      AKTY.blask(
        [
          [1100, 420, 1290, 760],
          [0, 420, 150, 700]
        ],
        "#ffffff",
        [0.6, 1.6],
        12
      )
    ],
    zorza: () => [
      AKTY.blask(
        [
          [0, 380, 160, 800],
          [1100, 400, 1290, 820],
          [985, 855],
          [1035, 840],
          [1120, 860]
        ],
        "#c8fff0",
        [0.7, 1.8],
        13
      )
    ],
    walentynki: () => [
      AKTY.blask(
        [
          [1440, 250],
          [1250, 365],
          [1250, 640],
          [150, 850],
          [90, 780],
          [1440, 780],
          [610, 240]
        ],
        "#ffd8e4",
        [1, 2.8]
      )
    ],
    karnawal: () => [
      AKTY.dysko(34, 20, 340, ["#ffffff", "#ffd0f0", "#c8e8ff", "#fff0b0"]),
      AKTY.reflektory(
        [760, -20, -0.55, 0.16, 420, 62, "#ff5ab0", 0.2],
        [1000, -20, 0.02, 0.18, 420, 58, "#3ad0ff", 0.2],
        [1180, -20, 0.35, 0.16, 420, 56, "#ffd23a", 0.18]
      ),
      AKTY.blask(
        [
          [385, 60],
          [420, 110],
          [1330, 70],
          [1310, 110],
          [365, 130]
        ],
        "#ffffff",
        [0.4, 1.2],
        20
      )
    ],
    teleturniej: () => [
      AKTY.reflektory(
        [210, -20, 0.25, 0.3, 900, 95, "#6a8cff", 0.17],
        [1390, -20, -0.25, 0.3, 900, 95, "#ffd87a", 0.15],
        [1180, -20, 0.05, 0.24, 840, 70, "#6a8cff", 0.12]
      )
    ],
    marzanna: () => [
      AKTY.motyle(3, [0, 1600], [300, 860], MOT.wiosna),
      AKTY.ptaki({ n: 6, y: [40, 130], r: [4, 6.5], kol: "#3a4450", v: 26, co: [12, 30] })
    ],
    wiosna: () => [
      AKTY.motyle(4, [0, 1600], [230, 860], MOT.wiosna),
      AKTY.ptaki({ n: 5, y: [20, 110], r: [4, 6.5], kol: "#4a5464", v: 28, co: [14, 32] })
    ],
    wielkanoc: () => [AKTY.motyle(3, [0, 1600], [180, 860], MOT.wiosna)],
    lato: () => [
      AKTY.motyle(3, [0, 1600], [250, 860], MOT.lato),
      AKTY.ptaki({ n: 7, y: [25, 130], r: [3.5, 5.5], kol: "#4a4438", v: 36, co: [10, 26] })
    ],
    jesien: () => [AKTY.ptaki({ n: 9, y: [20, 80], r: [4, 6], kol: "#4a3a30", v: 30, co: [14, 34] })],
    kupala: () => [AKTY.mgla("#9ab4e0", [330, 34, 0.09, 5], [470, 40, 0.05, -4])],
    zaduszki: () => [
      AKTY.mgla("#8a78b0", [300, 46, 0.13, 6], [420, 60, 0.08, -5], [640, 80, 0.06, 4]),
      AKTY.ptaki({ n: 4, y: [30, 130], r: [6, 9], kol: "#120c18", v: 24, co: [18, 40] })
    ],
    halloween: () => [
      AKTY.nietoperze(6, [60, 250], [9, 16]),
      AKTY.mgla("#8a6ab8", [310, 40, 0.13, 6], [420, 56, 0.09, -5]),
      AKTY.bable([446, 712, 640, 130, 16, "#c8ffb0", 4])
    ],
    plaza: () => [
      AKTY.ptaki({ n: 4, y: [30, 150], r: [7, 11], kol: "#f4f7fa", v: 30, g: 1, co: [9, 22], a: 0.95 }),
      AKTY.zaglowki([260, 152, 11, 5.5], [1250, 156, 8, -3.6]),
      AKTY.przyboj(383)
    ],
    las: () => [AKTY.mgla("#8ad8c0", [250, 50, 0.1, 6], [330, 44, 0.09, -5])],
    puszcza: () => [
      AKTY.mgla("#5ac8a0", [300, 48, 0.13, 5], [400, 46, 0.08, -4]),
      AKTY.slepia([
        [38, 400, 4.2],
        [1236, 622, 5],
        [1262, 330, 3.6],
        [48, 205, 3.4],
        [1337, 634, 5],
        [1403, 365, 4],
        [291, 784, 5],
        [104, 640, 3.6],
        [1480, 130, 3.2]
      ])
    ],
    burza: () => [
      ...(NOC.burza
        ? [
            AKTY.pioruny({
              obr: ["blysk-lewy", "blysk-prawy"],
              hor: 329,
              lat: [1170, 1302],
              przed: [
                [
                  [23, 299],
                  [29, 308],
                  [34, 325],
                  [41, 331],
                  [117, 331],
                  [116, 327],
                  [98, 327],
                  [104, 322],
                  [104, 309],
                  [101, 298],
                  [77, 297],
                  [68, 279],
                  [64, 280],
                  [66, 290],
                  [49, 274],
                  [47, 298]
                ],
                [
                  [1254, 146],
                  [1252, 158],
                  [1249, 168],
                  [1240, 174],
                  [1230, 187],
                  [1233, 204],
                  [1219, 210],
                  [1217, 225],
                  [1230, 232],
                  [1221, 331],
                  [1263, 331],
                  [1267, 231],
                  [1281, 222],
                  [1281, 206],
                  [1267, 203],
                  [1272, 184],
                  [1267, 176],
                  [1256, 168],
                  [1256, 158]
                ]
              ]
            })
          ]
        : []),
      AKTY.latarnia(1250, 202),
      AKTY.bryzgi(
        [1068, 545, 66, 56, 5],
        [1300, 508, 90, 56, 6.5],
        [1428, 490, 70, 42, 8],
        [140, 664, 90, 74, 6],
        [1226, 784, 84, 70, 7],
        [1392, 716, 80, 66, 9]
      ),
      AKTY.kregi(26, 540, 890, "#c4d4e6"),
      AKTY.ulewa()
    ],
    pustynia: () => [
      AKTY.blask(
        [
          [60, 60],
          [260, 40],
          [520, 70],
          [760, 30],
          [1180, 60],
          [1240, 110]
        ],
        "#fff2e0",
        [2, 5],
        12
      )
    ],
    nocne: () => [AKTY.satelita([20, 190])],
    kosmos: () => [AKTY.satelita([15, 190], [12, 28]), AKTY.lampki([1117, 72, 16, "#ff5a4a", 3.2])],
    kosmos2: () => [AKTY.satelita([15, 250], [16, 34])],
    stacja: () => [
      AKTY.satelita([20, 230], [8, 20]),
      AKTY.lampki(
        [1004, 861, 20, "#5ae8ff", 3.4],
        [1062, 846, 20, "#5ae8ff", 4.1],
        [30, 852, 20, "#5ae8ff", 3.7],
        [1010, 415, 9, "#ff6a5a", 2.3],
        [1060, 430, 9, "#ffd24a", 2.9],
        [1040, 410, 9, "#6affb0", 3.7]
      )
    ],
    mars: () => [
      AKTY.wir(120, 560, 300, 86),
      AKTY.wir(1420, 1130, 272, 60),
      AKTY.lampki([1050, 452, 20, "#ffffff", 3.6], [1236, 500, 12, "#ff7a5a", 2.6]),
      AKTY.satelita([15, 60], [20, 44])
    ],
    cyberpunk: () => [
      AKTY.pojazdy(
        [-20, 70, 470, 250, 15, 5, "#5ae8ff"],
        [620, 240, 1620, 30, 21, 4.5, "#ff5ad0"],
        [1620, 130, 980, 270, 17, 4, "#ffe05a"],
        [760, 120, 700, 330, 24, 3, "#ffffff"],
        [1300, 20, 1010, 330, 19, 4, "#6affd8"]
      ),
      AKTY.kregi(14, 420, 890, "#d8f0ff")
    ],
    synthwave: () => [
      AKTY.pojazdy([80, 250, 300, 236, 26, 2.6, "#5af0ff"], [1500, 250, 1240, 238, 30, 2.6, "#ff6ae0"]),
      AKTY.satelita([20, 110], [14, 30])
    ],
    arcade: () => [
      AKTY.blask(
        [
          [1095, 270],
          [30, 260],
          [150, 185],
          [1240, 185],
          [1440, 185],
          [560, 185]
        ],
        "#ffe6ff",
        [0.9, 2.4],
        22
      )
    ],
    night: () => [],
    retro: () => [
      AKTY.blask(
        [
          [1095, 500],
          [62, 860],
          [180, 866],
          [978, 860],
          [1090, 850],
          [50, 540]
        ],
        "#ffffff",
        [0.6, 1.6],
        20
      )
    ],
    szachy: () => [
      AKTY.lampa(760, 420, 720, 420, "#ffb878", 0.1, 46),
      AKTY.blask(
        [
          [1130, 395],
          [1058, 340],
          [70, 300],
          [1140, 610],
          [1105, 790],
          [25, 370]
        ],
        "#fff0d8",
        [1.4, 3.4]
      )
    ],
    felt: () => [
      AKTY.lampa(640, 430, 760, 430, "#fff0c0", 0.1, 52),
      AKTY.blask(
        [
          [1060, 235],
          [1110, 290],
          [1125, 470],
          [1135, 560],
          [80, 330],
          [930, 820],
          [1020, 810],
          [1100, 800]
        ],
        "#fff6dc",
        [1.2, 3]
      )
    ],
    wood: () => [AKTY.lampa(760, 420, 760, 420, "#ffd8a0", 0.08, 30)],
    biblioteka: () => [
      AKTY.blask(
        [
          [1262, 140],
          [1262, 300],
          [1070, 390],
          [155, 410]
        ],
        "#ffe8c0",
        [1.8, 4.4],
        15
      )
    ],
    steampunk: () => (NOC.steampunk ? [AKTY.maszyna({})] : []),
    shire: () => [
      AKTY.motyle(3, [0, 1600], [380, 880], MOT.lato),
      AKTY.ptaki({ n: 5, y: [30, 170], r: [4, 6.5], kol: "#4a5a6a", v: 26, co: [14, 30] })
    ],
    rivendell: () => [AKTY.ptaki({ n: 4, y: [25, 120], r: [5, 8], kol: "#fdf6ea", v: 24, g: 1, co: [12, 30], a: 0.9 })],
    rohan: () => [AKTY.ptaki({ n: 2, y: [40, 170], r: [10, 15], kol: "#3a342c", v: 24, g: 1, co: [12, 30] })],
    gondor: () => [
      AKTY.struzki([134, 617, 37, 5, 34], [134, 652, 63, 9, 78]),
      AKTY.ptaki({ n: 5, y: [40, 190], r: [6, 9], kol: "#fbf8fa", v: 26, g: 1, co: [10, 24], a: 0.92 })
    ],
    ithilien: () => [
      AKTY.motyle(4, [0, 1600], [330, 870], MOT.wiosna),
      AKTY.ptaki({ n: 4, y: [30, 90], r: [4, 6], kol: "#3a4a40", v: 26, co: [16, 34] })
    ],
    przystanie: () => [AKTY.ptaki({ n: 6, y: [60, 190], r: [7, 11], kol: "#fff6ee", v: 24, g: 1, co: [7, 18], a: 0.92 })],
    emynmuil: () => [
      AKTY.mgla("#a8a4cc", [270, 56, 0.15, 7], [440, 70, 0.1, -6], [640, 80, 0.07, 5]),
      AKTY.ptaki({ n: 3, y: [50, 170], r: [8, 12], kol: "#17142a", v: 22, g: 1, co: [14, 32] })
    ],
    bagna: () => [AKTY.mgla("#8fb89a", [300, 50, 0.12, 5], [450, 60, 0.09, -5], [620, 70, 0.07, 4])],
    mordor: () => [AKTY.ptaki({ n: 1, y: [60, 150], r: [24, 32], kol: "#120404", v: 30, g: 1, co: [12, 26], a: 0.92 })],
    isengard: () => [AKTY.ptaki({ n: 9, y: [40, 190], r: [5, 8], kol: "#1a0806", v: 30, co: [12, 28] })],
    moria: () => [
      AKTY.blask(
        [
          [1205, 632],
          [1190, 642],
          [1222, 644],
          [1132, 703],
          [1160, 706]
        ],
        "#ffdf90",
        [1, 2.6],
        15
      ),
      AKTY.mgla("#c86a40", [300, 40, 0.08, 6], [560, 80, 0.05, -5])
    ],
    helmowy: () => [AKTY.kregi(24, 700, 890), AKTY.mgla("#7a86a8", [320, 44, 0.1, 8])],
    szaruga: () => [AKTY.kregi(20, 340, 880), AKTY.mgla("#8a94a8", [290, 46, 0.1, 7])],
    bree: () => [AKTY.mgla("#c8a078", [310, 36, 0.08, 5])],
    grabow: () => [
      AKTY.basen(1213, 549, 162, 56, 84, 1220, 474, 104),
      AKTY.ptaki({ n: 6, y: [14, 60], r: [4, 7], kol: "#55606e", v: 32, co: [8, 20] }),
      AKTY.motyle(2, [0, 1600], [420, 860], MOT.wiosna)
    ],
    niepodleglosc: () => [AKTY.ptaki({ n: 7, y: [30, 120], r: [4, 6.5], kol: "#3a2c3c", v: 28, co: [12, 28] })],
    pociag: () => [
      AKTY.pociag({}, { pasy: [] }),
      ...(NOC.pociag ? [AKTY.zegarek([0, 0, 0, 0, 0, 0])] : []),
      AKTY.blask(
        [
          [1214, 585],
          [70, 585],
          [1232, 742],
          [1373, 470],
          [352, 125],
          [1056, 125]
        ],
        "#ffe6b0",
        [1.6, 4]
      )
    ],
    korytarz: () => [
      AKTY.korytarz({}, {}, {}),
      AKTY.blask(
        [
          [14, 762],
          [318, 572],
          [402, 424],
          [1196, 520],
          [958, 830],
          [1072, 684],
          [770, 104],
          [1052, 64]
        ],
        "#ffe6b0",
        [1.6, 4]
      )
    ],
    jezioro: () => [
      AKTY.mgla("#8fb8d0", [352, 20, 0.12, 5], [366, 30, 0.1, -4], [404, 34, 0.05, 3]),
      AKTY.plusk(900, 335, [8, 430, 120, 620], [60, 400, 200, 560], [1150, 380, 1195, 440], [600, 430, 1000, 690], [1380, 400, 1590, 470])
    ],
    wydmy: () => [
      ...(NOC.wydmy
        ? [
            AKTY.gwiazdozbior("wydmy", WYDMY.u.biegun, WYDMY.u.promien, WYDMY.u.obrot, WYDMY.j, WYDMY.u.yh),
            AKTY.meteory([640, 300], 440, [[1100, 430, 1600, 600]], 8),
            AKTY.karawana(WYDMY)
          ]
        : []),
      AKTY.iskry(WYDMY.ognisko, 16)
    ],
    tundra: () => [
      ...(NOC.tundra
        ? [
            AKTY.gwiazdozbior("tundra", TUNDRA.u.biegun, TUNDRA.u.promien, TUNDRA.u.obrot, TUNDRA.j, TUNDRA.u.yh, {
              dod: AKTY.zorza(TUNDRA.u.zorza),
              lod: { y0: TUNDRA.lod.y0, h: TUNDRA.lod.h, a: 0.72 }
            }),
            AKTY.meteory([720, 240], 390, [[1150, 330, 1360, 600]], 10)
          ]
        : []),
      AKTY.mgla("#a8d8e0", [528, 14, 0.12, 5], [545, 16, 0.08, -4]),
      AKTY.blask(
        [
          [380, 770, 880, 890],
          [20, 790, 340, 890],
          [1180, 600, 1290, 760],
          [1250, 640, 1590, 890]
        ],
        "#e4f4ff",
        [0.6, 1.6],
        15
      )
    ],
    peron: () => [
      ...(NOC.peron
        ? [
            AKTY.gwiazdozbior("peron", PERON.u.biegun, PERON.u.promien, PERON.u.obrot, PERON.j, 500),
            AKTY.meteory(
              [560, 150],
              325,
              [
                [1000, 300, 1600, 600],
                [1380, 170, 1600, 600]
              ],
              9
            ),
            AKTY.zegarek([...PERON.rz.zegar, 14.6, 0, 0, -14.6]),
            AKTY.peron(PERON)
          ]
        : []),
      AKTY.blask(
        [
          [380, 640, 880, 880],
          [20, 770, 340, 890],
          [1100, 620, 1290, 760],
          [1250, 700, 1590, 890]
        ],
        "#e4f0ff",
        [0.6, 1.6],
        15
      )
    ],
    meteory: () => [
      ...(NOC.meteory ? [AKTY.meteory([700, 150], 470, [[1010, 210, 1430, 600]])] : []),
      AKTY.mgla("#8fb4cc", [596, 20, 0.1, 5], [612, 26, 0.07, -4])
    ],
    starylas: () => [AKTY.mgla("#b8c8a0", [300, 50, 0.1, 5], [420, 54, 0.07, -4])],
    starylasnoc: () => [
      starylasNoc(),
      AKTY.mgla("#6f9a8c", [520, 48, 0.1, 5], [588, 52, 0.08, -3]),
      AKTY.slepia(
        [
          [1290, 500, 4],
          [1262, 470, 3.4],
          [232, 470, 3.8],
          [560, 520, 3.4],
          [884, 500, 3.6],
          [1480, 480, 4],
          [430, 480, 3.2]
        ],
        "#e6f08a"
      )
    ],
    fantasy: () => [
      AKTY.motyle(4, [0, 1600], [480, 870], MOT.lato),
      AKTY.ptaki({ n: 4, y: [40, 190], r: [5, 8], kol: "#fdfdff", v: 26, g: 1, co: [10, 24], a: 0.95 }),
      AKTY.blask(
        [
          [1130, 850],
          [1165, 845],
          [1010, 860],
          [1215, 790],
          [1190, 20]
        ],
        "#fff0b0",
        [0.8, 2],
        19
      )
    ],
    lorien: () => [AKTY.mgla("#8ac0e0", [600, 60, 0.08, 5])]
  };
  /* Wyprawa (2.0.0): tło jest tam bohaterem, nie dodatkiem obok planszy, więc ma więcej mgły, ptaków, liści i iskier */
  if (window.WYPRAWA) {
    /* żar: miękkie, nierówno falujące światło ognia */ const zarTla = L => s => {
      L.forEach(([x, y, r, c, a], i) => {
        const m = a * (0.62 + 0.25 * Math.sin(s * 3.1 + i * 1.7) + 0.13 * Math.sin(s * 7.3 + i * 2.9));
        swiatlo(c, x, y, r * (1 + 0.08 * Math.sin(s * 2.3 + i)), r * 0.8, m);
      });
    };
    const D = {
      shire: () => [
        AKTY.motyle(5, [0, 1600], [380, 820], MOT.lato),
        AKTY.ptaki({ n: 7, y: [30, 190], r: [6, 10], kol: "#4a5a6a", v: 34, co: [5, 14] }),
        AKTY.mgla("#fff6d8", [250, 60, 0.07, 9])
      ],
      bree: () => [AKTY.mgla("#c8a078", [330, 50, 0.15, 9], [600, 70, 0.1, -7])],
      rivendell: () => [
        AKTY.ptaki({ n: 6, y: [25, 150], r: [7, 11], kol: "#fdf6ea", v: 32, g: 1, co: [5, 14], a: 0.95 }),
        AKTY.mgla("#ffffff", [520, 60, 0.13, 8], [640, 60, 0.1, -6])
      ],
      moria: () => [
        AKTY.blask(
          [
            [1205, 632],
            [1190, 642],
            [1222, 644],
            [1132, 703],
            [1160, 706]
          ],
          "#ffdf90",
          [0.6, 1.6],
          15
        ),
        AKTY.mgla("#e0763c", [380, 90, 0.26, 26], [600, 110, 0.24, -20]),
        zarTla([
          [330, 570, 150, "#ff8a3a", 0.34],
          [790, 530, 120, "#ff4a20", 0.34],
          [1215, 445, 150, "#ff9a40", 0.36],
          [54, 555, 170, "#ff8a3a", 0.4]
        ])
      ],
      lorien: () => [AKTY.mgla("#8ac0e0", [420, 70, 0.12, 8], [620, 70, 0.16, -6])],
      emynmuil: () => [
        AKTY.mgla("#ffe2bd", [400, 80, 0.3, 30], [500, 90, 0.28, -24], [610, 100, 0.2, 18]),
        AKTY.ptaki({ n: 5, y: [70, 240], r: [9, 15], kol: "#2a1a24", v: 32, g: 1, co: [4, 12] })
      ],
      bagna: () => [AKTY.mgla("#a8d8cc", [400, 60, 0.18, 10], [500, 70, 0.16, -8], [660, 90, 0.1, 6])],
      ithilien: () => [
        AKTY.motyle(7, [0, 1600], [330, 830], MOT.wiosna),
        AKTY.ptaki({ n: 6, y: [30, 130], r: [6, 10], kol: "#3a4a40", v: 34, co: [5, 14] }),
        AKTY.mgla("#ffffff", [440, 60, 0.14, 16]),
        AKTY.blask(
          [
            [900, 520],
            [940, 470],
            [980, 560],
            [860, 590],
            [1010, 610]
          ],
          "#ffffff",
          [0.8, 2.2],
          16
        )
      ],
      mordor: () => [
        AKTY.ptaki({ n: 1, y: [60, 170], r: [26, 36], kol: "#120404", v: 44, g: 1, co: [6, 14], a: 0.92 }),
        zarTla([
          [633, 345, 150, "#ff6a24", 0.36],
          [640, 250, 300, "#c8281a", 0.24]
        ]),
        AKTY.mgla("#ff5a28", [190, 90, 0.13, 16], [470, 60, 0.17, 14], [620, 80, 0.12, -10])
      ]
    };
    for (const k in D) AKT[k] = D[k];
    Object.assign(FXT, {
      shire: [
        ["dym", 6],
        ["pyl", 34, ["#ffffff", "#fff0b0"]]
      ],
      bree: [
        ["dym", 2],
        ["deszcz", 90]
      ],
      rivendell: [["liscie", 22, JL]],
      moria: [
        ["iskry", 30],
        ["pyl", 16, ["#ffcf90"]]
      ],
      lorien: [
        ["ogniki", 30, ["#c8ecff"]],
        ["liscie", 18, ["#f2c43a", "#e0a820"]]
      ],
      emynmuil: [["pyl", 30, ["#ffe2b8"]]],
      bagna: [["bledne"], ["ogniki", 16, ["#a8ffe0"]]],
      ithilien: [
        ["pyl", 24, ["#ffffff"]],
        ["platki", 9, R]
      ],
      mordor: [["iskry", 70]],
      przystanie: [["pyl", 16, ["#fff2d0"]]]
    });
  }
  let akty = [];
  function aktyRys(s, dt) {
    if (!akty.length) return;
    X.setTransform(skala.k, 0, 0, skala.k, skala.x, skala.y);
    for (const a of akty) {
      X.globalAlpha = 1;
      a(s, dt);
      X.globalCompositeOperation = "source-over";
    }
    X.setTransform(1, 0, 0, 1, 0, 0);
  }
  /* ---- życie na planszy (płótno między planszą a polami, współrzędne w promilach planszy) ---- */
  const PZ = {},
    PZB = {},
    NR = [
      [118, 118],
      [882, 118],
      [882, 882],
      [118, 882]
    ];
  let plz = null,
    plzT = "",
    plzK = 0,
    plzE = [],
    plzN = 0;
  /* świecące części planszy wycięte z jej obrazka (lawa, neony): trzy plamy, każda pulsuje we własnym rytmie */
  function zarPl(prog, moc, T = 0.5) {
    let W3 = null;
    const im = p3.querySelector(".p3a");
    (async () => {
      try {
        await im.decode();
        const n = 640,
          o = document.createElement("canvas");
        o.width = o.height = n;
        const g = o.getContext("2d", { willReadFrequently: true });
        g.drawImage(im, 0, 0, n, n);
        const d = g.getImageData(0, 0, n, n),
          L = [0, 1, 2].map(() => new ImageData(n, n)),
          f = [los(0, 6), los(0, 6), los(0, 6)];
        for (let i = 0; i < d.data.length; i += 4) {
          const r = d.data[i],
            b = d.data[i + 2],
            q = d.data[i + 1],
            a = d.data[i + 3] > 200 ? prog(r / 255, q / 255, b / 255) : 0;
          if (a <= 0.02) continue;
          const x = ((i / 4) % n) / n,
            y = ((i / 4 / n) | 0) / n;
          let w = [0, 1, 2].map(k => Math.max(0.02, 0.5 + 0.5 * Math.sin(x * (5 + k * 2) + f[k] + k * 2.1) * Math.cos(y * (6 - k) + f[(k + 1) % 3]))),
            s = w[0] + w[1] + w[2];
          for (let k = 0; k < 3; k++) {
            const e = L[k].data;
            e[i] = Math.min(255, r * 1.15 + 50);
            e[i + 1] = Math.min(255, q * 1.15 + 50);
            e[i + 2] = Math.min(255, b * 1.15 + 40);
            e[i + 3] = (255 * Math.min(1, a) * w[k]) / s;
          }
        }
        W3 = L.map(l => {
          const c = document.createElement("canvas"),
            h = document.createElement("canvas");
          c.width = c.height = n;
          c.getContext("2d").putImageData(l, 0, 0);
          h.width = h.height = n / 4;
          const z = h.getContext("2d");
          z.imageSmoothingQuality = "high";
          z.drawImage(c, 0, 0, n / 4, n / 4);
          return [c, h];
        });
      } catch (e) {}
    })();
    return s => {
      if (!W3) return;
      W3.forEach(([c, h], k) => {
        const a = moc * (0.5 + 0.5 * Math.sin(s * T * (1 + 0.23 * k) + k * 2.1));
        X.globalAlpha = a;
        X.drawImage(c, 0, 0, 1000, 1000);
        X.globalAlpha = Math.min(1, a * 1.2);
        X.drawImage(h, 0, 0, 1000, 1000);
      });
    };
  }
  const PLA = {
    lampki(P, K, r = 15) {
      return s =>
        P.forEach(([x, y], i) =>
          swiatlo(K[i % K.length], x, y, r, r, 0.12 + 0.78 * Math.pow(0.5 + 0.5 * Math.sin(s * (0.7 + ((i * 0.37) % 1) * 0.9) + i * 2.4), 2))
        );
    },
    bieg(P, c, r = 17) {
      const n = P.length;
      return s => P.forEach(([x, y], i) => swiatlo(c, x, y, r, r, 0.1 + 0.8 * Math.pow(0.5 + 0.5 * Math.cos(TAU * ((i / n) * 8 - s * 0.16)), 3)));
    },
    gwiazdy(P, c = "#ffffff") {
      return s =>
        P.forEach(([x, y], i) => swiatlo(c, x, y, 7, 7, 0.95 * Math.pow(Math.max(0, Math.sin(s * (0.35 + ((i * 0.53) % 1) * 0.5) + i * 1.9)), 2)));
    },
    rogi(K, r = 70, m = 0.3, T = 0.6, P = NR) {
      return s => P.forEach(([x, y], i) => swiatlo(K[i % K.length], x, y, r, r, m * (0.62 + 0.38 * Math.sin(s * T + i * 1.7))));
    },
    swiece(P) {
      return s =>
        P.forEach(([x, y, c], i) => {
          const q = 0.62 + 0.2 * Math.sin(s * 2.1 + i * 3) + 0.18 * Math.sin(s * 5.3 + i * 1.3) * Math.sin(s * 0.7 + i);
          swiatlo(c, x, y, 34, 34, 0.55 * q);
          swiatlo("#fff4d0", x, y, 10, 10, 0.7 * q);
        });
    },
    /* cienie liści albo chmur przesuwające się po planszy */
    cienie(kol, moc, gest = 70, r = [26, 60], v = 1) {
      const n = 256,
        mk = z => {
          const o = document.createElement("canvas");
          o.width = o.height = n;
          const g = o.getContext("2d");
          for (let i = 0; i < gest; i++) {
            const x = los(0, n),
              y = los(0, n),
              R = los(r[0], r[1]) / 4.2,
              a = los(0, 3);
            for (const dx of [-n, 0, n])
              for (const dy of [-n, 0, n]) {
                g.save();
                g.translate(x + dx, y + dy);
                g.rotate(a);
                g.scale(1, z);
                const d = g.createRadialGradient(0, 0, 0, 0, 0, R);
                d.addColorStop(0, kol + "cc");
                d.addColorStop(0.55, kol + "88");
                d.addColorStop(1, kol + "00");
                g.fillStyle = d;
                g.fillRect(-R, -R, 2 * R, 2 * R);
                g.restore();
              }
          }
          return o;
        },
        A = [mk(0.45), mk(0.6)];
      return s => {
        X.save();
        X.beginPath();
        X.rect(48, 48, 904, 904);
        X.clip();
        A.forEach((o, k) => {
          X.globalAlpha = moc;
          const q = 1050,
            x = Math.sin(s * (0.1 + 0.03 * k) * v + k * 2) * 62 + s * 2.2 * v * (k ? 1 : 0.6),
            y = Math.cos(s * (0.08 + 0.03 * k) * v + k) * 34;
          for (let i = -1; i < 2; i++) X.drawImage(o, (((x % q) + q) % q) + (i - 1) * q + 30, y - 25, q, q);
          X.globalAlpha = moc;
        });
        X.restore();
      };
    },
    /* deszcz pada na planszę: drobne kręgi i odpryski (pod polami, więc nie zasłaniają gry) */
    /* kolejka jeździ powoli po torze ułożonym w ramie planszy („Stacyjka w lesie”); wymiary toru: TOR w plansza_motywy.py, obrazki z arkusza kraj-peron (34 px na jednostkę) */
    kolejka(P, c = 28.05, r = 3.1) {
      let A = null;
      obrazek("kraj-peron")
        .then(i => (A = i))
        .catch(() => {});
      const h = c - r,
        q = 1000 / 59,
        L = 2 * h + (TAU * r) / 4,
        O = [],
        xy = u => {
          u = ((u % (4 * L)) + 4 * L) % (4 * L);
          const k = Math.floor(u / L),
            v = u - k * L;
          let x, y, a;
          if (v < h) {
            x = v;
            y = -c;
            a = 0;
          } else if (v < h + (TAU * r) / 4) {
            a = (v - h) / r;
            x = h + r * Math.sin(a);
            y = -h - r * Math.cos(a);
          } else {
            x = c;
            y = v - h - (TAU * r) / 4 - h;
            a = TAU / 4;
          }
          for (let i = 0; i < k; i++) [x, y] = [-y, x];
          return [500 + x * q, 500 + y * q, a + (k * TAU) / 4];
        };
      let u = los(0, 4 * L),
        n = 0;
      return (s, dt) => {
        if (!A) return;
        u += 1.5 * dt;
        n -= dt;
        const S = [
          ["mini0", 0],
          ["mini1", 4.55],
          ["mini1", 8.4],
          ["mini2", 12.25]
        ];
        X.globalCompositeOperation = "lighter";
        {
          const [x, y, a] = xy(u + 3.6);
          swiatlo("#ffe0a0", x, y, 40, 40, 0.42);
        }
        for (const [, d] of S.slice(1)) {
          const [x, y, a] = xy(u - d);
          X.save();
          X.translate(x, y);
          X.rotate(a);
          swiatlo("#ffa850", 0, -9, 34, 15, 0.36);
          swiatlo("#ffa850", 0, 9, 34, 15, 0.36);
          X.restore();
        }
        X.globalCompositeOperation = "source-over";
        for (const [k, d] of S) {
          const e = P[k],
            w = (e[2] / 34) * q,
            g = (e[3] / 34) * q,
            [x0, y0] = xy(u - d - 1.25),
            [x1, y1] = xy(u - d + 1.25);
          X.save();
          X.translate((x0 + x1) / 2, (y0 + y1) / 2);
          X.rotate(Math.atan2(y1 - y0, x1 - x0));
          X.globalAlpha = 0.42;
          X.fillStyle = "#04080e";
          X.fillRect(-w * 0.47 + 2.5, -g * 0.4 + 3.5, w * 0.94, g * 0.84);
          X.globalAlpha = 1;
          X.drawImage(A, e[0], e[1], e[2], e[3], -w / 2, -g / 2, w, g);
          X.restore();
        }
        if (n < 0) {
          n = 0.42;
          const [x, y] = xy(u + 1.86);
          O.push([x, y, 0, los(0, TAU), "para" + ((Math.random() * 3) | 0)]);
        }
        for (let i = O.length; i--;) {
          const o = O[i];
          o[2] += dt / 2.6;
          if (o[2] > 1) {
            O.splice(i, 1);
            continue;
          }
          const e = P[o[4]],
            R = 4 + 15 * Math.sqrt(o[2]);
          X.globalAlpha = 0.62 * (1 - o[2]) * Math.min(1, o[2] * 9);
          X.save();
          X.translate(o[0] + o[2] * 5, o[1] - o[2] * 9);
          X.rotate(o[3] + o[2]);
          X.drawImage(A, e[0], e[1], e[2], e[3], -R, -R, 2 * R, 2 * R);
          X.restore();
        }
        X.globalAlpha = 1;
      };
    },
    krople(n, c = "#dbe8f8") {
      const K = Array.from({ length: n }, () => [los(60, 940), los(60, 940), -los(0, 0.9), los(6, 15)]);
      return (s, dt) => {
        X.strokeStyle = X.fillStyle = c;
        for (const k of K) {
          k[2] += dt * 1.9;
          const t = k[2];
          if (t < 0) continue;
          if (t > 1) {
            k[0] = los(60, 940);
            k[1] = los(60, 940);
            k[2] = -los(0, 0.8);
            k[3] = los(6, 15);
            continue;
          }
          X.globalAlpha = 0.42 * (1 - t);
          X.lineWidth = 1.5 * (1 - t * 0.6);
          X.beginPath();
          X.arc(k[0], k[1], 1 + k[3] * t, 0, 7);
          X.stroke();
          if (t < 0.3) {
            X.globalAlpha = 0.55 * (1 - t / 0.3);
            X.beginPath();
            for (let i = 0; i < 4; i++) {
              const a = k[3] + i * 1.7,
                r = (k[3] * 0.75 * t) / 0.3;
              X.moveTo(k[0] + Math.cos(a) * r + 1.1, k[1] + Math.sin(a) * r);
              X.arc(k[0] + Math.cos(a) * r, k[1] + Math.sin(a) * r, 1.1, 0, 7);
            }
            X.fill();
          }
        }
      };
    },
    /* błysk pioruna rozjaśnia całą planszę razem z ramą */
    odblask(c, m) {
      let o = null;
      const im = p3.querySelector(".p3a");
      im.decode()
        .then(() => {
          o = document.createElement("canvas");
          o.width = o.height = 500;
          const g = o.getContext("2d");
          g.drawImage(im, 0, 0, 500, 500);
          g.globalCompositeOperation = "source-in";
          g.fillStyle = c;
          g.fillRect(0, 0, 500, 500);
        })
        .catch(() => {});
      return () => {
        if (o && BU.bl > 0.02) {
          X.globalAlpha = m * BU.bl;
          X.drawImage(o, 0, 0, 1000, 1000);
        }
      };
    },
    zeby() {
      let im = null;
      im3("zeby-" + TBL)
        .then(i => (im = i))
        .catch(() => {});
      return s => {
        if (!im) return;
        const u = 1 / 1.28;
        for (const [x, y, w, a, b] of PZB.p) X.drawImage(im, x, y, w, w, a * u, b * u, w * u, w * u);
        for (const [x, y, r, a, b, q, w, f] of PZB.k) {
          X.save();
          X.translate(x * u, y * u);
          X.rotate(f + s * 0.16 * w);
          X.drawImage(im, a, b, q, q, -r * u, -r * u, 2 * r * u, 2 * r * u);
          X.restore();
        }
      };
    }
  };
  const lawa = (r, g, b) => gl3(0.55, 0.85, r) * gl3(0.22, 0.45, r - b),
    neony = (r, g, b) => {
      const M = Math.max(r, g, b),
        m = Math.min(r, g, b);
      return gl3(0.62, 0.9, M) * gl3(0.25, 0.5, M - m);
    },
    zlRogi = [
      [70, 70, 190, 190],
      [810, 70, 930, 190],
      [810, 810, 930, 930],
      [70, 810, 190, 930]
    ],
    LIS = "#0c2408";
  const PLE = {
    swieta: () => [
      PLA.lampki(PZ.swieta, ["#ffe9a8", "#ffd27a", "#fff4d8"]),
      AKTY.blask(
        [
          [90, 72],
          [70, 95],
          [880, 90],
          [905, 115],
          [895, 905],
          [75, 890]
        ],
        "#fff0d0",
        [1.4, 3.6],
        26
      )
    ],
    jarmark: () => [PLA.lampki(PZ.jarmark, ["#ffe9a8", "#ffcf70", "#fff4d8"])],
    mikolajki: () => [AKTY.blask(zlRogi, "#fff4e0", [1, 2.6], 26)],
    karnawal: () => [PLA.bieg(PZ.karnawal, "#ffe9a0"), AKTY.blask(zlRogi, "#ffffff", [1.2, 3], 24)],
    teleturniej: () => [PLA.bieg(PZ.teleturniej, "#ffe9a0"), AKTY.blask(zlRogi, "#fff0b0", [1.2, 3], 26)],
    sylwester: () => [PLA.gwiazdy(PZ.sylwester, "#fff2c8"), AKTY.blask(zlRogi, "#fff0c0", [0.8, 2.2], 28)],
    kosmos: () => [PLA.gwiazdy(PZ.kosmos)],
    kosmos2: () => [PLA.gwiazdy(PZ.kosmos2)],
    nocne: () => [PLA.gwiazdy(PZ.nocne), AKTY.blask(zlRogi, "#fff4c8", [1.6, 4], 22)],
    kupala: () => [PLA.gwiazdy(PZ.kupala)],
    lorien: () => [PLA.gwiazdy(PZ.lorien, "#d8f4ff"), PLA.cienie("#041a18", 0.1, 60)],
    mordor: () => [zarPl(lawa, 0.62, 0.55)],
    czarnadziura: () => [zarPl(lawa, 0.55, 0.5)],
    isengard: () => [zarPl(lawa, 0.5, 0.6), PLA.zeby()],
    steampunk: () => [PLA.zeby(), AKTY.blask(zlRogi, "#ffe6b0", [2, 5], 22)],
    night: () => [zarPl(neony, 0.6, 0.8)],
    arcade: () => [zarPl(neony, 0.6, 0.9)],
    synthwave: () => [zarPl(neony, 0.6, 0.8)],
    cyberpunk: () => [zarPl(neony, 0.6, 1)],
    stacja: () => [zarPl(neony, 0.55, 0.7)],
    las: () => [PLA.rogi(["#6affa8", "#5affd8"], 78, 0.34)],
    puszcza: () => [PLA.rogi(["#5affd8", "#8aff7a"], 82, 0.38)],
    bagna: () => [PLA.rogi(["#a8ffb0"], 78, 0.3)],
    moria: () => [PLA.rogi(["#7ad8ff"], 62, 0.42, 0.5)],
    zorza: () => [PLA.rogi(["#5affc0", "#b08aff"], 80, 0.34, 0.55), AKTY.blask([[80, 80, 920, 920]], "#ffffff", [0.7, 1.8], 16)],
    zima: () => [AKTY.blask([[70, 70, 930, 930]], "#ffffff", [0.4, 1.1], 18)],
    gory: () => [AKTY.blask([[70, 70, 930, 930]], "#ffffff", [0.5, 1.3], 17)],
    zaduszki: () => [PLA.swiece(plSwiece())],
    biblioteka: () => [AKTY.blask(zlRogi, "#ffe8b8", [1.4, 3.6], 22)],
    wood: () => [AKTY.blask(zlRogi, "#ffe8c8", [1.4, 3.6], 22)],
    pustynia: () => [AKTY.blask(zlRogi, "#fff2c0", [1.4, 3.6], 22), PLA.cienie("#5a2a08", 0.05, 26, [90, 170], 0.7)],
    szachy: () => [AKTY.blask(zlRogi, "#ffe8b8", [1.6, 4], 22)],
    felt: () => [AKTY.blask(zlRogi, "#ffffff", [1.6, 4], 22)],
    bree: () => [AKTY.blask(zlRogi, "#ffe0a0", [1.4, 3.6], 24)],
    helmowy: () => [AKTY.blask(zlRogi, "#f0f4ff", [1.6, 4], 24)],
    rohan: () => [AKTY.blask(zlRogi, "#fff0c0", [1.8, 4.4], 22), PLA.cienie("#10240a", 0.09, 14, [150, 260], 0.8)],
    burza: () => [PLA.krople(46), PLA.cienie("#04080f", 0.1, 14, [150, 260], 1), PLA.odblask("#cddaff", 0.24)],
    gondor: () => [AKTY.blask(zlRogi, "#ffffff", [1.8, 4.4], 22), PLA.cienie("#3a3450", 0.07, 14, [150, 260], 0.8)],
    rivendell: () => [AKTY.blask(zlRogi, "#cfe4ff", [1.8, 4.4], 22), PLA.cienie("#4a2a10", 0.06, 60)],
    przystanie: () => [AKTY.blask(zlRogi, "#fff0e4", [1.6, 4], 22), PLA.cienie("#1a1a48", 0.06, 16, [130, 230], 0.8)],
    wydmy: () => [
      AKTY.blask(
        [
          [30, 30, 970, 60],
          [30, 940, 970, 970],
          [30, 60, 60, 940],
          [940, 60, 970, 940],
          [70, 70, 190, 190],
          [810, 810, 930, 930]
        ],
        "#ffe8b0",
        [1.4, 3.6],
        26
      ),
      PLA.cienie("#1a0e08", 0.1, 14, [150, 260], 0.7)
    ],
    tundra: () => [AKTY.blask(zlRogi, "#eaf6ff", [2, 4.6], 22), AKTY.blask([[90, 90, 910, 910]], "#e0f4ff", [0.9, 2.2], 12)],
    peron: () => [PLA.kolejka(PERON.p), AKTY.blask(zlRogi, "#ffe8b0", [1.4, 3.6], 22)],
    pociag: () => [AKTY.blask(zlRogi, "#ffe2a8", [1.6, 4], 24)],
    korytarz: () => [AKTY.blask(zlRogi, "#ffe2a8", [1.6, 4], 24)],
    starylasnoc: () => [AKTY.blask(zlRogi, "#cfe8ff", [2.2, 5.5], 20), PLA.cienie("#020810", 0.13, 64)],
    starylas: () => [AKTY.blask(zlRogi, "#ffe6b0", [2, 5], 20), PLA.cienie("#141a06", 0.09, 60)],
    jezioro: () => [PLA.krople(7, "#dcecff"), AKTY.blask(zlRogi, "#eaf4ff", [2, 4.6], 22)],
    meteory: () => [
      AKTY.blask(
        [
          [95, 95],
          [905, 95],
          [95, 905],
          [905, 905]
        ],
        "#ffe6a0",
        [1.2, 3],
        30
      ),
      AKTY.blask([[90, 90, 910, 910]], "#fff6dc", [0.9, 2.2], 13)
    ],
    fantasy: () => [AKTY.blask(zlRogi, "#fff2b0", [0.6, 1.7], 28)],
    niepodleglosc: () => [AKTY.blask(zlRogi, "#ffffff", [2, 5], 22)],
    walentynki: () => [AKTY.blask([[70, 70, 930, 930]], "#fff0f4", [0.9, 2.4], 17)],
    halloween: () => [
      PLA.rogi(["#ff9a3a"], 84, 0.34, 1.1, [
        [882, 882],
        [118, 882]
      ]),
      PLA.cienie("#0a0414", 0.12, 14, [150, 260], 0.8)
    ],
    plaza: () => [PLA.cienie("#4a3208", 0.075, 54, [40, 90], 1), AKTY.blask([[70, 70, 930, 930]], "#ffffff", [1.2, 3], 15)],
    lato: () => [PLA.cienie("#6a3a04", 0.07, 62)],
    wiosna: () => [PLA.cienie(LIS, 0.075, 66)],
    marzanna: () => [PLA.cienie(LIS, 0.075, 60)],
    wielkanoc: () => [PLA.cienie("#4a3a10", 0.07, 66)],
    shire: () => [PLA.cienie(LIS, 0.085, 66)],
    ithilien: () => [PLA.cienie(LIS, 0.1, 66)],
    grabow: () => [PLA.cienie("#2a0804", 0.08, 60)],
    jesien: () => [PLA.cienie("#200a02", 0.09, 66)],
    szaruga: () => [PLA.cienie("#05080e", 0.11, 14, [150, 260], 1)],
    emynmuil: () => [PLA.cienie("#08061a", 0.12, 14, [150, 260], 1)],
    mars: () => [PLA.cienie("#2a0a02", 0.08, 16, [130, 240], 1.2)]
  };
  function plSwiece() {
    return [
      [198, 152, "#ffd070"],
      [152, 196, "#ff7060"]
    ].flatMap(([x, y, c]) => [
      [x, y, c],
      [1000 - y, x, c],
      [1000 - x, 1000 - y, c],
      [y, 1000 - x, c]
    ]);
  }
  function plzStart(t) {
    if (plz) plz.getContext("2d").clearRect(0, 0, 1000, 1000);
    plzE = [];
    plzT = "";
    if (window.LEKKO || !stg || !PLE[t] || !RUCH || CICHO || !PL["plansza-" + t]) return;
    plzT = t;
  }
  function plzRys(s, dt) {
    plzN += dt;
    if (!plzT || plzN < 0.055 || mam3 != plzT || !document.body.classList.contains("p3") || !document.body.classList.contains("ingame")) return;
    const d = Math.min(0.12, plzN);
    plzN = 0;
    if (!plz) {
      plz = document.createElement("canvas");
      plz.className = "p3z";
      plz.width = plz.height = 1000;
      p3.querySelector(".p3a").after(plz);
    }
    if (!plzE.length) plzE = PLE[plzT]();
    const x0 = X,
      Q0 = Q;
    X = plz.getContext("2d");
    Q = 1;
    X.setTransform(1, 0, 0, 1, 0, 0);
    X.globalAlpha = 1;
    X.clearRect(0, 0, 1000, 1000);
    try {
      for (const e of plzE) {
        X.globalAlpha = 1;
        e(s, d);
        X.globalCompositeOperation = "source-over";
      }
    } finally {
      X = x0;
      Q = Q0;
    }
  }
  /* ===== ŻYWY LAS („Stary Las nocą”, 3.44.1). Własne płótno WebGL nad niebem: migoczące gwiazdy, a na nich cały obraz lasu z prześwitami, rozpięty na siatce z kośćmi
    (pnie i konary uginają się bardzo powoli i o kilka pikseli), ulistnione gałęzie na konarach, drżenie liści i sowa. Atlas kraj-<motyw>.webp i dane robi grafika/starylasnoc/.
    Jakub: ruch ma być ledwo zauważalny, las stary, gęsty i zielony. Jednostki: 1600×900 obrazka tła. ===== */
  const LAS = null;
  let lasS = null,
    lasNie = false;
  const lp = (a, b, t) => a + (b - a) * t;
  function lasStop() {
    if (lasS) {
      lasS.on = 0;
      lasS.cl.classList.remove("on");
    }
  }
  function zywyLas(mot, J, o) {
    const pusty = () => {},
      cl = document.createElement("canvas");
    if (!J || !J.r || !NOC[mot]) return pusty;
    const VS1 =
        "attribute vec2 p,u;attribute vec4 m;attribute vec3 b;varying vec2 v;varying vec4 k;varying vec3 q;void main(){v=u;k=m;q=b;gl_Position=vec4(p.x/800.-1.,1.-p.y/450.,0.,1.);}",
      FS1 =
        "#ifdef GL_FRAGMENT_PRECISION_HIGH\nprecision highp float;\n#else\nprecision mediump float;\n#endif\nuniform sampler2D T;uniform vec4 t;varying vec2 v;varying vec4 k;varying vec3 q;void main(){vec2 o=vec2(sin(t.x+v.x*230.+v.y*90.)+.6*sin(t.y-v.x*120.+v.y*170.),sin(t.z+v.x*150.-v.y*140.))*q.z*t.w;vec4 c=texture2D(T,v+o);gl_FragColor=vec4(mix(c.rgb*q.x,k.rgb*c.a,k.a),c.a)*q.y;}",
      VS2 =
        "attribute vec4 g;attribute vec4 h;uniform float t,a,D;uniform vec3 B;varying vec3 k;varying float w;void main(){float an=g.y-a;vec2 p=B.xy+g.x*vec2(cos(an),sin(an));float z=.5+.5*sin(t*h.x+h.y),z2=.5+.5*sin(t*h.x*2.7+h.y*3.);float j=mix(1.-h.w,1.,z*z*(3.-2.*z))+h.w*.55*pow(z2,7.);j*=g.z*(1.-smoothstep(B.z-190.,B.z,p.y));gl_Position=vec4(p.x/800.-1.,1.-p.y/450.,0.,1.);gl_PointSize=g.w*D*(.72+.42*j);w=step(9.,g.w);k=mix(vec3(.80,.89,1.),vec3(1.,.87,.70),h.z)*j;}",
      FS2 =
        "precision mediump float;varying vec3 k;varying float w;void main(){vec2 d=gl_PointCoord*2.-1.;float r=dot(d,d);if(r>1.)discard;float s=exp(-r*(w>.5?26.:4.5))+w*(.20*exp(-r*5.)+.55*(exp(-abs(d.x)*34.-abs(d.y)*4.6)+exp(-abs(d.y)*34.-abs(d.x)*4.6)))*(1.-r);gl_FragColor=vec4(k*s,0.);}";
    let S = lasS;
    if (!S || !S.gl) {
      let gl = null;
      try {
        cl.setAttribute("aria-hidden", "true");
        gl = cl.getContext("webgl", {
          alpha: true,
          premultipliedAlpha: true,
          antialias: false,
          depth: false,
          stencil: false,
          powerPreference: "low-power"
        });
        if (!gl) throw 0;
        const pr = (a, b, L) => {
          const p = gl.createProgram();
          for (const [k, x] of [
            [gl.VERTEX_SHADER, a],
            [gl.FRAGMENT_SHADER, b]
          ]) {
            const s = gl.createShader(k);
            gl.shaderSource(s, x);
            gl.compileShader(s);
            if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw gl.getShaderInfoLog(s);
            gl.attachShader(p, s);
          }
          L.forEach((n, i) => gl.bindAttribLocation(p, i, n));
          gl.linkProgram(p);
          if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw 1;
          return p;
        };
        S = {
          cl,
          gl,
          p1: pr(VS1, FS1, ["p", "u", "m", "b"]),
          p2: pr(VS2, FS2, ["g", "h"]),
          vb: gl.createBuffer(),
          ib: gl.createBuffer(),
          sb: gl.createBuffer(),
          tx: gl.createTexture(),
          ma: "",
          on: 0
        };
        const U = (p, L) => {
          const u = {};
          for (const n of L) u[n] = gl.getUniformLocation(p, n);
          return u;
        };
        S.u1 = U(S.p1, ["t"]);
        S.u2 = U(S.p2, ["t", "a", "D", "B"]);
        GL.after(cl);
        cl.addEventListener("webglcontextlost", () => {
          S.gl = null;
        });
        lasS = S;
      } catch (e) {
        S = null;
      }
    }
    /* bez WebGL albo na za wolnym komputerze: nieruchomy obraz tego samego lasu */
    const stoi = () => {
      lasNie = true;
      delete NOC[mot];
      lasStop();
      setTimeout(() => {
        if (teraz == mot) {
          teraz = "";
          ustaw();
        }
      }, 0);
      return pusty;
    };
    if (!S) return stoi();
    const gl = S.gl,
      G = S.cl,
      WA = J.w[0],
      HA = J.w[1];
    S.on = 1;
    if (S.ma != mot)
      obrazek("kraj-" + mot)
        .then(i => {
          if (!S.gl) return;
          const m = gl.getParameter(gl.MAX_TEXTURE_SIZE),
            z = Math.min(1, m / WA, window.LEKKO ? 0.6 : 1);
          let q = i;
          if (z < 1) {
            q = document.createElement("canvas");
            q.width = (WA * z) | 0;
            q.height = (HA * z) | 0;
            q.getContext("2d").drawImage(i, 0, 0, q.width, q.height);
          }
          gl.bindTexture(gl.TEXTURE_2D, S.tx);
          gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
          gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
          gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, q);
          for (const [a, b] of [
            [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE],
            [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE],
            [gl.TEXTURE_MIN_FILTER, gl.LINEAR],
            [gl.TEXTURE_MAG_FILTER, gl.LINEAR]
          ])
            gl.texParameteri(gl.TEXTURE_2D, a, b);
          S.ma = mot;
        })
        .catch(() => {
          S.zle = 1;
        });
    /* ---- gwiazdy: [promień od bieguna, kąt, jasność, wielkość], [tempo migotania, faza, ciepło, głębokość migotania] ---- */
    const [bx, by] = o.biegun,
      GW = [],
      ile = window.LEKKO ? 0.55 : 1;
    for (let i = 0; i < 2600 * ile; i++) {
      const x = los(-120, 1720),
        y = los(-160, o.yh),
        d = x - bx,
        e = y - by,
        r = Math.random(),
        du = r > 0.972,
        sr = r > 0.86;
      let q = 0.32 + 0.5 * Math.random() ** 2;
      /* gęściej w Drodze Mlecznej */ if (!sr) {
        const v = -(x - 760) * Math.sin(-0.663) + (y - 120) * Math.cos(-0.663);
        if (Math.random() > 0.42 + 0.58 * Math.exp((-v * v) / 16000)) continue;
      }
      GW.push(
        Math.hypot(d, e),
        Math.atan2(e, d),
        du ? los(0.75, 1) : sr ? los(0.68, 1.05) : q,
        du ? los(16, 27) : sr ? los(3.9, 6.4) : los(1.9, 3.1),
        du ? los(0.4, 0.85) : los(0.35, 1.3),
        los(0, TAU),
        Math.random() < 0.22 ? 1 : 0,
        du ? los(0.62, 0.85) : sr ? los(0.55, 0.9) : los(0.25, 0.8)
      );
    }
    gl.bindBuffer(gl.ARRAY_BUFFER, S.sb);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(GW), gl.STATIC_DRAW);
    const NG = GW.length / 8;
    /* ---- siatka obrazu: na wierzchołek 4 kości z wagami, ile zwisającej wierzby i ile liści ---- */
    const O = J.o,
      I = [],
      [nx, ny] = O.n,
      NV = (nx + 1) * (ny + 1),
      wg = Uint8Array.from(atob(O.w), c => c.charCodeAt(0)),
      K = O.k.map(k => ({ p: k[0], x: k[1], y: k[2], a: 0, dx: 0, c: 1, s: 0, tx: 0, ty: 0 })),
      L = {};
    for (let j = 0; j < ny; j++)
      for (let i = 0; i < nx; i++) {
        const a = j * (nx + 1) + i;
        I.push(a, a + 1, a + nx + 1, a + 1, a + nx + 2, a + nx + 1);
      }
    for (const c in O.c)
      L[c] = {
        b: O.c[c],
        a: 0,
        z: 0,
        cel: 0,
        t: los(-9, 0),
        T: 1,
        f: los(0, TAU),
        w: los(0.85, 1.2),
        pn: !!o.pnie[c],
        P: o.poza[c] || 0,
        dx: 0,
        d0: 0,
        d1: 0,
        dt: los(-30, 0),
        dT: 1
      };
    /* gałęzie: [wycinek, x, y zawiasu, wielkość, obrót, odbicie, jasność, mgła, konar] */
    const GX = 5,
      GY = 4;
    let nV = NV;
    const GA = J.g.map((g, i) => {
      const r = J.r["g" + g[0]],
        w = r[2] * g[3],
        h = r[3] * g[3],
        a = { g, r, w, h, v0: nV, f: los(0, TAU), q: los(0.8, 1.2), f2: los(0, TAU), b: -1 };
      if (g[8]) {
        let m = 1e9;
        for (const b of O.c[g[8]]) {
          const k = O.k[b],
            d = Math.hypot(k[1] - g[1], k[2] - g[2]);
          if (d < m) {
            m = d;
            a.b = b;
          }
        }
      }
      for (let y = 0; y < GY; y++)
        for (let x = 0; x < GX; x++) {
          const k = nV + y * (GX + 1) + x;
          I.push(k, k + 1, k + GX + 1, k + 1, k + GX + 2, k + GX + 1);
        }
      nV += (GX + 1) * (GY + 1);
      return a;
    });
    const sw = { v0: nV, t: los(3, 6), mr: 0, st: 0, ob: 0, cel: 0 };
    I.push(nV, nV + 1, nV + 2, nV + 1, nV + 3, nV + 2);
    nV += 4;
    const N = 11,
      F = new Float32Array(nV * N);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, S.ib);
    gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(I), gl.STATIC_DRAW);
    const MG = o.mgla,
      wiatr = (t, x) =>
        0.55 * Math.sin(t * 0.23 + x * 0.0021) + 0.3 * Math.sin(t * 0.51 + x * 0.004 + 1.7) + 0.2 * Math.sin(t * 0.93 + x * 0.009 + 0.6),
      pod = (i, x, y, u, v, m, jas, fl) => {
        i *= N;
        F[i] = x;
        F[i + 1] = y;
        F[i + 2] = u;
        F[i + 3] = v;
        F[i + 4] = MG[0];
        F[i + 5] = MG[1];
        F[i + 6] = MG[2];
        F[i + 7] = m;
        F[i + 8] = jas;
        F[i + 9] = 1;
        F[i + 10] = fl;
      };
    const ob = J.r.obr;
    let kat = 0,
      cz = los(0, 400),
      zz = -60,
      zk = -60;
    const raz = (n, x, g) => {
      try {
        window.DZW && DZW.raz(mot, n, g, Math.max(-0.8, Math.min(0.8, x / 800 - 1)));
      } catch (e) {}
    };
    /* pozy: co kilkanaście sekund konar bardzo powoli zmienia ułożenie (o stopień–dwa); dalsze drzewa raz na minutę–dwie przesuwają się o kilka pikseli */
    const zyj = (s, dt) => {
      for (const k of K) {
        k.a = 0;
        k.dx = 0;
      }
      for (const c in L) {
        const l = L[c],
          n = l.b.length;
        l.t += dt;
        if (l.t > l.T + (l.cz || 0)) {
          l.z = l.cel;
          l.cel = los(-1, 1) * l.P;
          l.T = los(9, 17);
          l.cz = los(3, 14);
          l.t = 0;
          if (Math.abs(l.cel - l.z) > l.P && !l.pn && s - zz > 55) {
            zz = s;
            raz(Math.random() < 0.6 ? "konar" : "skrzyp", K[l.b[0]].x, -17);
          }
        }
        l.a = lp(l.z, l.cel, gl3(0, l.T, Math.max(0, l.t)));
        l.b.forEach((b, j) => {
          K[b].a +=
            ((l.a * (l.pn ? 1 / n : (j + 1) / ((n * (n + 1)) / 2)) +
              (l.pn ? 0.05 : 0.13 + 0.05 * j) * wiatr(s * l.w - j * 0.42, K[b].x * 2 + l.f * 300)) *
              TAU) /
            360;
        });
        if (o.krok[c]) {
          l.dt += dt;
          if (l.dt > l.dT) {
            l.d0 = l.d1;
            l.d1 = los(-1, 1) * o.krok[c];
            l.dT = los(50, 110);
            l.dt = 0;
            if (Math.abs(l.d1 - l.d0) > o.krok[c] * 0.9 && s - zk > 80) {
              zk = s;
              raz("chod", K[l.b[0]].x, -19);
            }
          }
          K[l.b[0]].dx = lp(l.d0, l.d1, gl3(0, 16, Math.max(0, l.dt)));
        }
      }
      for (const k of K) {
        const c = Math.cos(k.a),
          n = Math.sin(k.a),
          lx = k.x - c * k.x + n * k.y + k.dx,
          ly = k.y - n * k.x - c * k.y;
        if (k.p < 0) {
          k.c = c;
          k.s = n;
          k.tx = lx;
          k.ty = ly;
        } else {
          const p = K[k.p];
          k.c = p.c * c - p.s * n;
          k.s = p.s * c + p.c * n;
          k.tx = p.c * lx - p.s * ly + p.tx;
          k.ty = p.s * lx + p.c * ly + p.ty;
        }
      }
    };
    const kosc = (k, x, y) => [k.c * x - k.s * y + k.tx - x, k.s * x + k.c * y + k.ty - y];
    /* spadająca gwiazda w prześwicie, co kilkanaście–kilkadziesiąt sekund */
    let mt = null,
      mc = los(8, 20);
    const MB = gl.createBuffer(),
      MN = 26,
      meteor = dt => {
        if (!mt) {
          mc -= dt;
          if (mc > 0) return 0;
          const [x0, x1] = o.meteory[(Math.random() * o.meteory.length) | 0],
            x = los(x0, x1);
          mt = { x, y: los(-20, 60), a: Math.PI / 2 + los(-0.9, 0.9), v: los(420, 600), t: 0, T: los(0.7, 1.1), l: los(90, 150) };
        }
        mt.t += dt;
        if (mt.t > mt.T) {
          mt = null;
          mc = los(18, 45);
          return 0;
        }
        const q = mt.t / mt.T,
          A = Math.sin(Math.PI * Math.min(1, q * 1.05)) * 0.95,
          L = [];
        for (let i = 0; i < MN; i++) {
          const u = i / MN,
            d = mt.v * mt.t - u * mt.l * Math.min(1, q * 2.6),
            x = mt.x + Math.cos(mt.a) * d - bx,
            y = mt.y + Math.sin(mt.a) * d - by;
          L.push(Math.hypot(x, y), Math.atan2(y, x) + kat, A * Math.pow(1 - u, 1.7) * (i ? 0.62 : 1), i ? 8.5 - 5.5 * u : 11, 0, 1.5708, 0, 0);
        }
        gl.bindBuffer(gl.ARRAY_BUFFER, MB);
        gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(L), gl.DYNAMIC_DRAW);
        return MN;
      };
    if (o.test) window.LASY = { K, L, GA, F, nV, NV, o };
    return (s0, dt) => {
      const q0 = o.test ? performance.now() : 0;
      if (!S.on) return;
      if (!S.gl || S.zle || zle) {
        S.zle = 0;
        if (!S.gl) lasS = null;
        S.on = 0;
        stoi();
        return;
      }
      if (S.ma != mot) return;
      const d = window.LEKKO
          ? 0.62
          : Math.min(1.25, Math.max(0.75, Math.max(innerWidth / 1600, innerHeight / 900) * Math.min(1.25, devicePixelRatio || 1))),
        w = Math.round(1600 * d);
      if (Math.abs(G.width - w) > 2) {
        G.width = w;
        G.height = Math.round(900 * d);
      }
      cz += dt;
      const s = cz;
      kat += (o.obrot * dt * TAU) / 360;
      zyj(s, dt);
      /* obraz lasu */
      for (let j = 0, i = 0; j <= ny; j++)
        for (let q = 0; q <= nx; q++, i++) {
          const x = q * O.oc,
            y = Math.min(j * O.oc, O.h),
            n = i * 10;
          let X = x,
            Y = y;
          for (let e = 0; e < 4; e++) {
            const v = wg[n + 4 + e];
            if (!v) break;
            const D = kosc(K[wg[n + e]], x, y);
            X += (D[0] * v) / 255;
            Y += (D[1] * v) / 255;
          }
          const z = wg[n + 8] / 255;
          if (z) {
            const h = Math.max(0, Math.min(1, (y - 180) / 440));
            X += z * Math.sin(Math.PI * Math.pow(h, 0.8)) * (3.4 * wiatr(s * 1.05 - y * 0.004, x) + 0.9 * Math.sin(s * 0.7 - y * 0.012 + x * 0.02));
          }
          pod(
            i,
            X,
            y ? Y : 0,
            (ob[0] + Math.max(0.5, Math.min(ob[2] - 0.5, x * O.K))) / WA,
            (ob[1] + Math.max(0.5, Math.min(ob[3] - 0.5, y * O.K))) / HA,
            0,
            1,
            (wg[n + 9] / 255) * 0.9
          );
        }
      /* sowa siedzi w dziupli, pod gałęziami */
      sw.t -= dt;
      if (sw.t < 0) {
        if (sw.mr) {
          sw.mr = 0;
          sw.t = los(2.6, 8);
        } else {
          sw.mr = 1;
          sw.t = Math.random() < 0.28 ? los(1.6, 4) : los(0.12, 0.22);
        }
        if (Math.random() < 0.35) sw.cel = los(-0.14, 0.14);
      }
      sw.st = lp(sw.st, sw.mr ? 1 : 0, Math.min(1, dt * 16));
      sw.ob = lp(sw.ob, sw.cel, Math.min(1, dt * 1.6));
      {
        const n = sw.st > 0.72 ? "s2" : sw.st > 0.3 ? "s1" : "s0",
          r = J.r[n],
          [ox, oy, oh, on] = o.sowa,
          D = kosc(K[on], ox, oy),
          W0 = (oh * r[2]) / r[3] / 2,
          c = Math.cos(sw.ob),
          z = Math.sin(sw.ob);
        let i = sw.v0;
        for (const [a, b] of [
          [-1, -1],
          [1, -1],
          [-1, 0],
          [1, 0]
        ]) {
          const X = a * W0,
            Y = b * oh;
          pod(
            i++,
            ox + D[0] + c * X - z * Y,
            oy + D[1] + z * X + c * Y,
            (r[0] + 0.5 + ((a + 1) / 2) * (r[2] - 1)) / WA,
            (r[1] + 0.5 + (b + 1) * (r[3] - 1)) / HA,
            0,
            0.9,
            0
          );
        }
      }
      /* gałęzie: wolne kołysanie, mocniejsze ku końcom */
      for (const g of GA) {
        const [, gx, gy, , kt, odb, jas, mg] = g.g,
          D = g.b < 0 ? [0, 0] : kosc(K[g.b], gx, gy),
          a0 = (kt * -TAU) / 360;
        let i = g.v0;
        for (let y = 0; y <= GY; y++)
          for (let x = 0; x <= GX; x++) {
            const u = x / GX,
              v = y / GY,
              X = (u - 0.5) * g.w,
              Y = v * g.h,
              a = a0 + (0.35 + 0.65 * v) * (0.01 * wiatr(s * 0.8 * g.q + g.f, gx * 2) + 0.004 * Math.sin(s * 0.5 * g.q + g.f2 + u * 1.6)),
              c = Math.cos(a),
              n = Math.sin(a),
              q = odb ? 1 - u : u;
            pod(
              i++,
              gx + D[0] + c * X - n * Y,
              gy + D[1] + n * X + c * Y + 1.1 * v * Math.sin(s * 0.42 * g.q + g.f + u * 2.4),
              (g.r[0] + 0.5 + q * (g.r[2] - 1)) / WA,
              (g.r[1] + 0.5 + v * (g.r[3] - 1)) / HA,
              mg,
              jas,
              1
            );
          }
      }
      gl.viewport(0, 0, G.width, G.height);
      gl.clearColor(0, 0, 0, 0);
      gl.clear(gl.COLOR_BUFFER_BIT);
      gl.enable(gl.BLEND);
      const at = (L, st) => {
        let q = 0;
        for (let i = 0; i < 4; i++)
          if (i < L.length) {
            gl.enableVertexAttribArray(i);
            gl.vertexAttribPointer(i, L[i], gl.FLOAT, false, st * 4, q * 4);
            q += L[i];
          } else gl.disableVertexAttribArray(i);
      };
      gl.useProgram(S.p2);
      gl.blendFunc(gl.ONE, gl.ONE);
      gl.bindBuffer(gl.ARRAY_BUFFER, S.sb);
      at([4, 4], 8);
      gl.uniform1f(S.u2.t, s % 3600);
      gl.uniform1f(S.u2.a, kat);
      gl.uniform1f(S.u2.D, G.width / 1600);
      gl.uniform3f(S.u2.B, bx, by, o.yh);
      gl.drawArrays(gl.POINTS, 0, NG);
      if (meteor(dt)) {
        at([4, 4], 8);
        gl.drawArrays(gl.POINTS, 0, MN);
      }
      gl.useProgram(S.p1);
      gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      gl.bindTexture(gl.TEXTURE_2D, S.tx);
      gl.uniform4f(S.u1.t, (s * 1.15) % TAU, (s * 0.8) % TAU, (s * 0.95) % TAU, ((o.lisc || 1) * (0.7 + 0.3 * wiatr(s, 0))) / WA);
      gl.bindBuffer(gl.ARRAY_BUFFER, S.vb);
      gl.bufferData(gl.ARRAY_BUFFER, F, gl.DYNAMIC_DRAW);
      at([2, 2, 4, 3], N);
      gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, S.ib);
      gl.drawElements(gl.TRIANGLES, nx * ny * 6, gl.UNSIGNED_SHORT, 0);
      const go = GA.length * GX * GY * 6;
      gl.drawElements(gl.TRIANGLES, 6, gl.UNSIGNED_SHORT, (nx * ny * 6 + go) * 2);
      gl.drawElements(gl.TRIANGLES, go, gl.UNSIGNED_SHORT, nx * ny * 12);
      if (!S.cl.classList.contains("on")) S.cl.classList.add("on");
      if (o.test) (window.LASCZ = window.LASCZ || []).push(performance.now() - q0);
    };
  }
  /* scena „Starego Lasu nocą”: poza = największe wychylenie w stopniach, krok = o ile pikseli wędrują dalsze drzewa */
  const starylasNoc = () =>
    zywyLas("starylasnoc", LAS, {
      test: !!window.LASTEST,
      biegun: [930, -190],
      obrot: 0.04,
      yh: 455,
      mgla: [0.085, 0.15, 0.128],
      lisc: 1.1,
      pnie: { pien: 1, pien2: 1, m1: 1, m2: 1, m3: 1, m4: 1, m5: 1 },
      poza: {
        pien: 0.45,
        pien2: 0.4,
        l: 1.5,
        p: 1.4,
        a: 1.5,
        a2: 1.8,
        b: 1.7,
        c: 1.1,
        d: 1.5,
        e: 1.8,
        m1: 0.8,
        m1a: 1.6,
        m2: 0.8,
        m3: 0.9,
        m4: 0.8,
        m5: 0.8
      },
      krok: { m1: 7, m2: 6, m3: 7, m4: 6, m5: 5 },
      meteory: [
        [450, 700],
        [1180, 1270]
      ],
      sowa: [106, 386, 58, 1]
    });
  function krok(t) {
    raf = requestAnimationFrame(krok);
    const dt = Math.min(0.06, (t - ost) / 1000);
    if (dt < (window.LEKKO ? 0.046 : 0.031)) return;
    if (window.WYPRAWA ? window.STOP : window.LEKKO && (t < (window.PAUZA || 0) || document.getElementById("qov"))) {
      ost = t;
      return;
    }
    const praw = t - ost;
    ost = t;
    if (gotowy) {
      wiatrKlatka(t);
      if (praw < 1000) {
        kl++;
        sumdt += praw;
        if (kl == 45) {
          if (sumdt / kl > (window.WOLNO || 70)) {
            if (window.WYPRAWA && GL.width > 640) {
              GL.width = (GL.width * 0.6) | 0;
              GL.height = (GL.height * 0.6) | 0;
              gl.viewport(0, 0, GL.width, GL.height);
            } else {
              zle = true;
              wiatrStop();
            }
          }
          kl = sumdt = 0;
        }
      }
    }
    const s = t / 1000;
    X.clearRect(0, 0, W, H);
    X.globalCompositeOperation = "lighter";
    for (const g of swt) {
      const a = 0.16 + 0.05 * Math.sin(s * g.s + g.f) + 0.03 * Math.sin(s * g.s * 2.3 + g.f * 3);
      X.globalAlpha = Math.max(0, a);
      const r = g.r * (1 + 0.06 * Math.sin(s * g.s * 1.3 + g.f));
      X.drawImage(plama("#ff9a3c"), g.x - r, g.y - r, 2 * r, 2 * r);
    }
    X.globalCompositeOperation = "source-over";
    X.globalCompositeOperation = "lighter";
    for (const b of bld) {
      const x = b.x + (Math.sin(s * 0.13 * b.s + b.f) * 24 + Math.sin(s * 0.071 * b.s + b.f * 2.3) * 15) * Q,
        y = b.y + (Math.cos(s * 0.11 * b.s + b.f * 1.7) * 11 + Math.sin(s * 0.19 * b.s + b.f) * 5) * Q,
        a = 0.62 + 0.26 * Math.sin(s * 0.37 * b.s + b.f) + 0.08 * Math.sin(s * 0.9 + b.f * 4),
        r = b.r * (1 + 0.06 * Math.sin(s * 0.5 + b.f));
      X.globalAlpha = a;
      X.drawImage(ognik(), x - r * 4.2, y - r * 4.6, r * 8.4, r * 9.2);
    }
    X.globalCompositeOperation = "source-over";
    for (const d of dym) {
      const f = (s * 0.045 + d.f) % 1,
        r = (5 + 26 * f) * d.k;
      X.globalAlpha = d.a * Math.sin(Math.PI * Math.min(1, f * 1.08));
      X.drawImage(plama(d.c), d.x + (Math.sin(s * 0.3 + d.f * 9) * 4 + 22 * f * f) * d.k - r, d.y - 96 * f * d.k - r, 2 * r, 2 * r);
    }
    aktyRys(s, dt);
    plzRys(s, dt);
    for (let i = 0; i < P.length; i++) {
      const p = P[i],
        k = p.k;
      let out = false;
      X.globalAlpha = 1;
      if (k == "snieg") {
        p.y += p.v * dt;
        p.x += (Math.sin(s * 0.45 * p.s + p.f) * 6 + 2) * dt * Q;
        X.globalAlpha = 0.78;
        X.fillStyle = "#fff";
        X.beginPath();
        X.arc(p.x, p.y, p.r, 0, 7);
        X.fill();
        out = p.y > H + 6;
      } else if (k == "deszcz") {
        p.y += p.v * dt;
        p.x -= p.v * 0.09 * dt;
        X.globalAlpha = 0.2;
        X.strokeStyle = "#cfdcf2";
        X.lineWidth = 1.1 * Q;
        X.beginPath();
        X.moveTo(p.x, p.y);
        X.lineTo(p.x + p.l * 0.09, p.y - p.l);
        X.stroke();
        if (p.x < -20) p.x += W + 30;
        out = p.y > H + 30;
      } else if (k == "iskry") {
        p.y -= p.v * dt;
        p.x += Math.sin(s * 0.6 * p.s + p.f) * 8 * dt * Q;
        X.globalCompositeOperation = "lighter";
        X.globalAlpha = p.z * (0.65 + 0.35 * Math.sin(s * 1.9 * p.s + p.f)) * Math.min(1, p.y / (H * 0.35) + 0.15);
        const r = p.r * 3.4;
        X.drawImage(plama(p.c), p.x - r, p.y - r, 2 * r, 2 * r);
        X.globalCompositeOperation = "source-over";
        out = p.y < -8;
      } else if (k == "ogniki") {
        p.x += (p.vx + Math.sin(s * 0.28 * p.s + p.f) * 7 * Q) * dt;
        p.y += (p.vy + Math.cos(s * 0.23 * p.s + p.f * 2) * 5 * Q) * dt;
        X.globalCompositeOperation = "lighter";
        X.globalAlpha = Math.max(0, Math.sin(s * 0.42 * p.s + p.f)) * 0.9;
        X.drawImage(plama(p.c), p.x - p.r, p.y - p.r, 2 * p.r, 2 * p.r);
        X.globalCompositeOperation = "source-over";
        if (p.x < -20 || p.x > W + 20 || p.y < p.g - H * 0.1 || p.y > H + 20) ((P[i] = nowa(k, p.cs, 1)), (P[i].cs = p.cs));
        continue;
      } else if (k == "platki" || k == "liscie" || k == "konfetti" || k == "zloto") {
        p.y += p.v * dt;
        p.x += (Math.sin(s * 0.4 * p.s + p.f) * 13 + 5) * dt * Q;
        X.save();
        X.translate(p.x, p.y);
        X.rotate(p.f + s * p.w);
        X.scale(1, 0.35 + 0.65 * Math.abs(Math.cos(s * 0.5 * p.s + p.f)));
        X.globalAlpha = k == "zloto" ? 0.5 + 0.5 * Math.abs(Math.sin(s * 0.9 * p.s + p.f)) : 0.92;
        X.fillStyle = p.c;
        if (k == "konfetti" || k == "zloto") X.fillRect(-p.r, -p.r * 0.6, 2 * p.r, 1.2 * p.r);
        else {
          X.beginPath();
          X.moveTo(-p.r, 0);
          X.quadraticCurveTo(0, -p.r * 0.9, p.r, 0);
          X.quadraticCurveTo(0, p.r * 0.9, -p.r, 0);
          X.fill();
        }
        X.restore();
        out = p.y > H + 14;
      } else if (k == "pyl") {
        p.x += (p.vx + Math.sin(s * 0.25 + p.f) * 2.4 * Q) * dt;
        p.y += p.vy * dt;
        X.globalAlpha = 0.16 + 0.34 * Math.abs(Math.sin(s * 0.3 * p.s + p.f));
        X.fillStyle = p.c;
        X.beginPath();
        X.arc(p.x, p.y, p.r, 0, 7);
        X.fill();
        if (p.x < -9 || p.x > W + 9 || p.y < -9 || p.y > H + 9) ((P[i] = nowa(k, p.cs, 1)), (P[i].cs = p.cs));
        continue;
      } else if (k == "wiatr") {
        p.x += p.v * dt;
        p.y += Math.sin(s * 0.4 * p.s + p.f) * 3 * dt * Q;
        X.globalAlpha = 0.34;
        X.fillStyle = p.c;
        X.fillRect(p.x, p.y, p.r * 4, p.r * 0.8);
        out = p.x > W + 20;
      } else if (k == "gwiazdy") {
        const a = Math.sin(s * 0.55 * p.s + p.f);
        X.globalAlpha = Math.max(0, a);
        X.fillStyle = "#fff";
        X.beginPath();
        X.arc(p.x, p.y, p.r, 0, 7);
        X.fill();
        continue;
      }
      if (out) {
        const c = p.cs;
        P[i] = nowa(k, c, 0);
        P[i].cs = c;
      }
    }
    if (nmet) {
      if (t > nmet && !met) {
        met = { x: los(W * 0.1, W * 0.7), y: los(0, H * 0.05), v: los(230, 330) * Q, a: 1 };
        nmet = t + los(26000, 60000);
      }
      if (met) {
        const m = met;
        m.x += m.v * dt;
        m.y += m.v * 0.22 * dt;
        m.a -= dt * 0.6;
        if (m.a <= 0 || m.y > H * 0.16) met = null;
        else {
          const g = X.createLinearGradient(m.x - 90 * Q, m.y - 20 * Q, m.x, m.y);
          g.addColorStop(0, "rgba(255,255,255,0)");
          g.addColorStop(1, `rgba(255,255,255,${m.a})`);
          X.globalAlpha = 1;
          X.strokeStyle = g;
          X.lineWidth = 2 * Q;
          X.beginPath();
          X.moveTo(m.x - 90 * Q, m.y - 20 * Q);
          X.lineTo(m.x, m.y);
          X.stroke();
        }
      }
    }
    X.globalAlpha = 1;
  }
  function fxStop() {
    lasStop();
    cancelAnimationFrame(raf);
    raf = 0;
    akty = [];
    X.clearRect(0, 0, W, H);
  }
  function fxStart(t) {
    fxStop();
    FT = t;
    rozm();
    P = [];
    nmet = 0;
    met = null;
    const c = FXT[t] || [];
    const teren = Math.min(1, Math.max(0.45, innerWidth / 1400));
    for (const [k, n, kol] of c) {
      if (k == "bledne" || k == "dym") continue;
      if (k == "meteor") nmet = performance.now() + 9000;
      else
        for (let i = 0; i < n * teren; i++) {
          const p = nowa(k, kol, 1);
          p.cs = kol;
          P.push(p);
        }
    }
    plzStart(t);
    if (CICHO || !RUCH) return;
    akty = AKT[t] ? AKT[t]() : [];
    if (document.hidden || !(c.length || swt.length || gotowy || akty.length || plzT)) return;
    ost = performance.now();
    raf = requestAnimationFrame(krok);
  }
  addEventListener("resize", () => {
    if (raf) rozm();
  });
  document.addEventListener("visibilitychange", () => {
    if (!teraz) return;
    if (document.hidden) {
      cancelAnimationFrame(raf);
      raf = 0;
    } else if (!raf) fxStart(teraz);
  });
  /* ---- wiatr: kołysanie drzew i trawy, fale, chmury (WebGL; gdy brak lub za wolno – zostaje nieruchomy obraz) ---- */
  const GL = el.querySelector("canvas");
  let gl = null,
    U = {},
    gotowy = false,
    zle = false,
    kl = 0,
    sumdt = 0,
    ogl = 0;
  const VS = "attribute vec2 p;varying vec2 v;void main(){v=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}";
  const FS = `#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
varying vec2 v;uniform sampler2D T,M,Z;uniform float t,C,S,Y,V,W;
float h(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),f.x),f.y);}
void main(){vec2 px=vec2(1./1600.,1./900.);vec3 m=texture2D(M,v).rgb;
 float por=.35+.65*n(vec2(v.x*2.1-t*.085,v.y*1.2+t*.02));
 float a=t*.62+v.x*7.+v.y*3.;
 vec2 w=vec2(sin(a)*.62+sin(a*.47+v.y*13.)*.38+.25,.16*sin(a*.8+v.x*23.));
 w+=.5*(vec2(n(v*vec2(64.,40.)+t*.22),n(v*vec2(64.,40.)-t*.19+7.))-.5);
 vec2 d=m.r*S*6.*por*w;
 d+=m.g*(1.-min(1.,m.r*5.))*vec2(1.*sin(v.y*210.+t*.55+5.*n(v*vec2(9.,22.)+t*.07)),.8*sin(v.x*70.+t*.4+4.*n(v*16.-t*.06)));
 if(W>0.){float q=1./(max(v.y,.375)-.35),e=m.g*W*min(1.,1.9/q);d+=e*vec2(2.4*sin(q*1.1+t*.5+v.x*5.),7.*sin(q*2.1+t*.85+2.6*n(vec2(v.x*5.+t*.05,q*.5))));}
 vec3 L=vec3(0.),F=vec3(.502,.502,0.);if(Y>0.){float q=clamp(v.y,.002,.998)*.5;L=texture2D(Z,vec2(v.x,q)).rgb;F=texture2D(Z,vec2(v.x,q+.5)).rgb;}
 float A=L.r,fa=L.g,ty=floor(L.b*15.94);vec2 f=(F.rg-.502)*2.;f*=step(.03,length(f));
 if(A>.01){if(ty==1.)d+=A*vec2((n(vec2(v.x*88.,v.y*52.+t*1.25))-.5)*10.,(n(vec2(v.x*76.+9.,v.y*46.+t*1.5))-.5)*11.);
  else if(ty==6.)d+=A*vec2(30.*(n(vec2(v.x*5.-t*.045,t*.05))-.5),4.*(n(vec2(v.x*9.+t*.05,3.))-.5));}
 vec3 c;if(F.b>.5){d+=f*9.*sin(t*(.42+fa*.22)+fa*34.);c=texture2D(T,v-d*px).rgb;}
 else if(dot(f,f)>.0008){float q=t*V+n(v*vec2(15.,10.))*.9,f0=fract(q),f1=fract(q+.5);c=mix(texture2D(T,v-(d+f*30.*(f0-.5))*px).rgb,texture2D(T,v-(d+f*30.*(f1-.5))*px).rgb,abs(f0-.5)*2.);}
 else c=texture2D(T,v-d*px).rgb;
 float cm=smoothstep(.82,.99,m.b);
 if(C>0.&&cm>0.){float q=t*.018,f0=fract(q),f1=fract(q+.5);vec2 k=vec2(C*px.x,0.),a0=v-k*(f0-.5),a1=v-k*(f1-.5);float g=abs(f0-.5)*2.,w0=(1.-g)*smoothstep(.82,.99,texture2D(M,a0).b)+1e-4,w1=g*smoothstep(.82,.99,texture2D(M,a1).b)+1e-4;vec3 s=(texture2D(T,a0).rgb*w0+texture2D(T,a1).rgb*w1)/(w0+w1);c=mix(c,s,cm*smoothstep(0.,.25,w0+w1));}
 c*=1.+m.g*.16*(n(vec2(v.x*70.,v.y*150.)+vec2(t*.16,-t*.10))-.5);
 if(A>.01){float k;
  if(ty<1.){k=.5+.5*sin(t*(.8+fa*1.5)+fa*97.);k=1.+A*(k*.70-.26);c*=k<1.?pow(vec3(k),vec3(.7,1.,1.5)):vec3(k);}
  else if(ty<2.)c*=1.+A*.42*(n(vec2(t*1.9,fa*60.))-.5);
  else if(ty<3.){k=smoothstep(.22,.29,n(vec2(t*.04,fa*190.)));c=mix(c*mix(vec3(.84,.78,.80),vec3(.30,.25,.34),smoothstep(.42,.86,dot(c,vec3(.3,.6,.1)))),c,mix(1.,k,A));}
  else if(ty<4.){k=.5+.5*cos(6.2832*(fa*4.-t*.13));k=1.+A*(k*k*.95-.25);c*=k<1.?pow(vec3(k),vec3(.8,1.,1.3)):vec3(k);}
  else if(ty<5.){vec2 g=floor(v*vec2(266.,150.));float u=t*.7+fa*9.;k=mix(h(g+floor(u)),h(g+floor(u)+1.),smoothstep(.25,.75,fract(u)));c*=1.+A*(k-.47)*1.35;}
  else if(ty<6.)c*=1.+A*(.10+.42*sin(t*(.42+fa*.34)+fa*40.));
  else if(ty<7.)c*=1.+A*1.25*(n(vec2(v.x*13.+t*.09,t*.07+v.y*1.5))-.46);
  else if(ty<8.){vec2 g=v*vec2(320.,180.),i=floor(g);float r=h(i+3.),w=pow(max(0.,sin(t*(.45+r*.9)+r*620.)),22.)*step(.76,h(i+5.));vec2 o=fract(g)-.5-(vec2(h(i+11.),h(i+23.))-.5)*.5;c+=A*w*smoothstep(.36,.04,length(o))*(.22+c)*1.15;}
  else if(ty<9.)c*=1.+A*.46*(n(vec2(t*1.6,fa*70.))-.5+.5*(n(vec2(t*.35,fa*31.+5.))-.5));
  else if(ty<10.){k=.5+.5*sin(t*(.5+fa*.5)+fa*51.);c*=1.+A*((k-.42)*.75-.45*step(.93,h(vec2(floor(t*7.),floor(fa*60.))))*step(.80,n(vec2(t*.10,fa*77.))));}
  else if(ty<11.){float u=fract(t*(.075+fa*.05)+fa*7.);k=min(smoothstep(.0,.012,abs(u-.5)-.006),smoothstep(.0,.012,abs(u-.56)-.006));c=mix(c*vec3(.35,.55,.6),c,mix(1.,k,A));}
  else if(ty<13.&&ty>11.5)c*=1.+A*((.5+.5*sin(t*(.6+fa*1.3)+fa*97.))*1.1-.24);
  else{k=n(vec2(v.x*15.-t*.05,v.y*10.-t*.08))*.65+n(vec2(v.x*41.+t*.04,v.y*27.-t*.13))*.35;k=1.+A*(k-.46)*1.15;c*=k<1.?pow(vec3(k),vec3(.55,1.25,1.7)):vec3(k);}}
 gl_FragColor=vec4(c,1.);}`;
  function glInit() {
    if (gl || zle) return !!gl;
    try {
      gl = GL.getContext("webgl", { alpha: false, antialias: false, depth: false, stencil: false, powerPreference: "low-power" });
      if (!gl) throw 0;
      const sh = (k, x) => {
          const o = gl.createShader(k);
          gl.shaderSource(o, x);
          gl.compileShader(o);
          if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw gl.getShaderInfoLog(o);
          return o;
        },
        p = gl.createProgram();
      gl.attachShader(p, sh(gl.VERTEX_SHADER, VS));
      gl.attachShader(p, sh(gl.FRAGMENT_SHADER, FS));
      gl.linkProgram(p);
      if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw 1;
      gl.useProgram(p);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
      const l = gl.getAttribLocation(p, "p");
      gl.enableVertexAttribArray(l);
      gl.vertexAttribPointer(l, 2, gl.FLOAT, false, 0, 0);
      for (const x of ["T", "M", "Z", "t", "C", "S", "Y", "V", "W"]) U[x] = gl.getUniformLocation(p, x);
      gl.uniform1i(U.T, 0);
      gl.uniform1i(U.M, 1);
      gl.uniform1i(U.Z, 2);
      for (const i of [0, 1, 2]) {
        gl.activeTexture(gl.TEXTURE0 + i);
        gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
        for (const [q, w] of [
          [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE],
          [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE],
          [gl.TEXTURE_MIN_FILTER, gl.LINEAR],
          [gl.TEXTURE_MAG_FILTER, gl.LINEAR]
        ])
          gl.texParameteri(gl.TEXTURE_2D, q, w);
      }
      GL.addEventListener("webglcontextlost", () => {
        zle = true;
        gl = null;
        wiatrStop();
      });
    } catch (e) {
      gl = null;
      zle = true;
    }
    return !!gl;
  }
  function wiatrStop() {
    gotowy = false;
    GL.classList.remove("on");
  }
  function wiatrStart(t, my) {
    const jM = ["shire", "bree", "rivendell", "lorien", "emynmuil", "bagna", "ithilien", "mordor", "przystanie"].includes(t),
      jZ = ["bree", "ithilien", "lorien", "mordor", "moria", "przystanie", "rivendell", "shire"].includes(t);
    if (CICHO || !RUCH || zle || !(jM || jZ)) return;
    const zP = jZ ? obrazek("zyc-" + t).catch(() => null) : null;
    Promise.all([obrazek(nazT(t)), jM ? obrazek("ruch-" + t) : null, zP && Promise.race([zP, new Promise(o => setTimeout(o, 1500))])])
      .then(([a, b, z]) => {
        if (zP && z === undefined)
          zP.then(q => {
            if (!q || my != seq || !gotowy || !gl) return;
            gl.activeTexture(gl.TEXTURE2);
            gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, q);
            gl.uniform1f(U.Y, 1);
          });
        if (my != seq || !glInit()) return;
        {
          const ms = window.LEKKO ? (window.WYPRAWA ? 0.72 : 0.5) : 1;
          GL.width = (a.naturalWidth * ms) | 0;
          GL.height = (a.naturalHeight * ms) | 0;
        }
        gl.viewport(0, 0, GL.width, GL.height);
        gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
        [a, b, z].forEach((x, i) => {
          gl.activeTexture(gl.TEXTURE0 + i);
          x
            ? gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, x)
            : gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(4));
        });
        gl.uniform1f(U.Y, z ? 1 : 0);
        gl.uniform1f(U.V, PRZEPLYW[t] || 0.22);
        {
          const kw = window.WYPRAWA ? 1.9 : 1,
            ks = window.WYPRAWA ? 1.35 : 1;
          gl.uniform1f(U.C, (CHMURY[t] || 0) * kw);
          gl.uniform1f(U.S, (SILAW[t] || 1.2) * ks);
        }
        gl.uniform1f(U.W, FALE[t] || 0);
        gotowy = true;
        kl = sumdt = 0;
        wiatrKlatka(performance.now());
        GL.classList.add("on");
        if (!raf && !document.hidden) {
          ost = performance.now();
          raf = requestAnimationFrame(krok);
        }
      })
      .catch(() => {});
  }
  function wiatrKlatka(ms) {
    if (!gotowy || !gl) return;
    gl.uniform1f(U.t, ((ms / 1000) * (window.WYPRAWA ? 1.35 : 1)) % 3600);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  }
  /* ---- pionki, kostka, puchar, miniatury ---- */
  if (typeof icon == "function") {
    const _i = icon;
    icon = function (w, c) {
      const u = pio3() && pionek3(w, c);
      return u ? `<svg width="46" height="46" viewBox="0 0 44 44"><image href="${u}" x="1" y="1" width="42" height="42"/></svg>` : _i(w, c);
    };
  }
  document.querySelectorAll("#cube .cf,#cube2 .cf").forEach(f => {
    const v = f.querySelectorAll("i.on").length;
    if (v) f.style.setProperty("--v", v - 1);
  });
  if (typeof podium == "function") {
    const _p = podium;
    podium = function () {
      const r = _p.apply(this, arguments),
        h = document.querySelector("#pod .pc h2");
      if (h && !document.querySelector("#pod .gcup")) h.insertAdjacentHTML("beforebegin", '<img class="gcup" alt="" src="">');
      return r;
    };
  }
  {
    const st = document.createElement("style");
    st.textContent = LISTA.map((k, i) => `.pv-${k}{--mx:${((i % 8) / 7) * 100}%;--my:${(((i / 8) | 0) / 9) * 100}%}`).join("");
    document.head.appendChild(st);
  }
  function ruch(v) {
    RUCH = !!v;
    document.documentElement.classList.toggle("ruchwl", RUCH);
    try {
      localStorage.setItem("wrruch", RUCH ? "1" : "0");
    } catch (e) {}
    document.querySelectorAll("[data-ruch]").forEach(b => b.classList.toggle("on", (b.dataset.ruch == "1") == RUCH));
    if (!teraz) return;
    if (DWA.includes(teraz)) {
      teraz = "";
      ustaw();
      return;
    }
    wiatrStop();
    fxStart(teraz);
    if (RUCH) wiatrStart(teraz, seq);
  }
  window.setRuch = ruch;
  const doPanelu = () => {
    const p = document.getElementById("setp");
    if (!p || p.querySelector(".gfxw")) return;
    const t = p.querySelector(".tbls");
    if (t)
      t.insertAdjacentHTML(
        "afterend",
        `<div class="gfxw"><div><b>Ruch w tle</b><div class="seg gfxs"><button data-ruch="1" class="${RUCH ? "on" : ""}" onclick="setRuch(1)">Delikatny</button><button data-ruch="0" class="${RUCH ? "" : "on"}" onclick="setRuch(0)">Wyłączony</button></div></div></div>`
      );
  };
  if (typeof settings == "function") {
    const _s = settings;
    settings = function () {
      const r = _s.apply(this, arguments);
      doPanelu();
      return r;
    };
    const z = document.getElementById("set");
    if (z) z.addEventListener("click", doPanelu);
  }
  const _d = window.drawScene;
  window.drawScene = function () {
    const r = _d.apply(this, arguments);
    try {
      ustaw();
      plansza3();
    } catch (e) {}
    return r;
  };
  ustaw();
  plansza3();
})();
