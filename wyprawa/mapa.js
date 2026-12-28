/* Mapa wyprawy: malowana, trójwymiarowa kraina oglądana z góry. Przesuwa się ją i przybliża, a drużyna wędruje po niej od etapu do etapu.
   Miejsca leżą tam, gdzie umieszcza je Tolkien (jedna jednostka krainy = 47,5 mili, cała ma 36 na 22,8). Rysunek brzegów, gór i lasów jest własny, nie jest kopią mapy z książki.
   Obrazy: grafika/mapa-mala.webp (cała kraina, widać ją od razu i z daleka), grafika/mapa/k-<kolumna>-<rząd>.webp (kafle na zbliżenie), grafika/mapa/d-<miejsce>.webp (dwa razy dokładniejsze budowle),
   mapa-maska.webp (R woda, G odległość od brzegu, B lawa), mapa-mrok.webp (R popioły, G bagna, B śnieg).
   Położenie etapów, punktów, szlaku, tras i świateł: MAPA_DANE w mapa-dane.js, w ułamkach szerokości i wysokości obrazu; pasują do obrazu, więc nie zmieniaj ich osobno.
   Nazwy i opisy punktów oraz napisy krain: MEP i MEO w punkty.js. Ruchome postacie, wici i noc: mapa-zycie.js.
   Warstwy: WebGL (.zywa: kraina, fale, chmury z cieniami, żar, winieta), potem płótno 2D (.pog: postacie, szlak, dym, iskry, drużyna, napisy krain), na wierzchu znaczniki (.znaki). Bez WebGL2 krainę rysuje płótno .kraj.
   Płynność: przy przesuwaniu co klatkę rysuje się tylko sama kraina. Postacie, napisy i znaczniki powstają najwyżej co PRZERWA ms, a pomiędzy tym jadą razem z mapą (transform), dlatego płótno .pog jest z każdej strony o ZAP większe od ekranu.
   Współrzędne „świata”: piksele obrazu (WW × WH); cx, cy = lewy górny róg ekranu w świecie, k = skala. */
const MAPA = (() => {
  const D = MAPA_DANE,
    WW = D.w,
    WH = D.h,
    pt = D.szlak.map(p => [p[0] * WW, p[1] * WH]),
    et = D.etapy,
    OST = MES.length - 1, /* numer ostatniego etapu */
    J = WW / 36, /* jednostka krainy w pikselach: cała ma 36 na 22,8 */
    HJ = WH / J;
  let ram = null,
    cv = null,
    px = null,
    X2 = null,
    kv = null, /* płótno z obrazem krainy */
    K2 = null,
    dym_ = null, /* dymek z podpisem postaci */
    gl = null,
    U = {},
    raf = 0,
    jedn = 0, /* zamówiona pojedyncza klatka, gdy mapa się nie rusza */
    anim = 0,
    KX = 0, /* kamera zaokrąglona do pikseli ekranu; tą samą rysuje się wszystko */
    KY = 0,
    OX = 0, /* kamera i skala, przy których narysowano postacie */
    OY = 0,
    OK = 1,
    MX = 0, /* to samo dla znaczników */
    MY = 0,
    MK = 1,
    PW = 0, /* wymiary płótna postaci razem z zapasem */
    PH = 0,
    zn = null, /* warstwa ze znacznikami */
    znB = true,
    pros = null, /* położenie ramki na stronie */
    cx = 0,
    cy = 0,
    k = 1,
    VW = 0,
    VH = 0,
    ruch = false,
    zm = null,
    nrE = 0,
    scena = -1,
    sw = -1,
    brud = true,
    ost = 0,
    obs = null,
    kl = null,
    MN = [],
    PS = [],
    PK = [], /* przyciski punktów */
    wyb = null, /* oglądany punkt albo null, gdy oglądany jest etap */
    kUl = 0, /* skala, dla której ułożono podpisy */
    mZ = 40, /* średnica znacznika etapu w pikselach ekranu */
    mE = 40, /* ta sama średnica przy obecnym zbliżeniu: z daleka znaczniki są mniejsze */
    NAPO = [], /* widoczność napisów krain: [teraz, docelowo] */
    tyt = false, /* mapa jest tłem ekranu głównego: bez znaczników i przycisków, kamera sama płynie nad krainą */
    odT = null, /* gdzie była ta kamera, gdy gracz wszedł na mapę */
    tZm = -9999; /* kiedy drużyna ruszyła albo stanęła: przejście między marszem a postojem */
  /* o ile niżej od miejsca leży jego znacznik (w jednostkach krainy), żeby nie zasłaniał budowli */
  const NIZ = D.niz,
    BOK = D.bok || []; /* o ile w bok (tam, gdzie obok siebie stoją dwie budowle) */
  const PRZERWA = window.LEKKO ? 46 : 31,
    PRZER_J = window.LEKKO ? 90 : 46, /* to samo, gdy mapa się przesuwa: wtedy liczy się płynny obraz */
    ZAP = 110;
  const lek = () => !!window.LEKKO,
    bezR = () => matchMedia("(prefers-reduced-motion:reduce)").matches,
    los = (a, b) => a + Math.random() * (b - a),
    ogrn = (x, a, b) => Math.max(a, Math.min(b, x)),
    gladko = u => u * u * (3 - 2 * u);
  /* ---- szlak: DR = droga od początku do punktu ---- */
  const DR = [0];
  for (let i = 1; i < pt.length; i++) DR.push(DR[i - 1] + Math.hypot(pt[i][0] - pt[i - 1][0], pt[i][1] - pt[i - 1][1]));
  const gdzie = s => {
    let a = 0,
      b = pt.length - 1;
    while (b - a > 1) {
      const m = (a + b) >> 1;
      DR[m] <= s ? (a = m) : (b = m);
    }
    const u = ogrn((s - DR[a]) / (DR[b] - DR[a] || 1), 0, 1);
    return [pt[a][0] + (pt[b][0] - pt[a][0]) * u, pt[a][1] + (pt[b][1] - pt[a][1]) * u];
  };
  const KROK = J * 0.085,
    KR = [],
    TUN = [DR[D.tunel[0]], DR[D.tunel[1]]];
  for (let s = 0; s <= DR[et[OST]]; s += KROK) KR.push([...gdzie(s), s]);

  /* ---- punkty: gdzie leżą i przy którym miejscu szlaku ---- */
  const PU = MEP.filter(p => D.punkty[p[0]]).map(p => {
    const x = D.punkty[p[0]][0] * WW,
      y = D.punkty[p[0]][1] * WH;
    let s = 0,
      o = 1e9;
    for (const q of KR) {
      const d = Math.hypot(q[0] - x, q[1] - y);
      if (d < o) {
        o = d;
        s = q[2];
      }
    }
    return { k: p[0], n: p[1], r: p[2], w: p[3], x, y, s, o, d: D.punkty[p[0]][2] * J }; /* d = o ile niżej wisi znaczek, żeby nie zasłaniał budowli */
  });
  const ZN = {
    osada: "M3 12l9-8 9 8M6 10.500V20h12v-9.500",
    twierdza: "M6 21V9l-1-1V4h3v2h2.500V4h3v2H16V4h3v4l-1 1v12zM10.500 21v-5h3v5",
    ruiny: "M4 21h16M6 21V8M11 21V5l3 3M18 21v-8M6 8l2-1",
    las: "M12 3l6 9h-3.500l4 6h-13l4-6H6zM12 18v4",
    gora: "M2.500 20L9 7l4 7 2.500-4 6 10zM7 11.500l2 1.500 2-1.500",
    woda: "M3 9c3-3 5 3 9 0s6-2 9 0M3 15.500c3-3 5 3 9 0s6-2 9 0",
    mrok: "M2.500 12C6 6.500 18 6.500 21.500 12 18 17.500 6 17.500 2.500 12zM12 8.500v7"
  };

  function html(M, S) {
    const done = S ? S.st : 0;
    return `<canvas class="kraj" aria-hidden="true"></canvas><canvas class="zywa" aria-hidden="true"></canvas><canvas class="pog" aria-hidden="true"></canvas><div class="winieta" aria-hidden="true"></div>
  <div class="znaki">${M.map((g, i) => {
    const g3 = (S && S.stars[i]) || 0,
      st = i < done ? (g3 ? "ok" : "zal") : i == done ? "cur" : "";
    return `<button class="men ${st}" data-i="${i}" aria-label="${g.n}${st == "ok" ? ", zaliczone, gwiazdki: " + g3 : st == "cur" ? ", następny etap" : st == "zal" ? ", etap do nadrobienia" : ""}"><i>${st == "ok" ? '<svg viewBox="0 0 24 24"><path d="M5 12.500l4.500 4.500L19 7.500"/></svg>' : i + 1}</i><b>${g.n}</b>${st == "ok" ? `<s>${"★".repeat(g3)}<u>${"★".repeat(3 - g3)}</u></s>` : ""}</button>`;
  }).join("")}
  ${PU.map((p, i) => `<button class="pkt ${p.r} w${p.w}" data-p="${i}" aria-label="${p.n}" tabindex="-1"><i><svg viewBox="0 0 24 24"><path d="${ZN[p.r]}"/></svg></i><b>${p.n}</b></button>`).join("")}</div>
  <nav class="pasek" aria-label="Etapy">${M.map((g, i) => `<button data-m="${i}" class="${i < done ? (S.stars[i] ? "ok" : "zal") : i == done ? "cur" : ""}" title="${g.n}" aria-label="Pokaż: ${g.n}"><i style="background-position:${(i / M.length) * 100}% 0"></i></button>`).join("")}</nav>
  <div class="lupa"><button data-z="1" title="Przybliż" aria-label="Przybliż"><svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg></button><button data-z="-1" title="Oddal" aria-label="Oddal"><svg viewBox="0 0 24 24"><path d="M5 12h14"/></svg></button><button data-z="0" title="Cała mapa albo drużyna" aria-label="Cała mapa albo drużyna"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.500"/><path d="M15.500 8.500l-2 5-5 2 2-5z"/></svg></button><button data-z="noc" title="Dzień i noc" aria-label="Dzień i noc" aria-pressed="false"><svg viewBox="0 0 24 24"><path d="M20 14.500A8.500 8.500 0 0 1 9.500 4a8.500 8.500 0 1 0 10.500 10.500z"/></svg></button><button data-z="spis" title="Spis miejsc" aria-label="Spis miejsc" aria-expanded="false"><svg viewBox="0 0 24 24"><path d="M9 6h11M9 12h11M9 18h11M4.500 6h.01M4.500 12h.01M4.500 18h.01"/></svg></button></div>
  <div class="skala" aria-hidden="true"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="33"/><circle cx="50" cy="50" r="28"/><path class="c" d="M50 4l8 38 38 8-38 8-8 38-8-38-38-8 38-8z"/><path class="j" d="M50 4v46H42zM96 50H50V42zM50 96V50h8zM4 50h46v8z"/><text x="50" y="1">N</text></svg><i></i><b></b></div>
  <div class="dymek" role="status" hidden></div>
  <div class="spis" hidden><h3>Miejsca na mapie</h3><div></div></div>`;
  }

  /* tło ekranu głównego: te same płótna, ale bez znaczników i przycisków */
  const tlo = () => `<canvas class="kraj" aria-hidden="true"></canvas><canvas class="zywa" aria-hidden="true"></canvas><canvas class="pog" aria-hidden="true"></canvas><div class="winieta" aria-hidden="true"></div><div class="znaki"></div>`;

  /* ---- kamera ---- */
  let okno = [0, 0, 0, 0]; /* część ekranu, której nie zasłania panel: lewa, góra, prawa, dół */
  function wolne() {
    okno = [0, 0, VW, VH];
    if (tyt) return;
    const p = document.querySelector("#gra .pan");
    if (!p || !ram) return;
    const q = p.getBoundingClientRect(),
      r = ram.getBoundingClientRect();
    if (q.width < VW * 0.6 && q.left - r.left > VW * 0.35) okno[2] = q.left - r.left - 8;
    else if (!p.classList.contains("otw") && q.top - r.top > VH * 0.35) okno[3] = q.top - r.top - 4;
    okno[1] = Math.min(VH * 0.2, 118);
  }
  const kMin = () => Math.max(VW / WW, VH / WH),
    kMax = () => Math.max(kMin() * 1.4, 1.6),
    /* domyślne przybliżenie; przy miejscu blisko prawego brzegu takie, żeby nie schowało się za panelem */
    kDom = (i = scena < 0 ? nrE : scena) =>
      ogrn(Math.max((okno[2] - okno[0]) / (J * 7), (okno[3] - okno[1]) / (J * 4.8), okno[2] < VW ? (VW - okno[2] + mZ * 2.4) / (WW - etap(i)[0]) : 0), kMin(), kMax());
  /* za dolny brzeg obrazu można wyjechać tylko o tyle, ile na telefonie zasłania panel */
  /* w prawo tak samo, żeby wschód mapy dał się wysunąć spod panelu */
  const ogrX = (x, q) => ogrn(x, 0, Math.max(0, WW - (okno[2] < VW ? okno[2] + (VW - okno[2]) * 0.3 : VW) / q)),
    /* nad górny brzeg wolno zajrzeć o tyle, ile zasłania tytuł gry */
    ogrY = (y, q) => ogrn(y, (-0.62 * okno[1]) / q, Math.max(0, WH - (okno[3] < VH ? okno[3] + (VH - okno[3]) * 0.35 : VH) / q));
  const cel = (p, q) => [ogrX(p[0] - (okno[0] + okno[2]) / 2 / q, q), ogrY(p[1] - (okno[1] + okno[3]) / 2 / q, q)];
  const etap = i => pt[et[ogrn(i, 0, OST)]];
  function ustaw(x, y, q) {
    k = ogrn(q, kMin(), kMax());
    cx = ogrX(x, k);
    cy = ogrY(y, k);
    popros();
  }
  /* rysuje przy najbliższym odświeżeniu ekranu, najwyżej raz */
  function popros() {
    brud = true;
    if (raf || jedn || !ram) return;
    jedn = requestAnimationFrame(t => {
      jedn = 0;
      rys(t);
    });
  }
  /* płynny lot: przy dłuższej drodze kamera po drodze lekko się oddala */
  function lec(p, q = k, ms = 0, po) {
    cancelAnimationFrame(anim);
    kDo = 0;
    q = ogrn(q, kMin(), kMax());
    const sr = [cx + (okno[0] + okno[2]) / 2 / k, cy + (okno[1] + okno[3]) / 2 / k],
      k0 = k,
      dl = Math.hypot(p[0] - sr[0], p[1] - sr[1]) / J;
    if (bezR() || (dl < 0.02 && Math.abs(q - k) < 0.002)) {
      ustaw(...cel(p, q), q);
      po && po();
      return;
    }
    ms = ms || ogrn(520 + dl * 170 + Math.abs(Math.log(q / k0)) * 500, 420, 2300);
    const t0 = performance.now(),
      luk = ogrn((dl - 2.5) * 0.05, 0, 0.32),
      kr = t => {
        const u = ogrn((t - t0) / ms, 0, 1),
          e = gladko(u),
          z = Math.exp(Math.log(k0) + (Math.log(q) - Math.log(k0)) * e) * (1 - luk * Math.sin(Math.PI * e));
        const kk = ogrn(z, kMin(), kMax()),
          c = cel([sr[0] + (p[0] - sr[0]) * e, sr[1] + (p[1] - sr[1]) * e], kk);
        ustaw(...c, kk);
        if (u < 1) anim = requestAnimationFrame(kr);
        else po && po();
      };
    anim = requestAnimationFrame(kr);
  }
  let kCel = 0,
    kDo = 0; /* skala, do której właśnie zmierza kółko: kolejne ząbki liczą się od niej */
  function zoom(m, x, y, ms) {
    const te = performance.now(),
      q = ogrn((te < kDo ? kCel : k) * m, kMin(), kMax()),
      wx = cx + x / k,
      wy = cy + y / k;
    cancelAnimationFrame(anim);
    if (!ms || bezR()) return ustaw(wx - x / q, wy - y / q, q);
    kCel = q;
    kDo = te + ms;
    const k0 = k,
      t0 = performance.now(),
      kr = t => {
        const u = ogrn((t - t0) / ms, 0, 1),
          z = k0 * Math.pow(q / k0, 1 - Math.pow(1 - u, 3));
        ustaw(wx - x / z, wy - y / z, z);
        if (u < 1) anim = requestAnimationFrame(kr);
      };
    anim = requestAnimationFrame(kr);
  }
  /* ---- tło ekranu głównego: kamera płynie powoli nad krainą, zaczyna tam, gdzie stoi drużyna ---- */
  const LOT = [[0.262, 0.23], [0.34, 0.2], [0.42, 0.2], [0.487, 0.215], [0.515, 0.29], [0.53, 0.38], [0.5, 0.47], [0.485, 0.545], [0.56, 0.6], [0.635, 0.6], [0.7, 0.585], [0.735, 0.55], [0.67, 0.47], [0.61, 0.37], [0.665, 0.22], [0.64, 0.13], [0.54, 0.13], [0.42, 0.13], [0.3, 0.15]].map(p => [p[0] * WW, p[1] * WH]);
  const lot = s => {
    /* gładka krzywa przez punkty (Catmull-Rom), s = numer punktu z ułamkiem */
    const n = LOT.length,
      i = Math.floor(s),
      u = s - i,
      q = j => LOT[(((i + j) % n) + n) % n],
      [a, b, c, d] = [q(-1), q(0), q(1), q(2)];
    return [0, 1].map(j => 0.5 * (2 * b[j] + (c[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u * u * u));
  };
  let sL = 0, /* miejsce na trasie lotu */
    tL = 0, /* ile sekund już płynie */
    dL = [0, 0]; /* różnica między trasą a miejscem drużyny, maleje do zera */
  const kTyt = () => ogrn(VW > VH ? Math.max(VW / (J * 8), VH / (J * 5.2)) : VH / (J * 6.6), kMin(), kMax());
  function lotStart() {
    const p = etap(nrE);
    let o = 1e12;
    for (let s = 0; s < LOT.length; s += 0.05) {
      const q = lot(s),
        e = Math.hypot(q[0] - p[0], q[1] - p[1]);
      if (e < o) {
        o = e;
        sL = s;
      }
    }
    const q = lot(sL);
    dL = [p[0] - q[0], p[1] - q[1]];
    tL = 0;
  }
  function lotKlatka(dt) {
    tL += dt;
    const v = 21 * ogrn(tL / 6, 0, 1), /* tempo w pikselach obrazu na sekundę, na początku rusza łagodnie */
      a = lot(sL),
      b = lot(sL + 0.02);
    sL = (sL + ((v * dt) / (Math.hypot(b[0] - a[0], b[1] - a[1]) || 1)) * 0.02) % LOT.length;
    const p = lot(sL),
      z = Math.exp(-tL / 45),
      /* miejsce, na które patrzy kamera, wypada obok menu, a na telefonie między tytułem a przyciskami */
      ox = VW > VH ? VW * 0.66 : VW * 0.5,
      oy = VW > VH ? VH * 0.5 : VH * 0.4;
    k = kTyt();
    cx = ogrX(p[0] + dL[0] * z - ox / k, k);
    cy = ogrY(p[1] + dL[1] * z - oy / k, k);
  }
  function rozm() {
    VW = ram.clientWidth;
    VH = ram.clientHeight;
    wolne();
    pros = ram.getBoundingClientRect();
    kE = Math.min(devicePixelRatio || 1, lek() ? 1.5 : 2);
    kG = Math.min(devicePixelRatio || 1, 2);
    PW = VW + 2 * ZAP;
    PH = VH + 2 * ZAP;
    px.width = Math.round(PW * kE);
    px.height = Math.round(PH * kE);
    px.style.cssText = `left:${-ZAP}px;top:${-ZAP}px;width:${PW}px;height:${PH}px`;
    X2.setTransform(kE, 0, 0, kE, 0, 0);
    const p = gl ? cv : kv;
    p.width = Math.round(VW * kG);
    p.height = Math.round(VH * kG);
    if (!gl) {
      K2.setTransform(kG, 0, 0, kG, 0, 0);
      K2.imageSmoothingQuality = "high";
    } else FAL.w = 0;
    NAPC.length = 0;
    znB = true;
    mZ = ogrn(Math.min(VW, VH) * 0.058, 34, 52);
    kUl = 0;
    brud = true;
  }

  /* ---- mysz, palce, klawisze ---- */
  function gesty() {
    const P = new Map();
    let ciag = false,
      vx = 0,
      vy = 0,
      tt = 0,
      x0 = 0,
      y0 = 0,
      tH = 0,
      odst = 0;
    const poz = e => [e.clientX - pros.left, e.clientY - pros.top];
    ram.onpointerdown = e => {
      if (e.target.closest(".pasek,.lupa,.spis,.dymek") || (e.pointerType == "mouse" && e.button)) return;
      cancelAnimationFrame(anim);
      kDo = 0;
      if (!P.size) {
        ciag = false;
        pros = ram.getBoundingClientRect();
      }
      P.set(e.pointerId, poz(e));
      [x0, y0] = poz(e);
      vx = vy = 0;
      tt = e.timeStamp;
      if (P.size == 2) {
        const [a, b] = [...P.values()];
        odst = Math.hypot(a[0] - b[0], a[1] - b[1]);
        ciag = true;
      }
    };
    ram.onpointermove = e => {
      if (!P.has(e.pointerId)) return;
      const n = poz(e),
        s = P.get(e.pointerId);
      if (P.size == 2) {
        const pr = [...P.values()];
        P.set(e.pointerId, n);
        const [a, b] = [...P.values()],
          o = Math.hypot(a[0] - b[0], a[1] - b[1]) || 1,
          mx = (a[0] + b[0]) / 2,
          my = (a[1] + b[1]) / 2,
          ox = (pr[0][0] + pr[1][0]) / 2,
          oy = (pr[0][1] + pr[1][1]) / 2,
          q = ogrn((k * o) / (odst || o), kMin(), kMax());
        ustaw(cx + ox / k - mx / q, cy + oy / k - my / q, q);
        odst = o;
        return;
      }
      if (!ciag) {
        if (Math.hypot(n[0] - x0, n[1] - y0) < 6) return;
        ciag = true;
        try {
          ram.setPointerCapture(e.pointerId);
        } catch (x) {}
        ram.classList.add("ciag");
      }
      const dt = Math.max(6, e.timeStamp - tt),
        dx = (n[0] - s[0]) / k,
        dy = (n[1] - s[1]) / k;
      tt = e.timeStamp;
      vx = 0.6 * vx - (0.4 * dx) / dt;
      vy = 0.6 * vy - (0.4 * dy) / dt;
      P.set(e.pointerId, n);
      ustaw(cx - dx, cy - dy, k);
    };
    ram.onpointerup = ram.onpointercancel = e => {
      if (!P.delete(e.pointerId)) return;
      if (P.size) return;
      ram.classList.remove("ciag");
      if (!ciag) return;
      setTimeout(() => (ciag = false), 50);
      if (Math.hypot(vx, vy) * k > 0.08 && e.timeStamp - tt < 70 && !bezR()) {
        let p = performance.now();
        const kr = t => {
          const d = Math.min(40, t - p);
          p = t;
          ustaw(cx + vx * d, cy + vy * d, k);
          const h = Math.pow(0.9955, d);
          vx *= h;
          vy *= h;
          if (Math.hypot(vx, vy) * k > 0.02) anim = requestAnimationFrame(kr);
        };
        anim = requestAnimationFrame(kr);
      }
    };
    ram.addEventListener(
      "click",
      e => {
        if (!ciag) return;
        ciag = false;
        e.stopPropagation();
        e.preventDefault();
      },
      true
    );
    ram.addEventListener(
      "wheel",
      e => {
        if (e.target.closest(".pan,.spis")) return;
        e.preventDefault();
        const d = e.deltaY * (e.deltaMode ? 30 : 1);
        zoom(Math.exp(-ogrn(d, -160, 160) * 0.0022), ...poz(e), Math.abs(d) > 45 ? 190 : 0);
      },
      { passive: false }
    );
    ram.ondblclick = e => {
      if (!e.target.closest("button,.spis,.dymek") && !traf(...poz(e))) zoom(1.7, ...poz(e), 320);
    };
    ram.querySelectorAll(".pasek button").forEach(b => (b.onclick = () => pokaz(+b.dataset.m)));
    MN.forEach(b => {
      if (!b.classList.contains("cur")) b.onclick = () => pokaz(+b.dataset.i);
    });
    PK.forEach((b, i) => (b.onclick = () => pokazP(i)));
    /* kliknięta postać mówi, kim jest */
    ram.onclick = e => {
      if (e.target.closest("button,.spis,.dymek,a")) return;
      zamknijSpis();
      const w = ruch ? traf(...poz(e), e.pointerType == "mouse" ? 1 : 1.5) : null;
      w ? dymek(...w) : dymek(null);
    };
    ram.addEventListener("pointermove", e => {
      if (e.pointerType != "mouse" || P.size || !ruch || e.timeStamp - tH < 50) return;
      tH = e.timeStamp;
      ram.classList.toggle("jest", !e.target.closest("button,.spis,.dymek") && !!traf(...poz(e)));
    });
    spisMiejsc();
    ram.querySelectorAll(".lupa button").forEach(
      b =>
        (b.onclick = () => {
          if (b.dataset.z == "noc") {
            const n = ZYCIE.noc(!ZYCIE.noc());
            b.setAttribute("aria-pressed", !!n);
            b.classList.toggle("wl", !!n);
            brud = true;
            return;
          }
          if (b.dataset.z == "spis") {
            const o = ram.querySelector(".spis");
            o.hidden = !o.hidden;
            wolne();
            o.style.maxHeight = VH > VW && VW <= 960 ? Math.max(220, okno[3] - o.offsetTop - 10) + "px" : "";
            b.setAttribute("aria-expanded", !o.hidden);
            b.classList.toggle("wl", !o.hidden);
            return;
          }
          const z = +b.dataset.z;
          if (z) return zoom(z > 0 ? 1.45 : 1 / 1.45, (okno[0] + okno[2]) / 2, (okno[1] + okno[3]) / 2, 320);
          if (k > kMin() * 1.08) lec([WW / 2, WH / 2], kMin());
          else {
            wybrany(nrE);
            lec(etap(nrE), kDom(nrE));
          }
        })
    );
    kl = e => {
      if (!ram || e.ctrlKey || e.altKey || e.metaKey || document.getElementById("ust") || /^(INPUT|TEXTAREA)$/.test(e.target.tagName || "")) return;
      const d = e.key == "ArrowRight" ? 1 : e.key == "ArrowLeft" ? -1 : 0,
        z = e.key == "+" || e.key == "=" ? 1.3 : e.key == "-" ? 1 / 1.3 : 0;
      if (d) {
        e.preventDefault();
        pokaz(wyb == null ? ogrn(scena + d, 0, OST) : scena);
      } else if (z) zoom(z, (okno[0] + okno[2]) / 2, (okno[1] + okno[3]) / 2, 220);
    };
    addEventListener("keydown", kl);
  }
  function wybrany(i) {
    if (i == scena && wyb == null) return;
    scena = i;
    wyb = null;
    PK.forEach(b => b.classList.remove("tu"));
    PS.forEach((b, j) => b.classList.toggle("tu", j == i));
    MN.forEach((b, j) => b.classList.toggle("tu", j == i));
    zm && zm(i);
  }
  function pokaz(i) {
    wybrany(i);
    lec(etap(i), Math.max(k, kDom(i)));
  }

  /* ---- spis miejsc: kliknięcie prowadzi tam kamerę ---- */
  function spisMiejsc() {
    const o = ram.querySelector(".spis div"),
      N = { osada: "Osady", twierdza: "Twierdze", ruiny: "Dawne dzieje", las: "Lasy", gora: "Góry", woda: "Wody i przeprawy", mrok: "Kraina cienia" };
    o.innerHTML =
      `<h4>Etapy wyprawy</h4><p>${MN.map((b, i) => `<button data-e="${i}">${i + 1}. ${b.querySelector("b").textContent}</button>`).join("")}</p>` +
      Object.keys(N)
        .map(r => `<h4>${N[r]}</h4><p>${PU.map((p, i) => [p, i]).filter(q => q[0].r == r).sort((a, b) => a[0].n.localeCompare(b[0].n, "pl")).map(([p, i]) => `<button data-p="${i}">${p.n}</button>`).join("")}</p>`)
        .join("");
    o.onclick = e => {
      const b = e.target.closest("button");
      if (!b) return;
      if (VW < 900) zamknijSpis();
      b.dataset.e ? pokaz(+b.dataset.e) : pokazP(+b.dataset.p);
    };
  }
  function zamknijSpis() {
    const o = ram.querySelector(".spis"),
      b = ram.querySelector('.lupa [data-z="spis"]');
    o.hidden = true;
    b.setAttribute("aria-expanded", false);
    b.classList.remove("wl");
  }
  /* ---- dymek z podpisem postaci: idzie za nią przez kilka sekund ---- */
  let dD = null;
  function dymek(q, X, Y) {
    if (!q) {
      dD = null;
      dym_.hidden = true;
      return;
    }
    const [n, o] = ZYCIE.OPIS[q],
      [a, b] = ZYCIE.spotkany(q);
    dym_.innerHTML = `<b>${n}</b><p>${o}${ZYCIE.nocny(q)}</p><small>Spotkani na mapie: ${a} z ${b}</small>`;
    dym_.hidden = false;
    dD = { q, X: X / k + KX, Y: Y / k + KY, t: performance.now(), w: dym_.offsetWidth, h: dym_.offsetHeight };
    if (q == "wici") ZYCIE.zapal(performance.now() / 1000);
    brud = true;
    ustDymek(performance.now());
  }
  function ustDymek(t) {
    if (!dD) return;
    if (t - dD.t > 11000) return dymek(null);
    let X = (dD.X - KX) * k,
      Y = (dD.Y - KY) * k;
    const w = ZYCIE.gdzie(dD.q, ...naPl(X, Y));
    if (w) {
      [X, Y] = zPl(w[0], w[1]);
      dD.X = X / k + KX;
      dD.Y = Y / k + KY;
    }
    if (X < -40 || X > VW + 40 || Y < -40 || Y > VH + 40) return dymek(null);
    const s = dD.w / 2 + 10,
      gora = Y - dD.h - 34 > okno[1] * 0.6;
    dym_.style.transform = `translate(${ogrn(X, s, Math.max(s, okno[2] - s)).toFixed(1)}px,${(gora ? Y - 26 : Y + 26).toFixed(1)}px) translate(-50%,${gora ? "-100%" : "0"})`;
  }
  /* podziałka: tyle mil, żeby pasek miał wygodną długość */
  let miL = 0;
  function podzialka() {
    const m = (J * k) / 47.5,
      n = [20, 50, 100, 200, 400].find(q => q * m > 58) || 400,
      o = ram.querySelector(".skala"),
      d = Math.round(n * m);
    if (d == miL) return;
    miL = d;
    o.querySelector("i").style.width = d + "px";
    o.querySelector("b").textContent = n + " mil";
  }

  function pokazP(i) {
    wyb = i;
    dymek(null);
    if (PU[i].k == "amondin" && ruch) ZYCIE.zapal(performance.now() / 1000);
    PK.forEach((b, j) => b.classList.toggle("tu", j == i));
    MN.forEach(b => b.classList.remove("tu"));
    PS.forEach(b => b.classList.remove("tu"));
    kUl = 0;
    zm && zm(PU[i].k);
    wolne();
    lec([PU[i].x, PU[i].y - J * 0.12], Math.max(k, kDom() * 1.25));
  }

  /* ---- podpisy: przy każdej skali tyle nazw, ile się zmieści bez nakładania; ważniejsze mają pierwszeństwo ---- */
  const szer = {};
  /* szerokość nazwy etapu przy piśmie wielkości 1 */
  function szerE(n) {
    if (!szer[n]) {
      X2.font = `100px Fondamento, "Palatino Linotype", Georgia, serif`;
      szer[n] = X2.measureText(n).width / 100;
    }
    return szer[n];
  }
  /* zajęte prostokąty podzielone na kratki 80 px: sprawdza się tylko sąsiadów, a nie całą mapę */
  function siatka() {
    const S = new Map(),
      po = (r, f) => {
        for (let x = Math.floor(r[0] / 80); x <= Math.floor(r[2] / 80); x++) for (let y = Math.floor(r[1] / 80); y <= Math.floor(r[3] / 80); y++) if (f(x * 8192 + y)) return true;
        return false;
      };
    return {
      push: r => {
        po(r, i => {
          const L = S.get(i);
          L ? L.push(r) : S.set(i, [r]);
        });
      },
      pusto: r =>
        !po(r, i => {
          const L = S.get(i);
          if (L) for (const q of L) if (r[0] < q[2] && r[2] > q[0] && r[1] < q[3] && r[3] > q[1]) return true;
          return false;
        })
    };
  }
  function uloz() {
    kUl = k;
    if (tyt) return;
    znB = true;
    const z = J * k,
      f = VW < 700 ? 15.5 : 18,
      c = VW < 700 ? 9 : 11, /* promień znaczka */
      T = siatka(),
      wolny = r => T.pusto(r);
    const mS = mE;
    mE = Math.round(Math.max(26, mZ * ogrn(z / 95, 0.62, 1)));
    if (mE != mS || !ram.style.getPropertyValue("--m")) ram.style.setProperty("--m", mE + "px");
    const mal = ram.classList.contains("daleko"),
      ET = MN.map((b, i) => {
        const p = etap(i),
          cu = b.classList.contains("cur"),
          w = (mE * (cu ? 1.18 : 1)) / 2 + 2,
          x = p[0] * k + (BOK[i] || 0) * z,
          y = p[1] * k + Math.max(NIZ[i] * z, mE * 0.72);
        T.push([x - w, y - w, x + w, y + w]);
        return { b, i, x, y, w, cu, tu: b.classList.contains("tu"), ok: b.classList.contains("ok") };
      });
    /* miejsce stojącej drużyny jest zajęte (te same wymiary co w druzyna()) */
    if (sw < 0) {
      const nr = ogrn(nrE, 0, OST),
        [x, y] = etap(nr),
        n = GDZ[nr].length,
        h = ogrn(z * 0.2, 27, 58),
        s = ((Math.min(n, 5) - 1) * 0.33 + 0.3) * h,
        st = y * k + Math.min(NIZ[nr] * 0.62 * z, Math.max(NIZ[nr] * z, mE * 0.72) - mE * 0.66);
      T.push([x * k - s, st - h * (n > 5 ? 1.35 : 0.95), x * k + s, st]);
    }
    /* nazwa etapu: pod znacznikiem, a gdy tam ciasno, to z boku albo nad nim */
    ET.sort((a, b) => b.cu - a.cu || b.tu - a.tu || a.i - b.i).forEach(e => {
      if (mal && !e.cu && !e.tu) return;
      const h = mE * (e.cu ? 0.72 : 0.6);
      const { x, y, w } = e,
        s = szerE(MES[e.i].n) * h + 8,
        g = e.ok ? mE * 0.4 : 0,
        L = [
          ["d", [x - s / 2, y + w, x + s / 2, y + w + h + 6 + g]],
          ["p", [x + w, y - h / 2 - 2, x + w + s, y + h / 2 + 2 + g]],
          ["l", [x - w - s, y - h / 2 - 2, x - w, y + h / 2 + 2 + g]],
          ["g", [x - s / 2, y - w - h - 6 - g, x + s / 2, y - w]]
        ];
      if (MES[e.i].k == "bagna" && VW > 700) L.unshift(L.splice(1, 1)[0]);
      const M = L.find(q => wolny(q[1]));
      e.b.dataset.s = (M || L[0])[0];
      e.b.classList.toggle("bez", !M && !e.cu && !e.tu);
      if (M || e.cu || e.tu) T.push((M || L[0])[1]);
    });
    /* napisy krain ustępują etapom, a nazwy punktów szukają miejsca obok napisów */
    const T2 = siatka(),
      wolny2 = r => T.pusto(r) && T2.pusto(r);
    MEO.forEach(([q, n, w, kat], i) => {
      const p = D.obszary[q],
        o = (NAPO[i] = NAPO[i] || [1, 1]),
        r = w * 0.34 * z;
      if (!p || r < 8.5) return;
      /* gdy widać punkt o tej samej nazwie, napis krainy byłby powtórzeniem */
      const ten = PU.find(u => u.n == n);
      if (ten && z > [0, 0, 96, 150][ten.w]) {
        o[1] = 0;
        return;
      }
      const c = Math.cos((kat * Math.PI) / 180),
        d = Math.sin((kat * Math.PI) / 180),
        P = [];
      for (let s = -r * n.length * 0.36; s <= r * n.length * 0.36; s += r * 0.7) {
        const x = p[0] * WW * k + s * c,
          y = p[1] * WH * k + s * d;
        P.push([x - r * 0.36, y - r * 0.36, x + r * 0.36, y + r * 0.36]);
      }
      o[1] = P.every(wolny2) ? 1 : 0;
      if (o[1]) P.forEach(T2.push);
    });
    X2.font = `${f}px Fondamento, "Palatino Linotype", Georgia, serif`;
    const kol = PU.map((p, i) => i).sort((a, b) => (b == wyb) - (a == wyb) || PU[a].w - PU[b].w);
    for (const i of kol) {
      const p = PU[i],
        b = PK[i],
        x = p.x * k,
        y = (p.y + p.d) * k,
        tu = i == wyb;
      let st = tu || z > [0, 0, 96, 150][p.w] ? 1 : 0;
      const wo = wolny([x - c, y - c, x + c, y + c]);
      if (st && !tu && !wo) st = 0;
      const w = (szer[p.n + f] = szer[p.n + f] || X2.measureText(p.n).width) + 6,
        h = f * 0.62;
      /* kolejno: z prawej, z lewej, pod spodem, nad znaczkiem */
      const Q = [
          ["p", [x + c, y - h, x + c + w, y + h]],
          ["l", [x - c - w, y - h, x - c, y + h]],
          ["d", [x - w / 2, y + c, x + w / 2, y + c + 2 * h]],
          ["g", [x - w / 2, y - c - 2 * h, x + w / 2, y - c]]
        ],
        M = wo || tu ? Q.find(q => wolny2(q[1])) || Q.find(q => wolny(q[1])) : null;
      p.mij = !!(wo && M); /* w czasie marszu nazwa mijanego miejsca ma się gdzie zmieścić */
      if (!st && M) b.dataset.s = M[0];
      if (st) {
        T.push([x - c, y - c, x + c, y + c]);
        if (M || tu) {
          T.push(M ? M[1] : [x + c, y - h, x + c + w, y + h]);
          st = 2;
        }
        b.dataset.s = p.str = M ? M[0] : "p";
      }
      p.st = st;
      b.classList.toggle("jest", st > 0);
      b.classList.toggle("nap", st > 1);
      b.tabIndex = st ? 0 : -1;
    }
  }
  /* ---- napisy krain, gór i rzek: jakby namalowane na mapie, rosną razem z nią ---- */
  const KOL = { k: ["#fff6dc", "#2a1c08"], g: ["#f6ecdc", "#2b221c"], w: ["#dff3fb", "#0a2c44"], m: ["#ffcfae", "#1c0b06"] };
  /* czy punkt ekranu leży pod tytułem, przyciskami albo różą wiatrów */
  function podUI(x, y) {
    if (VW < 700) return y < 146 || (x > VW - 62 && y < 412);
    if (y < 122 && x < 545) return true;
    if (y < 72 && x > VW - 290) return true;
    return VH < 521 ? y > VH - 66 && x < 280 : (x < 84 && y > VH - 300) || (x < 325 && y > VH - 112);
  }
  /* ---- punkty: znaczek i nazwa rysowane na płótnie postaci z gotowych obrazków; przyciski .pkt są przezroczyste i tylko przyjmują kliknięcia,
     widać je dopiero po najechaniu, wybraniu albo gdy mija je drużyna ---- */
  const KOLP = { las: "#c6e6a2", woda: "#b9e4f5", gora: "#ece4d6", ruiny: "#dccfae", mrok: "#ffb08c" },
    CIEN = [
      [18, 0, 0.6],
      [9, 0, 0.9],
      [4, 0, 0.95],
      [2, 1, 1]
    ];
  let OBR = {};
  function obrP(kl, w, h, maluj) {
    if (OBR[kl]) return OBR[kl];
    const o = document.createElement("canvas"),
      g = o.getContext("2d");
    o.width = Math.ceil(w * kE);
    o.height = Math.ceil(h * kE);
    g.scale(kE, kE);
    maluj(g);
    return (OBR[kl] = { o, w: o.width / kE, h: o.height / kE });
  }
  const znaczek = (r, P) =>
    obrP(`${r} ${P} ${kE}`, 40, 40, g => {
      const c = KOLP[r] || "#ffe9b8",
        s = ((P - 3) * 0.66) / 24;
      g.translate(20, 20);
      g.beginPath();
      g.arc(0, 0, P / 2, 0, 7);
      g.shadowColor = "rgba(0,0,0,.5)";
      g.shadowBlur = 5 * kE;
      g.shadowOffsetY = 2 * kE;
      g.fillStyle = "rgba(24,17,8,.82)";
      g.fill();
      g.shadowColor = "transparent";
      g.strokeStyle = c;
      g.lineWidth = 1.5;
      g.beginPath();
      g.arc(0, 0, P / 2 - 0.75, 0, 7);
      g.stroke();
      g.scale(s, s);
      g.translate(-12, -12);
      g.lineWidth = 2.2;
      g.lineCap = g.lineJoin = "round";
      g.stroke(new Path2D(ZN[r]));
    });
  const nazwaP = (p, f) => {
    const kl = `${p.n} ${f} ${kE}`;
    if (OBR[kl]) return OBR[kl];
    const pis = `${f}px Fondamento, "Palatino Linotype", Georgia, serif`;
    X2.font = pis;
    const m = X2.measureText(p.n),
      a = m.fontBoundingBoxAscent || f * 0.8,
      b = m.fontBoundingBoxDescent || f * 0.25,
      q = obrP(kl, m.width + 40, f + 40, g => {
        const y = 20 + f / 2 + (a - b) / 2;
        g.font = pis;
        g.fillStyle = "#000";
        for (const [r, dy, moc] of CIEN) {
          g.shadowColor = `rgba(8,8,6,${moc})`;
          g.shadowBlur = r * kE;
          g.shadowOffsetX = 3000 * kE;
          g.shadowOffsetY = dy * kE;
          g.fillText(p.n, 20 - 3000, y);
        }
        g.shadowColor = "transparent";
        g.fillStyle = KOLP[p.r] || "#ffe9b8";
        g.fillText(p.n, 20, y);
      });
    q.t = m.width;
    return q;
  };
  function punktyR(d) {
    const P = VW < 700 ? 18 : 22,
      f = VW < 700 ? 15.5 : 18,
      kr = ruch && d ? d / 0.3 : 1; /* pojawiają się i znikają łagodnie */
    for (let i = 0; i < PU.length; i++) {
      const p = PU[i],
        X = (p.x - OX) * OK + ZAP,
        Y = (p.y + p.d - OY) * OK + ZAP,
        w = p.st > 0 && i != wyb && !PK[i]._o && !podUI(X - ZAP, Y - ZAP) ? 1 : 0,
        n = p.st > 1 ? w : 0;
      if (X < -200 || Y < -40 || X > PW + 200 || Y > PH + 40) {
        p.ai = w;
        p.ab = n;
        continue;
      }
      p.ai = p.ai == null ? w : p.ai + ogrn(w - p.ai, -kr, kr);
      p.ab = p.ab == null ? n : p.ab + ogrn(n - p.ab, -kr, kr);
      if (p.ai > 0.01) {
        const o = znaczek(p.r, P);
        X2.globalAlpha = p.ai;
        X2.drawImage(o.o, X - 20, Y - 20, o.w, o.h);
      }
      if (p.ab > 0.01) {
        const o = nazwaP(p, f),
          s = p.str,
          x = s == "p" ? X + P / 2 + 3 : s == "l" ? X - P / 2 - 3 - o.t : X - o.t / 2,
          y = s == "d" ? Y + P / 2 + 2 : s == "g" ? Y - P / 2 - 2 - f : Y - f / 2;
        X2.globalAlpha = p.ab;
        X2.drawImage(o.o, x - 20, y - 20, o.w, o.h);
      }
    }
    X2.globalAlpha = 1;
  }
  const NAPC = [];
  /* Obrazek z napisem. Przy zmianie skali stary jest chwilę rozciągany, a na nowo powstaje najwyżej jeden na raz. */
  let napW = 0;
  function napis(i, n, f, r) {
    const c = NAPC[i],
      u = c ? f / c.f : 0;
    if (c && (Math.abs(u - 1) < 0.01 || (u > 0.55 && u < 1.7 && (napW <= 0 || performance.now() - tK < 140)))) return c;
    napW--;
    const o = document.createElement("canvas"),
      g = o.getContext("2d"),
      pismo = () => {
        g.font = `${f}px Fondamento, "Palatino Linotype", Georgia, serif`;
        if ("letterSpacing" in g) g.letterSpacing = f * (r == "w" ? 0.08 : 0.2) + "px";
      };
    pismo();
    const w = g.measureText(n).width + f * 0.7,
      h = f * 1.9,
      e = Math.min(kE, 3000 / w);
    o.width = Math.ceil(w * e);
    o.height = Math.ceil(h * e);
    g.scale(e, e);
    pismo();
    g.textAlign = "center";
    g.textBaseline = "middle";
    g.lineJoin = "round";
    g.globalAlpha = 0.47;
    g.strokeStyle = KOL[r][1];
    g.lineWidth = Math.max(2, f * 0.13);
    g.strokeText(n, w / 2, h / 2);
    g.globalAlpha = 1;
    g.fillStyle = KOL[r][0];
    g.fillText(n, w / 2, h / 2);
    return (NAPC[i] = { o, f, w, h });
  }
  /* na ekranie głównym nazwy krain znikają pod tytułem i pod menu */
  const nadMenu = (ex, Y, ey) => (VW > VH ? (VH > 520 ? ogrn((ex - VW * 0.4) / 120, 0, 1) : 0) : ogrn((Y - ey - VH * 0.2) / 50, 0, 1) * ogrn((VH * 0.62 - Y - ey) / 50, 0, 1));
  function napisy() {
    const z = J * k,
      zb = ogrn((z - 150) / 110, 0, 1); /* z bliska bledną, żeby nie zasłaniały krajobrazu */
    napW = 1;
    for (let i = 0; i < MEO.length; i++) {
      const [q, n, w, kat, r] = MEO[i],
        p = D.obszary[q],
        na = NAPO[i] || [1, 1];
      na[0] = ruch ? na[0] + ogrn(na[1] - na[0], -0.07, 0.07) : na[1];
      if (!p || na[0] < 0.02) continue;
      const f = w * 0.34 * z,
        [X, Y] = E(p[0] * WW, p[1] * WH),
        o = f * n.length * 0.6;
      if (f < 8.5 || X < -o || X > PW + o || Y < -o || Y > PH + o) continue;
      /* nazwa krainy blednie, gdy wjeżdża pod tytuł gry albo pod różę wiatrów i podziałkę */
      const kr = (kat * Math.PI) / 180,
        ex = X - ZAP - Math.abs(Math.cos(kr)) * o,
        ey = Math.abs(Math.sin(kr)) * o + f * 0.4,
        gor = tyt ? nadMenu(ex, Y - ZAP, ey) : ex < (VW < 700 ? VW : 545) ? ogrn((Y - ZAP - ey - (VW < 700 ? 124 : 92)) / 46, 0, 1) : 1,
        dol = !tyt && VW >= 700 && VH > 520 && ex < 260 ? ogrn((VH - 104 - Y + ZAP - ey) / 40, 0, 1) : 1,
        wid = gor * dol;
      if (wid < 0.03) continue;
      const c = napis(i, n, f, r),
        u = f / c.f;
      X2.save();
      X2.translate(X, Y);
      if (kat) X2.rotate(kr);
      X2.globalAlpha = wid * na[0] * ogrn((f - 8) / 4, 0, 1) * (0.86 - 0.34 * zb);
      X2.drawImage(c.o, (-c.w * u) / 2, (-c.h * u) / 2, c.w * u, c.h * u);
      X2.restore();
    }
    X2.globalAlpha = 1;
  }

  /* ---- WebGL: kraina, a na niej efekty ----
     Kafle to prostokąty z teksturami. Fale, chmury i żar liczy osobny program do mniejszej tekstury (FAL) co PRZERWA ms i z zapasem na brzegach,
     więc przy przesuwaniu wystarczy ją przesunąć. Ostatni program składa całość i dokłada mgłę na brzegach mapy oraz winietę. */
  const VSK = "attribute vec2 p;uniform vec4 Q;varying vec2 v;void main(){v=p*.5+.5;gl_Position=vec4((Q.xy+v*Q.zw)*vec2(2.,-2.)+vec2(-1.,1.),0.,1.);}",
    FSK = "precision mediump float;varying vec2 v;uniform sampler2D T;uniform float a;void main(){gl_FragColor=texture2D(T,v,-.6)*a;}",
    FSZ = `precision highp float;varying vec2 v;uniform sampler2D F;uniform vec4 K,G;uniform vec2 R;uniform float fa;
void n(inout vec4 o,vec3 c,float a){o=vec4(o.rgb*(1.-a)+c*a,o.a*(1.-a)+a);}
void main(){vec2 u=K.xy+v*K.zw,q=(u-G.xy)/G.zw;vec4 o=vec4(0.),e=texture2D(F,vec2(q.x,1.-q.y))*fa;vec3 m=vec3(.1686,.2275,.2588),c=vec3(.078,.047,.016);
 n(o,m,1.-smoothstep(0.,.9,u.y*22.8));n(o,m,1.-clamp((1.-u.x)*40.,0.,1.));o=vec4(e.rgb+o.rgb*(1.-e.a),e.a+o.a*(1.-e.a));
 n(o,c,.5*clamp((length((v-vec2(.5,.46))/vec2(.7071,.7637))-.58)/.42,0.,1.));vec2 s=smoothstep(-90.,90.,min(v,1.-v)*R);n(o,c,.4*(1.-s.x*s.y));gl_FragColor=o;}`;
  const VS = "attribute vec2 p;varying vec2 v;void main(){v=p*vec2(.5,-.5)+.5;gl_Position=vec4(p,0.,1.);}";
  const FS = `precision highp float;varying vec2 v;uniform sampler2D M,R;uniform vec4 K;uniform float t,zb,ch;
float h(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),f.x),f.y);}
float fb(vec2 p){float a=0.,w=.5;for(int i=0;i<4;i++){a+=w*n(p);p=p*2.03+vec2(3.1,1.7);w*=.5;}return a;}
void kl(inout vec4 o,vec3 c,float a){a=clamp(a,0.,1.);o=vec4(o.rgb*(1.-a)+c*a,o.a*(1.-a)+a);}
void main(){vec2 u=K.xy+v*K.zw,g=u*vec2(36.,22.8);vec3 m=texture2D(M,u).rgb,r=texture2D(R,u).rgb;m.rb*=smoothstep(.0,.03,min(u.y,1.-u.x));vec4 o=vec4(0.);
 if(m.r>.02){float d=m.g,gleb=smoothstep(.02,.5,d);
  float w=n(g*vec2(7.,13.)+vec2(t*.10,-t*.07)),w2=n(g*vec2(17.,31.)-vec2(t*.13,t*.09));
  kl(o,vec3(.02,.12,.20),m.r*gleb*.22*w);
  float b=smoothstep(.80,.97,1.-abs(w-w2)*1.25);kl(o,vec3(.62,.86,.92),m.r*b*(.02+.05*gleb)*smoothstep(.35,.75,n(g*vec2(.8,1.3)+vec2(t*.02,-t*.015))));
  if(d>.004){float f=fract(d*7.5+t*.055+.35*n(g*2.2)),l=smoothstep(.0,.10,f)*smoothstep(.26,.10,f)*smoothstep(.30,.03,d)*(.35+.65*n(g*7.+t*.15));kl(o,vec3(.95,1.,.98),l*.58*m.r);
   float s=pow(n(g*vec2(38.,70.)+vec2(t*.35,-t*.25)),24.)*smoothstep(.52,.80,n(g*vec2(.9,1.5)+vec2(t*.03,t*.02)));o+=vec4(1.,.90,.68,0.)*s*gleb*.9*m.r;}
  else{float q=n(vec2(g.x*16.,g.y*13.-t*1.1))*n(g*22.+vec2(0.,-t*1.5));kl(o,vec3(.88,.97,1.),m.r*smoothstep(.30,.62,q)*.5);}}
 float puls=.62+.38*sin(t*.55+3.*n(g*2.)+g.x);o+=vec4(1.,.36,.07,0.)*m.b*(.30+.45*n(g*vec2(9.,9.)-vec2(0.,t*.35)))*puls;
 o+=vec4(.42,.09,.02,0.)*r.r*.14*(.7+.3*sin(t*.4));
 kl(o,vec3(.62,.74,.66),r.g*.34*smoothstep(.35,.75,fb(g*vec2(1.5,2.4)+vec2(t*.035,0.))));
 vec2 cg=g*.36+vec2(-t*.011,t*.003);float c=smoothstep(.54,.84,fb(cg)),cs=smoothstep(.54,.84,fb(cg+vec2(-.10,-.16)));
 float bl=ch*(1.-.75*zb);kl(o,vec3(.03,.06,.13),cs*.26*(1.-.6*r.r)*(1.-.35*zb));kl(o,mix(vec3(1.,.985,.95),vec3(.27,.17,.15),r.r*.9),c*.46*bl);
 vec2 e=min(u,1.-u);float kr=smoothstep(.05,.0,e.x)*.75+smoothstep(.07,.0,e.y)*.75;kl(o,vec3(.90,.88,.82),kr*(.35+.75*fb(g*.8+vec2(t*.02,0.))));
 gl_FragColor=o;}`;
  const FAL = { w: 0, h: 0, t: -1e9, od: 0, x: 0, y: 0, sw: 1, sh: 1, jest: false }; /* fale i chmury: rozmiar, kiedy liczone, jaki kawałek świata obejmują */
  let PG = {},
    T0 = null; /* tekstura całej krainy z daleka */
  function karta() {
    const g = cv.getContext("webgl2", { alpha: false, antialias: false, depth: false, stencil: false, failIfMajorPerformanceCaveat: true });
    if (!g) return false;
    try {
      const prog = (vs, fs, L) => {
        const p = g.createProgram();
        for (const [q, s] of [
          [g.VERTEX_SHADER, vs],
          [g.FRAGMENT_SHADER, fs]
        ]) {
          const o = g.createShader(q);
          g.shaderSource(o, s);
          g.compileShader(o);
          if (!g.getShaderParameter(o, g.COMPILE_STATUS)) throw g.getShaderInfoLog(o);
          g.attachShader(p, o);
        }
        g.bindAttribLocation(p, 0, "p");
        g.linkProgram(p);
        if (!g.getProgramParameter(p, g.LINK_STATUS)) throw "program";
        const o = { p };
        for (const x of L.split(" ")) o[x] = g.getUniformLocation(p, x);
        return o;
      };
      PG = { kaf: prog(VSK, FSK, "Q T a"), fal: prog(VS, FS, "M R K t zb ch"), zl: prog(VS, FSZ, "F K G R fa") };
    } catch (e) {
      console.warn("mapa bez karty graficznej:", e);
      return false;
    }
    g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer());
    g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), g.STATIC_DRAW);
    g.enableVertexAttribArray(0);
    g.vertexAttribPointer(0, 2, g.FLOAT, false, 0, 0);
    g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL, g.NONE);
    g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
    g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA);
    g.clearColor(43 / 255, 58 / 255, 66 / 255, 1);
    const r = ram;
    cv.addEventListener("webglcontextlost", () => {
      if (gl !== g || r !== ram) return;
      /* karta zabrała pamięć: dalej rysuje zwykłe płótno */
      gl = null;
      zwolnij();
      r.classList.remove("gl");
      wezMala();
      rozm();
      popros();
    });
    gl = g;
    FAL.jest = false;
    FAL.w = 0;
    r.classList.add("gl");
    return true;
  }
  function tekstura(b, mip) {
    const g = gl,
      t = g.createTexture();
    g.activeTexture(g.TEXTURE0);
    g.bindTexture(g.TEXTURE_2D, t);
    g.texParameteri(g.TEXTURE_2D, g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE);
    g.texParameteri(g.TEXTURE_2D, g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE);
    g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MIN_FILTER, mip ? g.LINEAR_MIPMAP_LINEAR : g.LINEAR);
    g.texParameteri(g.TEXTURE_2D, g.TEXTURE_MAG_FILTER, g.LINEAR);
    g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, g.RGBA, g.UNSIGNED_BYTE, b);
    if (mip) g.generateMipmap(g.TEXTURE_2D);
    return t;
  }
  /* efekty: dopiero gdy wczytają się maski wody, lawy i popiołów */
  function ruszaj() {
    const g = gl;
    if (!g) return;
    Promise.all([bitmapa("mapa-maska"), bitmapa("mapa-mrok")])
      .then(L => {
        if (g !== gl) return;
        [FAL.M, FAL.R] = L.map(b => tekstura(b));
        L.forEach(b => b.close && b.close());
        FAL.fb = g.createFramebuffer();
        FAL.jest = true;
        FAL.od = 0;
        FAL.w = 0;
        brud = true;
      })
      .catch(e => console.warn("mapa bez efektów:", e));
  }
  function fale(t) {
    const g = gl,
      q = lek() ? 0.62 : 0.8,
      m = 0.08; /* zapas na przesuwanie */
    if (!FAL.w) {
      FAL.w = Math.round(VW * (1 + 2 * m) * q);
      FAL.h = Math.round(VH * (1 + 2 * m) * q);
      if (FAL.T) g.deleteTexture(FAL.T);
      FAL.T = g.createTexture();
      g.activeTexture(g.TEXTURE0);
      g.bindTexture(g.TEXTURE_2D, FAL.T);
      for (const [a, b] of [
        [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE],
        [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE],
        [g.TEXTURE_MIN_FILTER, g.LINEAR],
        [g.TEXTURE_MAG_FILTER, g.LINEAR]
      ])
        g.texParameteri(g.TEXTURE_2D, a, b);
      g.texImage2D(g.TEXTURE_2D, 0, g.RGBA, FAL.w, FAL.h, 0, g.RGBA, g.UNSIGNED_BYTE, null);
      g.bindFramebuffer(g.FRAMEBUFFER, FAL.fb);
      g.framebufferTexture2D(g.FRAMEBUFFER, g.COLOR_ATTACHMENT0, g.TEXTURE_2D, FAL.T, 0);
    }
    FAL.t = t;
    FAL.od = FAL.od || t;
    FAL.sw = (VW * (1 + 2 * m)) / k / WW;
    FAL.sh = (VH * (1 + 2 * m)) / k / WH;
    FAL.x = (KX - (VW * m) / k) / WW;
    FAL.y = (KY - (VH * m) / k) / WH;
    g.bindFramebuffer(g.FRAMEBUFFER, FAL.fb);
    g.viewport(0, 0, FAL.w, FAL.h);
    g.disable(g.BLEND);
    const u = PG.fal;
    g.useProgram(u.p);
    g.activeTexture(g.TEXTURE1);
    g.bindTexture(g.TEXTURE_2D, FAL.R);
    g.activeTexture(g.TEXTURE0);
    g.bindTexture(g.TEXTURE_2D, FAL.M);
    g.uniform1i(u.M, 0);
    g.uniform1i(u.R, 1);
    g.uniform4f(u.K, FAL.x, FAL.y, FAL.sw, FAL.sh);
    g.uniform1f(u.t, (t / 1000) % 5000);
    g.uniform1f(u.zb, ogrn((k / kMin() - 1) / 1.6, 0, 1));
    g.uniform1f(u.ch, lek() ? 0.7 : 1);
    g.drawArrays(g.TRIANGLE_STRIP, 0, 4);
    g.bindFramebuffer(g.FRAMEBUFFER, null);
  }
  /* wolna = w tej klatce nie rysowano postaci, więc jest czas na fale; zwraca true, gdy trzeba rysować dalej */
  function obraz(t, wolna) {
    const g = gl,
      s = k * kG;
    let dalej = wyslij(t, wolna ? 2 : 1);
    if (FAL.jest && ruch) {
      const a = VW / k / WW,
        b = VH / k / WH,
        poza = KX / WW < FAL.x || KY / WH < FAL.y || KX / WW + a > FAL.x + FAL.sw || KY / WH + b > FAL.y + FAL.sh || Math.abs(FAL.sw / a / 1.16 - 1) > 0.2;
      if (!FAL.w || poza || t - FAL.t >= (wolna ? PRZERWA - 1 : 2 * PRZERWA)) fale(t);
    }
    g.viewport(0, 0, cv.width, cv.height);
    g.disable(g.BLEND);
    const u = PG.kaf;
    g.useProgram(u.p);
    g.uniform1i(u.T, 0);
    g.activeTexture(g.TEXTURE0);
    const kawalek = (T, x, y, w, h, a) => {
        g.bindTexture(g.TEXTURE_2D, T);
        g.uniform4f(u.Q, ((x - KX) * k) / VW, ((y - KY) * k) / VH, (w * k) / VW, (h * k) / VH);
        g.uniform1f(u.a, a);
        g.drawArrays(g.TRIANGLE_STRIP, 0, 4);
      },
      naE = q => (q.x - KX) * k < VW && (q.y - KY) * k < VH && (q.x + q.w - KX) * k > 0 && (q.y + q.h - KY) * k > 0,
      kaf = s > PROG ? KAF.filter(naE) : [];
    if (!kaf.length || kaf.some(q => !q.tex || q.o < 1) || KX < 0 || KY < 0 || KX + VW / k > WW || KY + VH / k > WH) {
      g.clear(g.COLOR_BUFFER_BIT);
      if (T0) kawalek(T0, 0, 0, WW, WH, 1);
    }
    g.enable(g.BLEND);
    const moc = ogrn((s - 0.72) / 0.2, 0, 1);
    for (const [L, m] of [
      [kaf, 1],
      [moc ? DOK.filter(naE) : [], moc]
    ])
      for (const q of L) {
        if (!q.tex) continue;
        q.o = ruch ? ogrn((t - q.t0) / 380, 0, 1) : 1;
        if (q.o < 1) dalej = true;
        kawalek(q.tex, q.x, q.y, q.w, q.h, q.o * m);
      }
    const c = PG.zl;
    g.useProgram(c.p);
    g.uniform1i(c.F, 0);
    const fa = FAL.jest && FAL.w && ruch ? ogrn((t - FAL.od) / 1400, 0, 1) : 0;
    if (fa) g.bindTexture(g.TEXTURE_2D, FAL.T);
    g.uniform4f(c.K, KX / WW, KY / WH, VW / k / WW, VH / k / WH);
    g.uniform4f(c.G, FAL.x, FAL.y, FAL.sw, FAL.sh);
    g.uniform2f(c.R, VW, VH);
    g.uniform1f(c.fa, fa);
    g.drawArrays(g.TRIANGLE_STRIP, 0, 4);
    return dalej;
  }

  /* ---- płótno 2D ---- */
  const spr = {},
    kula = c => {
      if (spr[c]) return spr[c];
      const o = document.createElement("canvas");
      o.width = o.height = 64;
      const g = o.getContext("2d"),
        d = g.createRadialGradient(32, 32, 0, 32, 32, 32);
      d.addColorStop(0, c);
      d.addColorStop(0.35, c + "88");
      d.addColorStop(1, c + "00");
      g.fillStyle = d;
      g.fillRect(0, 0, 64, 64);
      return (spr[c] = o);
    };
  let DYM = [],
    ISK = [],
    PTA = [];
  function siej() {
    DYM = [];
    ISK = [];
    PTA = [];
    const g = lek() ? 0.5 : 1;
    for (let i = 0; i < 34 * g; i++) DYM.push({ w: 1, f: i / (34 * g), s: los(0.8, 1.3), o: los(-1, 1) });
    D.dym.forEach((d, i) => {
      if (!lek() || i % 3 == 0) for (let j = 0; j < 3; j++) DYM.push({ w: 0, d, f: (j + Math.random()) / 4, s: los(0.8, 1.2), o: los(-1, 1) });
    });
    for (let i = 0; i < 60 * g; i++) ISK.push({ f: Math.random(), o: los(-1, 1), v: los(0.7, 1.4), h: los(0.5, 1.3) });
    for (let i = 0; i < 8; i++) PTA.push({ x: los(0, 36), y: los(1, HJ - 1.6), v: los(0.12, 0.2), n: 4 + ((Math.random() * 5) | 0), f: los(0, 6), kat: los(-0.35, 0.35) });
  }
  /* świat → płótno postaci; naPl: ekran → płótno postaci; zPl: z powrotem na ekran */
  const E = (x, y) => [(x - OX) * OK + ZAP, (y - OY) * OK + ZAP],
    naPl = (X, Y) => [(X / k + KX - OX) * OK + ZAP, (Y / k + KY - OY) * OK + ZAP],
    zPl = (X, Y) => [((X - ZAP) / OK + OX - KX) * k, ((Y - ZAP) / OK + OY - KY) * k];
  /* kto jest pod tym punktem ekranu: [klucz, x, y] albo null */
  function traf(X, Y, zapas) {
    const w = ZYCIE.trafiony(...naPl(X, Y), zapas);
    return w && [w[0], ...zPl(w[1], w[2])];
  }

  /* ---- obraz krainy: mała mapa zawsze pod spodem, kafle i dokładne budowle dokładane przy zbliżeniu ---- */
  let kE = 1, /* gęstość płótna postaci */
    kG = 1, /* gęstość obrazu krainy */
    mala = null,
    mini = null;
  const PROG = 0.36, /* od tej skali mała mapa nie wystarcza i dochodzą kafle */
    GT = []; /* obrazy rozpakowane i czekające na wysłanie do karty */
  const KAF = [];
  for (let j = 0; j < D.kafle.ny; j++) for (let i = 0; i < D.kafle.nx; i++) KAF.push({ n: `mapa/k-${i}-${j}`, x: i * D.kafle.w, y: j * D.kafle.h, w: Math.min(D.kafle.w + D.kafle.z, WW - i * D.kafle.w), h: Math.min(D.kafle.h + D.kafle.z, WH - j * D.kafle.h), o: 0 });
  const DOK = D.dokladne.map(q => ({ n: "mapa/d-" + q[0], x: q[1] * WW, y: q[2] * WH, w: q[3] * WW, h: q[4] * WH, o: 0 }));
  /* Obraz rozpakowany poza głównym wątkiem, żeby mapa się przy tym nie zacinała. Gdy strona nie pozwala na fetch, zostaje zwykły Image. */
  const OPB = { premultiplyAlpha: "premultiply", colorSpaceConversion: "none" };
  let bezF = false;
  async function bitmapa(n, w, h) {
    const o = w ? { ...OPB, resizeWidth: w, resizeHeight: h, resizeQuality: "medium" } : OPB;
    if (!bezF) {
      const u = await OBRAZY.adres(n);
      let r = null;
      try {
        r = await fetch(u);
      } catch (e) {
        bezF = true;
      }
      if (r && r.ok) return createImageBitmap(await r.blob(), o);
    }
    const im = await OBRAZY.obrazek(n);
    try {
      await im.decode();
    } catch (e) {}
    return createImageBitmap(im, o);
  }
  let wToku = 0,
    tP = -1e9,
    sesja = 0;
  async function pobierz(q, lod) {
    const se = sesja;
    wToku++;
    q.lad = lod;
    try {
      const b = await (lod == 1 ? bitmapa(q.n, Math.round(q.w / 2), Math.round(q.h / 2)) : bitmapa(q.n));
      if (se != sesja || !ram) b.close();
      else if (gl) GT.push({ q, b, lod });
      else {
        q.im = b;
        q.lod = 2;
        q.lad = 0;
        q.o = 0;
        q.t0 = performance.now();
      }
    } catch (e) {
      if (se == sesja) q.lad = 9; /* nie ma takiego obrazu: zostaje mała mapa */
    }
    wToku--;
    if (se == sesja) popros();
  }
  /* zamawia obrazy potrzebne na ekranie i tuż za nim, najbliższe najpierw; dawno nieoglądane zwalnia */
  function potrzebne(t) {
    if (ruch && t - tP < 60) return;
    tP = t;
    const s = k * kG,
      chce = !gl || s > (lek() ? 0.75 : 0.56) ? 2 : 1, /* z daleka wystarczą kafle o połowę mniejsze */
      L = [];
    let mb = 0;
    for (const [Z, prog, zapas, lod] of [
      [KAF, gl ? PROG : mala ? 0.3 : 0, VW * 0.4, chce],
      [DOK, 0.72, VW * 0.2, 2]
    ])
      for (const q of Z) {
        const X = (q.x + q.w / 2 - KX) * k - VW / 2,
          Y = (q.y + q.h / 2 - KY) * k - VH / 2,
          d = Math.max(Math.abs(X) - (q.w * k + VW) / 2, Math.abs(Y) - (q.h * k + VH) / 2);
        mb += q.lod ? (q.lod == 1 ? 0.25 : 1) * q.w * q.h * (Z === DOK ? 4 : 1) * 5.4e-6 : 0;
        if (s <= prog || d > zapas) continue;
        q.t = t;
        if ((q.lod || 0) < lod && !q.lad) L.push([Math.max(d, 0) * 4 + Math.hypot(X, Y) + (Z === DOK ? 1e5 : 0), q, lod]); /* najpierw teren, potem dokładne budowle */
      }
    L.sort((a, b) => a[0] - b[0]);
    for (const [, q, lod] of L) {
      if (wToku + GT.length >= 5) break;
      pobierz(q, lod);
    }
    const st = [...KAF, ...DOK].filter(q => q.lod && t - q.t > 400).sort((a, b) => a.t - b.t);
    for (const q of st) {
      if (t - q.t < 25000 && mb < (lek() ? 110 : 280)) break;
      mb -= (q.lod == 1 ? 0.25 : 1) * q.w * q.h * 5.4e-6;
      if (q.tex) gl.deleteTexture(q.tex);
      if (q.im) q.im.close();
      q.tex = q.im = null;
      q.lod = 0;
    }
  }
  /* wysyła na kartę najwyżej kilka obrazów na klatkę */
  function wyslij(t, ile) {
    while (ile-- && GT.length) {
      const { q, b, lod } = GT.shift(),
        T = tekstura(b, true);
      b.close();
      if (q.tex) gl.deleteTexture(q.tex);
      else {
        q.o = 0;
        q.t0 = t;
      }
      q.tex = T;
      q.lod = lod;
      q.lad = 0;
    }
    return GT.length > 0;
  }
  function zwolnij() {
    sesja++;
    wToku = 0;
    GT.splice(0).forEach(x => x.b.close());
    for (const q of [...KAF, ...DOK]) {
      if (q.im) q.im.close();
      q.tex = q.im = null;
      q.lod = q.lad = 0;
    }
    T0 = null;
    FAL.jest = false;
    FAL.T = null;
    FAL.w = 0;
  }
  function wezMala() {
    const se = sesja,
      daj = b => {
        if (se != sesja || !ram) return;
        if (gl) {
          const st = T0;
          T0 = tekstura(b, true);
          if (st) gl.deleteTexture(st);
        }
        if (!gl || !lek()) mala = b;
        else if (mini) b.close();
        else
          /* telefon trzyma tylko zmniejszony obraz, żeby po powrocie z etapu kraina była od razu */
          createImageBitmap(b, { ...OPB, resizeWidth: 1280, resizeHeight: Math.round((1280 * WH) / WW), resizeQuality: "medium" })
            .then(m => (mini = m))
            .catch(() => {})
            .then(() => b.close());
        popros();
      };
    if (gl && mini && !mala) T0 = tekstura(mini, true);
    mala ? daj(mala) : bitmapa("mapa-mala").then(daj).catch(() => {});
  }
  /* kraina bez WebGL2: zwykłe płótno; zwraca true, gdy coś się jeszcze wyłania i trzeba rysować dalej */
  function podklad() {
    const g = K2,
      s = k * kG;
    let dalej = false;
    g.globalAlpha = 1;
    g.fillStyle = "#2b3a42";
    g.fillRect(0, 0, VW, VH);
    if (mala) g.drawImage(mala, -KX * k, -KY * k, WW * k, WH * k);
    for (const [L, prog, moc] of [
      [KAF, mala ? 0.3 : 0, 1],
      [DOK, 0.72, ogrn((s - 0.72) / 0.2, 0, 1)]
    ])
      for (const q of L) {
        const X = (q.x - KX) * k,
          Y = (q.y - KY) * k,
          w = q.w * k,
          h = q.h * k;
        if (!q.im || s <= prog || X > VW || Y > VH || X + w < 0 || Y + h < 0) continue;
        q.o = ruch ? ogrn((performance.now() - q.t0) / 380, 0, 1) : 1;
        if (q.o < 1) dalej = true;
        g.globalAlpha = q.o * moc;
        g.drawImage(q.im, X, Y, w, h);
      }
    g.globalAlpha = 1;
    /* mgła za północnym i wschodnim brzegiem mapy */
    const m = J * 0.9 * k,
      Y0 = -KY * k,
      XK = (WW - KX) * k;
    if (Y0 + m > 0) {
      const d = g.createLinearGradient(0, Y0, 0, Y0 + m);
      for (const [a, b] of [[0, 1], [0.2, 0.9], [0.5, 0.5], [0.8, 0.12], [1, 0]]) d.addColorStop(a, `rgba(43,58,66,${b})`);
      g.fillStyle = d;
      g.fillRect(0, 0, VW, Math.max(0, Y0 + m));
    }
    if (XK - m < VW) {
      const d = g.createLinearGradient(XK - m, 0, XK, 0);
      d.addColorStop(0, "rgba(43,58,66,0)");
      d.addColorStop(1, "rgba(43,58,66,1)");
      g.fillStyle = d;
      g.fillRect(XK - m, 0, VW - XK + m, VH);
    }
    return dalej;
  }
  function zywe(t, dt) {
    const s = t / 1000,
      z = J * k;
    /* dym z krateru i kominów */
    for (const p of DYM) {
      p.f += dt * (p.w ? 0.055 : 0.13) * p.s;
      if (p.f > 1) p.f -= 1;
      const o = p.w ? D.krater : p.d,
        [X, Y] = E(o[0] * WW, o[1] * WH),
        f = p.f;
      if (!p.w && (z < 62 || X < -z || X > PW + z || Y < -z || Y > PH + z)) continue;
      const wy = p.w ? 1.7 : 0.24,
        ro = (p.w ? 0.13 + 0.5 * f : 0.012 + 0.036 * f) * z * p.s,
        x = X + (f * f * (p.w ? 1.25 : 0.16) + p.o * 0.07 * f * (p.w ? 1.6 : 0.4) + 0.03 * Math.sin(s * 0.7 + p.o * 9) * f) * z,
        y = Y - f * wy * (1 - 0.25 * f) * z;
      if (x < -ro || x > PW + ro || y < -ro || y > PH + ro) continue;
      X2.globalAlpha = Math.sin(Math.PI * Math.pow(f, 0.55)) * (p.w ? 0.42 : 0.34);
      X2.drawImage(kula(p.w ? (f < 0.12 ? "#8a4a33" : f < 0.3 ? "#5a4742" : "#4a4244") : "#efe9df"), x - ro, y - ro, 2 * ro, 2 * ro);
    }
    /* żar i iskry nad kraterem */
    {
      const [X, Y] = E(D.krater[0] * WW, D.krater[1] * WH);
      if (X > -z && X < PW + z && Y > -z * 2 && Y < PH + z) {
        const r = z * (0.62 + 0.05 * Math.sin(s * 1.1) + 0.03 * Math.sin(s * 2.7));
        X2.globalCompositeOperation = "lighter";
        X2.globalAlpha = 0.5;
        X2.drawImage(kula("#ff5a14"), X - r, Y - r, 2 * r, 2 * r);
        for (const p of ISK) {
          p.f += dt * 0.2 * p.v;
          if (p.f > 1) p.f -= 1;
          const f = p.f,
            x = X + p.o * (0.1 + 0.38 * f) * z + Math.sin(s * 1.6 + p.o * 20) * 0.03 * z,
            y = Y - (f * 1.5 - f * f * 0.75) * p.h * z,
            q = Math.max(1, 0.02 * z) * (1.3 - f);
          X2.globalAlpha = 0.9 * (1 - f) * ogrn(f * 12, 0, 1);
          X2.drawImage(kula("#ffb050"), x - q * 2, y - q * 2, q * 4, q * 4);
        }
        X2.globalCompositeOperation = "source-over";
      }
    }
    /* błędne ogniki */
    X2.globalCompositeOperation = "lighter";
    D.ogniki.forEach((p, i) => {
      const [X, Y] = E(p[0] * WW + Math.sin(s * 0.31 + i * 2) * 0.09 * J, p[1] * WH + Math.sin(s * 0.47 + i) * 0.05 * J),
        q = z * 0.13;
      X2.globalAlpha = 0.25 + 0.55 * Math.max(0, Math.sin(s * 0.5 + i * 1.7));
      X2.drawImage(kula("#7dffd0"), X - q, Y - q, 2 * q, 2 * q);
    });
    X2.globalCompositeOperation = "source-over";
    /* klucze ptaków */
    X2.lineCap = "round";
    for (const b of PTA) {
      b.x += dt * b.v * Math.cos(b.kat);
      b.y += dt * b.v * Math.sin(b.kat) * 0.6;
      if (b.x > 36.6 || b.y < -0.4 || b.y > HJ + 0.4) {
        b.x = -0.5;
        b.y = los(1, HJ - 1.6);
        b.kat = los(-0.35, 0.35);
      }
      for (let i = 0; i < b.n; i++) {
        const r = i % 2 ? 1 : -1,
          j = (i + 1) >> 1,
          [X, Y] = E((b.x - j * 0.085) * J, (b.y + r * j * 0.05 + 0.012 * Math.sin(s * 0.9 + i)) * J),
          w = 0.034 * z,
          m = Math.sin(s * 5.2 + b.f + i * 0.8) * 0.5;
        if (X < -20 || X > PW + 20 || Y < -20 || Y > PH + 60) continue;
        for (const [ox, oy, c, a] of [
          [0.1 * z, 0.16 * z, "#000", 0.16],
          [0, 0, "#fbf7ee", 0.95]
        ]) {
          X2.globalAlpha = a;
          X2.strokeStyle = c;
          X2.lineWidth = Math.max(1, 0.0095 * z);
          X2.beginPath();
          X2.moveTo(X + ox - w, Y + oy - w * m);
          X2.quadraticCurveTo(X + ox - w * 0.4, Y + oy - w * (0.25 + m * 0.5), X + ox, Y + oy);
          X2.quadraticCurveTo(X + ox + w * 0.4, Y + oy - w * (0.25 + m * 0.5), X + ox + w, Y + oy - w * m);
          X2.stroke();
        }
      }
    }
    X2.globalAlpha = 1;
  }
  /* kropki szlaku: wszystkie jednakowe idą jednym rysunkiem, bo jest ich kilkaset */
  function kropki(L, dy, a, b, kolor, moc) {
    if (!L.length) return;
    X2.globalAlpha = moc;
    X2.fillStyle = kolor;
    X2.beginPath();
    for (let i = 0; i < L.length; i += 2) {
      const X = L[i],
        Y = L[i + 1] + dy;
      X2.moveTo(X + a, Y);
      X2.ellipse(X, Y, a, b, 0, 0, 2 * Math.PI);
    }
    X2.fill();
  }
  function droga(t) {
    const do_ = sw >= 0 ? sw : DR[et[ogrn(nrE, 0, OST)]],
      q = ogrn(k * 1.35, 0.55, 1.15),
      G = kula("#ffb63a"),
      prz = [[], []], /* przebyta droga: na wierzchu i pod górami */
      dal = [[], []],
      bl = [];
    for (const [x, y, s] of KR) {
      const X = (x - OX) * OK + ZAP,
        Y = (y - OY) * OK + ZAP;
      if (X < -20 || X > PW + 20 || Y < -20 || Y > PH + 20) continue;
      const pod = s > TUN[0] && s < TUN[1] ? 1 : 0;
      (s <= do_ ? prz : dal)[pod].push(X, Y);
      if (s <= do_) bl.push(X, Y, ruch ? 0.5 + 0.5 * Math.sin(s * 0.02 - t * 0.0024) : 0.5, pod);
    }
    for (const pod of [0, 1]) {
      const m = pod ? 0.5 : 1; /* droga pod górami: jaśniejszy ślad */
      kropki(prz[pod], 1.3 * q, 5.4 * q, 4.2 * q, "#2a1503", 0.6 * m);
      kropki(dal[pod], q, 4.2 * q, 3.3 * q, "#1a0f05", 0.5 * m);
      kropki(dal[pod], 0, 2.8 * q, 2.1 * q, "#fbf1d9", 0.9 * m);
    }
    for (let i = 0; i < bl.length; i += 4) {
      const z = (8 + 5 * bl[i + 2]) * q;
      X2.globalAlpha = (0.35 + 0.4 * bl[i + 2]) * (bl[i + 3] ? 0.5 : 1);
      X2.drawImage(G, bl[i] - z, bl[i + 1] - z, 2 * z, 2 * z);
    }
    kropki(prz[0], 0, 3.9 * q, 3 * q, "#ffd566", 1);
    kropki(prz[1], 0, 3.9 * q, 3 * q, "#ffd566", 0.5);
    X2.globalAlpha = 1;
  }
  /* ---- drużyna: na każdym etapie taka, jaka naprawdę wtedy wędrowała ---- */
  const HO = ["frodo", "sam", "merry", "pippin"],
    KTO = {
      0: HO,
      1: ["aragorn", ...HO],
      3: ["gandalf", "aragorn", ...HO, "legolas", "gimli", "boromir"],
      4: ["aragorn", ...HO, "legolas", "gimli", "boromir"],
      5: ["frodo", "sam"] /* od Parth Galen idą sami */,
      6: ["gollum", "frodo", "sam"] /* od Emyn Muil do jaskini Szeloby prowadzi ich Gollum */,
      7: ["sam"] /* Froda zabrali orkowie: na wieżę idzie sam Sam */
    },
    /* na postoju przy etapie; klucze jak w miejsca.js */
    GDZ = MES.map(m => ({ shire: KTO[0], starylas: KTO[0], bree: KTO[1], wichrowy: KTO[1], rivendell: KTO[3], moria: KTO[3], lorien: KTO[4], parthgalen: KTO[4], emynmuil: KTO[5], bagna: KTO[6], ithilien: KTO[6], szeloba: KTO[6], cirith: KTO[7], mordor: KTO[5] })[m.k] || HO);
  /* w drodze z etapu na etap; s = miejsce na szlaku */
  function ktoIdzie(s) {
    let i = 0;
    while (i < OST && s >= DR[et[i + 1]]) i++;
    const m = MES[i].k;
    if (m == "moria") return s > TUN[1] - 1 ? KTO[4] : KTO[3]; /* Gandalf został w Morii */
    if (m == "emynmuil" || m == "bagna" || m == "ithilien") return KTO[6];
    if (m == "szeloba") return KTO[7];
    return m == "cirith" || m == "parthgalen" ? KTO[5] : GDZ[i];
  }
  function cienPod(X, Y, h) {
    X2.globalCompositeOperation = "lighter";
    X2.globalAlpha = 0.42;
    X2.drawImage(kula("#ffc65a"), X - h * 1.1, Y - h * 0.62, h * 2.2, h * 1.1);
    X2.globalCompositeOperation = "source-over";
    X2.globalAlpha = 1;
  }
  function druzyna(t) {
    const idzie = sw >= 0,
      nr = ogrn(nrE, 0, OST),
      s = idzie ? sw : DR[et[nr]],
      h = ogrn(J * k * 0.2, 27, 58), /* wysokość człowieka na ekranie */
      LO = (D.lodz || []).map(i => DR[i]),
      plyna = !idzie ? 0 : s > LO[0] && s < LO[1] ? ["lodz1", "lodz2", "lodz3"] : s > LO[2] && s < LO[3] ? ["lodz4"] : 0, /* cała Drużyna w trzech łodziach, a za Parth Galen już tylko Frodo i Sam */
      u = gladko(ogrn((t - tZm) / 700, 0, 1)),
      post = idzie ? 1 - u : u, /* 1 = stoją obok siebie, 0 = idą gęsiego po szlaku */
      S0 = gdzie(s),
      /* stopy drużyny na postoju: tuż nad znacznikiem etapu, żeby jej nie zasłaniał */
      pod0 = Math.min(NIZ[nr] * 0.62 * J * k, Math.max(NIZ[nr] * J * k, mE * 0.72) - mE * 0.66),
      woda = !!plyna,
      L = woda ? plyna : idzie ? ktoIdzie(s) : GDZ[nr],
      od = ((woda ? 2.1 : 0.62) * h) / k,
      ry = [];
    L.forEach((n, i) => {
      const sp = Math.max(0, s - i * od),
        p = gdzie(sp),
        a = gdzie(Math.max(0, sp - J * 0.07)),
        b = gdzie(Math.min(DR[et[OST]], sp + J * 0.07));
      /* postój: półkole pod budowlą, twarzą do widza */
      const w = L.length,
        rz = w > 5 ? (i < 5 ? 0 : 1) : 0,
        ile = w > 5 ? (rz ? w - 5 : 5) : w,
        kol = (rz ? i - 5 : i) - (ile - 1) / 2,
        ox = (kol * h * 0.66) / k,
        oy = (pod0 - (rz ? h * 0.42 : 0) - Math.abs(kol) * h * 0.06) / k,
        x = p[0] * (1 - post) + (S0[0] + ox) * post,
        y = p[1] * (1 - post) + (S0[1] + oy) * post,
        pod = idzie && sp > TUN[0] && sp < TUN[1];
      let kat = Math.atan2(-(b[1] - a[1]) / 0.743, b[0] - a[0]);
      if (post > 0.5) kat = -Math.PI / 2 - kol * 0.32;
      ry.push({ n, x, y, kat, pod, i });
    });
    ry.sort((a, b) => a.y - b.y);
    if (!ry.some(q => q.pod)) {
      const [X, Y] = E(S0[0], S0[1] + ((pod0 - h * 0.08) / k) * post);
      cienPod(X, Y, h * (post > 0.5 ? 1.2 + L.length * 0.16 : 1.3));
    }
    for (const { n, x, y, kat, pod, i } of ry) {
      const [X, Y] = E(x, y);
      if (X < -90 || X > PW + 90 || Y < -70 || Y > PH + 110) continue;
      if (pod) {
        /* pod górami widać samo światło różdżki Gandalfa */
        if (i) continue;
        X2.globalCompositeOperation = "lighter";
        X2.globalAlpha = 0.8;
        X2.drawImage(kula("#cfe4ff"), X - h, Y - h, 2 * h, 2 * h);
        X2.globalCompositeOperation = "source-over";
        X2.globalAlpha = 1;
        continue;
      }
      ZYCIE.postac(X2, n, X, Y + (woda ? Math.sin(t * 0.002 + i) * h * 0.03 : 0), h, kat, idzie ? ((t * 0.0085) | 0) + i * 2 : woda ? (t * 0.005) | 0 : 0);
    }
  }
  let tW = -1e9, /* kiedy narysowano postacie */
    tM = -1e9, /* kiedy ustawiono znaczniki */
    tU = -1e9, /* kiedy układano podpisy */
    tK = -1e9, /* kiedy ostatnio zmieniła się skala */
    kP = 0;
  /* dt = 0: jedna pełna klatka na żądanie */
  function rys(t, dt = 0) {
    if (!ram) return;
    const byl = brud || dt == 0;
    brud = false;
    if (k != kP || tyt) {
      if (k != kP) tK = t;
      KX = cx;
      KY = cy;
    } else {
      KX = Math.round(cx * k * kG) / (k * kG);
      KY = Math.round(cy * k * kG) / (k * kG);
    }
    /* drużyna ruszyła albo stanęła: podpisy układają się od nowa */
    const gd = sw < 0 ? nrE : -1;
    if (gd != dU) {
      dU = gd;
      kUl = 0;
    }
    const spok = k == kP,
      jedzie = !spok || KX != jX || KY != jY;
    jX = KX;
    jY = KY;
    kP = k;
    potrzebne(t);
    if (Math.abs(k / (kUl || 1e-9) - 1) > 0.025 && (!kUl || dt == 0 || spok || t - tU > (window.LEKKO ? 220 : 90))) {
      tU = t;
      uloz();
    }
    /* postacie, szlak i napisy */
    const pr = Math.max(Math.abs(KX - OX), Math.abs(KY - OY)) * k,
      ro = k / OK,
      nowe = dt == 0 || t - tW >= (jedzie ? PRZER_J : PRZERWA) || pr > ZAP - 8 || ro < 0.94 || ro > 1.06;
    if (nowe) {
      const d = dt == 0 ? 0 : Math.min(0.06, (t - tW) / 1000);
      tW = t;
      OX = KX;
      OY = KY;
      OK = k;
      X2.clearRect(0, 0, PW, PH);
      if (ruch) {
        const o = { X2, s: t / 1000, dt: d, bez: MES.slice(0, nrE).some(m => m.k == "lorien") ? "gollum" : "" /* odtąd Gollum idzie za Drużyną */, z: J * k, E, VW: PW, VH: PH, kula, swiat: (X, Y) => [OX + (X - ZAP) / k, OY + (Y - ZAP) / k] };
        ZYCIE.rys(o);
        zywe(t, d);
        ZYCIE.rysNoc(o);
      }
      napisy();
      droga(t);
      druzyna(t);
      if (!tyt) punktyR(d);
      px.style.transform = "translate3d(0,0,0)";
    } else px.style.transform = `translate3d(${(ZAP - ro * ZAP + (OX - KX) * k).toFixed(2)}px,${(ZAP - ro * ZAP + (OY - KY) * k).toFixed(2)}px,0) scale(${ro.toFixed(5)})`;
    /* kraina */
    if (gl) {
      if (obraz(t, !nowe || !byl)) brud = true;
    } else if (byl && podklad()) brud = true;
    if (tyt) {
      if (brud && !raf) popros();
      return;
    }
    ustDymek(t);
    podzialka();
    /* znaczniki: przy samym przesuwaniu jadą całą warstwą */
    const mp = Math.max(Math.abs(KX - MX), Math.abs(KY - MY)) * k;
    if (dt == 0 || znB || mp > 70 || (mp && t - tM > 170) || (k != MK && (spok || t - tM >= PRZERWA))) {
      tM = t;
      znaki();
    } else if (mp || k != MK) zn.style.transform = `translate3d(${(-KX * k).toFixed(2)}px,${(-KY * k).toFixed(2)}px,0) scale(${(k / MK).toFixed(5)})`;
    if (brud && !raf) popros();
  }
  function znaki() {
    if (tyt) return;
    znB = false;
    MX = KX;
    MY = KY;
    MK = k;
    zn.style.transform = `translate3d(${(-KX * k).toFixed(2)}px,${(-KY * k).toFixed(2)}px,0)`;
    MN.forEach((b, i) => {
      const p = etap(i),
        x = (p[0] - KX) * k + (BOK[i] || 0) * J * k,
        y = (p[1] - KY) * k + Math.max(NIZ[i] * J * k, mE * 0.72),
        w = x > -200 && x < VW + 200 && y > -120 && y < VH + 120;
      if (w != b._w) {
        b._w = w;
        b.style.visibility = w ? "" : "hidden";
      }
      if (!w) return;
      const s = `translate(${(x + KX * k).toFixed(1)}px,${(y + KY * k).toFixed(1)}px) translate(-50%,-50%)`;
      if (s != b._t) b.style.transform = b._t = s;
      /* pod tytułem i paskiem etapów znacznik zanika, żeby napisy się nie nakładały */
      const o = b.classList.contains("cur") ? 1 : Math.round(ogrn((y - (VW < 700 ? 128 : 74)) / 56, 0, 1) * 20) / 20;
      if (o != b._o) {
        b._o = o;
        b.style.opacity = o;
        b.style.pointerEvents = o < 0.3 ? "none" : "";
      }
    });
    PU.forEach((p, i) => {
      const b = PK[i],
        x = (p.x - KX) * k,
        y = (p.y + p.d - KY) * k,
        w = (p.st > 0 || !!b._o) && x > -160 && x < VW + 160 && y > -100 && y < VH + 100;
      if (w != b._w) {
        b._w = w;
        b.style.visibility = w ? "visible" : "hidden";
      }
      if (!w) return;
      const u = podUI(x, y);
      if (u != b._u) {
        b._u = u;
        b.classList.toggle("podtyt", u);
      }
      const s = `translate(${(x + KX * k).toFixed(1)}px,${(y + KY * k).toFixed(1)}px)`;
      if (s != b._t) b.style.transform = b._t = s;
    });
    const dal = k < kMin() * 1.12 && VW < 700;
    if (dal != ram.classList.contains("daleko")) {
      ram.classList.toggle("daleko", dal);
      kUl = 0;
      brud = true;
    }
  }
  let wol = 0,
    ile = 0,
    jX = 0,
    jY = 0,
    dU = -2; /* gdzie stała drużyna przy ostatnim układaniu podpisów */
  function klatka(t) {
    if (!ram || !ram.isConnected) return stop();
    raf = requestAnimationFrame(klatka);
    if (document.hidden) return;
    const d = t - ost;
    if (!brud && d < PRZERWA) return;
    ost = t;
    /* za wolny komputer: zostaje obraz i szlak, bez fal i chmur */
    if (FAL.jest && d < 900) {
      wol += d;
      if (++ile == 40) {
        if (wol / ile > (window.WOLNO || 170)) FAL.jest = false;
        wol = ile = 0;
      }
    }
    if (tyt) lotKlatka(Math.min(0.1, d / 1000));
    rys(t, Math.min(0.06, d / 1000));
  }
  function gasGL() {
    const g = gl;
    gl = null;
    zwolnij();
    if (!g) return;
    const e = g.getExtension("WEBGL_lose_context");
    if (e) e.loseContext();
  }
  function stop() {
    if (tyt && ram) odT = [cx, cy, k];
    tyt = false;
    cancelAnimationFrame(raf);
    cancelAnimationFrame(jedn);
    cancelAnimationFrame(anim);
    raf = jedn = 0;
    if (kl) removeEventListener("keydown", kl);
    kl = null;
    gasGL();
    if (obs) obs.disconnect();
    obs = null;
    ram = null;
    sw = -1;
  }
  /* r = ramka, nr = etap, na którym stoi drużyna, co(i) = wołane, gdy gracz ogląda inne miejsce */
  let pierwszy = true;
  function wstaw(r, rch, nr, co, tytul) {
    stop();
    tyt = !!tytul;
    ram = r;
    ruch = !!rch && !bezR();
    zm = co;
    nrE = nr;
    scena = -1;
    wol = ile = 0;
    cv = r.querySelector(".zywa");
    px = r.querySelector(".pog");
    X2 = px.getContext("2d");
    kv = r.querySelector(".kraj");
    K2 = kv.getContext("2d", { alpha: false });
    zn = r.querySelector(".znaki");
    dym_ = r.querySelector(".dymek");
    dD = null;
    miL = 0;
    if (!tyt) { const b = r.querySelector('.lupa [data-z="noc"]'), n = !!ZYCIE.noc(); b.setAttribute("aria-pressed", n); b.classList.toggle("wl", n); if (!rch || bezR()) b.style.display = "none"; }
    MN = [...r.querySelectorAll(".men")];
    PS = [...r.querySelectorAll(".pasek button")];
    PK = [...r.querySelectorAll(".pkt")];
    wyb = null;
    kUl = 0;
    OBRAZY.adres("medaliony")
      .then(u => r.style.setProperty("--med", `url("${u}")`))
      .catch(() => {});
    tW = tM = tU = tK = tP = -1e9;
    kP = 0;
    karta();
    wezMala();
    rozm();
    if (tyt) {
      NAPO.length = 0;
      lotStart();
      lotKlatka(0);
    } else {
      gesty();
      wybrany(nr);
    }
    /* pierwsze wejście: cała kraina z lotu ptaka, potem kamera zniża się do drużyny */
    if (tyt) {
      /* kamerę ustawia lotKlatka() */
    } else if (odT && ruch) {
      /* z ekranu głównego: kamera leci stamtąd, gdzie była, do drużyny */
      ustaw(...odT);
      lec(etap(nr), kDom(), 1900);
    } else if (pierwszy && ruch && !lek()) {
      ustaw(...cel([WW / 2, WH / 2], kMin()), kMin());
      const rr_ = r;
      setTimeout(() => {
        if (ram === rr_ && k <= kMin() * 1.001) lec(etap(nr), kDom(), 3200);
      }, 1500);
    } else ustaw(...cel(etap(nr), kDom()), kDom());
    if (!tyt) {
      pierwszy = false;
      odT = null;
    }
    tZm = -9999;
    if (ruch) {
      siej();
      ruszaj();
    }
    rys(performance.now());
    /* podpisy mierzone są od nowa, gdy wczyta się pismo */
    if (document.fonts && document.fonts.ready)
      document.fonts.ready.then(() => {
        for (const n in szer) delete szer[n];
        kUl = 0;
        NAPC.length = 0;
        OBR = {};
        popros();
      });
    let a = VW + "x" + VH;
    obs = new ResizeObserver(() => {
      if (!ram) return;
      const b = ram.clientWidth + "x" + ram.clientHeight;
      if (b == a) return;
      a = b;
      cancelAnimationFrame(anim);
      rozm();
      kUl = 0;
      if (tyt) {
        lotKlatka(0);
        return popros();
      }
      ustaw(...cel(etap(scena), kDom()), kDom());
    });
    obs.observe(r);
    if (ruch) {
      ost = performance.now();
      raf = requestAnimationFrame(klatka);
    }
  }
  /* przejście do następnego etapu: drużyna idzie po szlaku, a kamera za nią */
  function idz(r, nr, koniec) {
    const a = DR[et[ogrn(nr - 1, 0, OST)]],
      b = DR[et[ogrn(nr, 0, OST)]];
    if (nr < 1 || bezR()) {
      nrE = nr;
      wybrany(nr);
      ustaw(...cel(etap(nr), kDom()), kDom());
      koniec();
      return;
    }
    const t0 = performance.now() + 700,
      cz = ogrn(((b - a) / J) * 2300, 5600, 11500),
      q0 = k,
      q1 = kDom(nr);
    let pusc = false;
    const pus = e => {
      if (!e.target.closest(".pan")) pusc = true;
    };
    r.addEventListener("pointerdown", pus);
    r.addEventListener("wheel", pus, { passive: true });
    sw = a;
    tZm = performance.now();
    const kr = t => {
      if (!ram || r !== ram) return;
      const u = ogrn((t - t0) / cz, 0, 1),
        e = u < 0.12 ? (u * u) / 0.2112 : u > 0.88 ? 1 - ((1 - u) * (1 - u)) / 0.2112 : (u - 0.06) / 0.88;
      sw = a + (b - a) * ogrn(e, 0, 1);
      if (!pusc) {
        const q = q0 + (q1 * 1.12 - q0) * gladko(ogrn(u * 2, 0, 1)),
          c = cel(gdzie(sw), q);
        ustaw(...c, q);
      }
      /* mijane miejsca same podają swoją nazwę */
      PU.forEach((p, i) => {
        const o = u < 1 && !!p.mij && p.o < 0.62 * J && Math.abs(sw - p.s) < 0.62 * J;
        if (o == !!PK[i]._o) return;
        PK[i]._o = o;
        PK[i].classList.toggle("obok", o);
        znB = true;
      });
      brud = true;
      if (!raf) rys(t);
      if (u < 1) requestAnimationFrame(kr);
      else {
        sw = -1;
        nrE = nr;
        tZm = t;
        r.removeEventListener("pointerdown", pus);
        r.removeEventListener("wheel", pus);
        wybrany(nr);
        brud = true;
        if (!raf) rys(t);
        koniec();
      }
    };
    requestAnimationFrame(kr);
  }
  return { html, tlo, wstaw, stop, idz, pokaz, ustaw: (x, y, q) => ustaw(x * WW - VW / 2 / q, y * WH - VH / 2 / q, q), gotowe: () => ({ mala: !!(gl ? T0 : mala), kafle: KAF.filter(q => q.lod).length, dokladne: DOK.filter(q => q.lod).length }), dymek: () => (dD ? dD.q : null), punkty: () => PU.map(p => ({ k: p.k, n: p.n, st: p.st })), pokazP: q => pokazP(PU.findIndex(p => p.k == q)), gra: () => !!gl && FAL.jest, widok: () => ({ cx, cy, k, scena, wyb: wyb == null ? null : PU[wyb].k, idzie: sw >= 0, min: kMin(), max: kMax() }) };
})();
