/* Mapa wyprawy: malowana, trójwymiarowa kraina oglądana z góry. Przesuwa się ją i przybliża, a drużyna wędruje po niej od etapu do etapu.
   Miejsca leżą tam, gdzie umieszcza je Tolkien (jedna jednostka krainy = 47,5 mili, cała ma 36 na 22,8). Rysunek brzegów, gór i lasów jest własny, nie jest kopią mapy z książki.
   Obrazy: grafika/mapa-mala.webp (cała kraina, widać ją od razu i z daleka), grafika/mapa/k-<kolumna>-<rząd>.webp (kafle na zbliżenie), grafika/mapa/d-<miejsce>.webp (dwa razy dokładniejsze budowle),
   mapa-maska.webp (R woda, G odległość od brzegu, B lawa), mapa-mrok.webp (R popioły, G bagna, B śnieg).
   Położenie etapów, punktów, szlaku, tras i świateł: MAPA_DANE w mapa-dane.js, w ułamkach szerokości i wysokości obrazu; pasują do obrazu, więc nie zmieniaj ich osobno.
   Nazwy i opisy punktów oraz napisy krain: MEP i MEO w punkty.js. Ruchome postacie, wici i noc: mapa-zycie.js.
   Warstwy: płótno z obrazem, nad nim WebGL (fale, chmury z cieniami, żar), potem płótno 2D (postacie, szlak, dym, iskry, drużyna), na wierzchu znaczniki etapów i punktów.
   Współrzędne „świata”: piksele obrazu (WW × WH); cx, cy = lewy górny róg ekranu w świecie, k = skala. */
const MAPA = (() => {
  const D = MAPA_DANE,
    WW = D.w,
    WH = D.h,
    pt = D.szlak.map(p => [p[0] * WW, p[1] * WH]),
    et = D.etapy,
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
    anim = 0,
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
    tZm = -9999; /* kiedy drużyna ruszyła albo stanęła: przejście między marszem a postojem */
  /* o ile niżej od miejsca leży jego znacznik (w jednostkach krainy), żeby nie zasłaniał budowli */
  const NIZ = D.niz;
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
  for (let s = 0; s <= DR[et[8]]; s += KROK) KR.push([...gdzie(s), s]);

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
  ${M.map((g, i) => {
    const st = i < done ? "ok" : i == done ? "cur" : "",
      g3 = (S && S.stars[i]) || 0;
    return `<button class="men ${st}" data-i="${i}" aria-label="${g.n}${st == "ok" ? ", zaliczone, gwiazdki: " + g3 : st == "cur" ? ", następny etap" : ""}"><i>${st == "ok" ? '<svg viewBox="0 0 24 24"><path d="M5 12.500l4.500 4.500L19 7.500"/></svg>' : i + 1}</i><b>${g.n}</b>${st == "ok" ? `<s>${"★".repeat(g3)}<u>${"★".repeat(3 - g3)}</u></s>` : ""}</button>`;
  }).join("")}
  ${PU.map((p, i) => `<button class="pkt ${p.r} w${p.w}" data-p="${i}" aria-label="${p.n}" tabindex="-1"><i><svg viewBox="0 0 24 24"><path d="${ZN[p.r]}"/></svg></i><b>${p.n}</b></button>`).join("")}
  <nav class="pasek" aria-label="Etapy">${M.map((g, i) => `<button data-m="${i}" class="${i < done ? "ok" : i == done ? "cur" : ""}" title="${g.n}" aria-label="Pokaż: ${g.n}"><i style="background-position:${(i / 9) * 100}% 0"></i></button>`).join("")}</nav>
  <div class="lupa"><button data-z="1" title="Przybliż" aria-label="Przybliż"><svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg></button><button data-z="-1" title="Oddal" aria-label="Oddal"><svg viewBox="0 0 24 24"><path d="M5 12h14"/></svg></button><button data-z="0" title="Cała mapa albo drużyna" aria-label="Cała mapa albo drużyna"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.500"/><path d="M15.500 8.500l-2 5-5 2 2-5z"/></svg></button><button data-z="noc" title="Dzień i noc" aria-label="Dzień i noc" aria-pressed="false"><svg viewBox="0 0 24 24"><path d="M20 14.500A8.500 8.500 0 0 1 9.500 4a8.500 8.500 0 1 0 10.500 10.500z"/></svg></button><button data-z="spis" title="Spis miejsc" aria-label="Spis miejsc" aria-expanded="false"><svg viewBox="0 0 24 24"><path d="M9 6h11M9 12h11M9 18h11M4.500 6h.01M4.500 12h.01M4.500 18h.01"/></svg></button></div>
  <div class="skala" aria-hidden="true"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="33"/><circle cx="50" cy="50" r="28"/><path class="c" d="M50 4l8 38 38 8-38 8-8 38-8-38-38-8 38-8z"/><path class="j" d="M50 4v46H42zM96 50H50V42zM50 96V50h8zM4 50h46v8z"/><text x="50" y="1">N</text></svg><i></i><b></b></div>
  <div class="dymek" role="status" hidden></div>
  <div class="spis" hidden><h3>Miejsca na mapie</h3><div></div></div>`;
  }

  /* ---- kamera ---- */
  let okno = [0, 0, 0, 0]; /* część ekranu, której nie zasłania panel: lewa, góra, prawa, dół */
  function wolne() {
    okno = [0, 0, VW, VH];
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
  const etap = i => pt[et[ogrn(i, 0, 8)]];
  function ustaw(x, y, q) {
    k = ogrn(q, kMin(), kMax());
    cx = ogrX(x, k);
    cy = ogrY(y, k);
    brud = true;
    if (!raf) rys(performance.now());
  }
  /* płynny lot: przy dłuższej drodze kamera po drodze lekko się oddala */
  function lec(p, q = k, ms = 0, po) {
    cancelAnimationFrame(anim);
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
  function zoom(m, x, y, ms) {
    const q = ogrn(k * m, kMin(), kMax()),
      wx = cx + x / k,
      wy = cy + y / k;
    cancelAnimationFrame(anim);
    if (!ms || bezR()) return ustaw(wx - x / q, wy - y / q, q);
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
  function rozm() {
    VW = ram.clientWidth;
    VH = ram.clientHeight;
    wolne();
    const d = Math.min(devicePixelRatio || 1, lek() ? 1 : 1.25),
      e = Math.min(devicePixelRatio || 1, lek() ? 1.5 : 2);
    cv.width = Math.round(VW * d * 0.75);
    cv.height = Math.round(VH * d * 0.75);
    px.width = Math.round(VW * e);
    px.height = Math.round(VH * e);
    X2.setTransform(e, 0, 0, e, 0, 0);
    kv.width = px.width;
    kv.height = px.height;
    K2.setTransform(e, 0, 0, e, 0, 0);
    K2.imageSmoothingQuality = "high";
    kE = e;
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
      odst = 0;
    const poz = e => {
      const r = ram.getBoundingClientRect();
      return [e.clientX - r.left, e.clientY - r.top];
    };
    ram.onpointerdown = e => {
      if (e.target.closest(".pasek,.lupa,.spis,.dymek") || (e.pointerType == "mouse" && e.button)) return;
      cancelAnimationFrame(anim);
      if (!P.size) ciag = false;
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
      if (!e.target.closest("button,.spis,.dymek") && !ZYCIE.trafiony(...poz(e))) zoom(1.7, ...poz(e), 320);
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
      const w = ruch ? ZYCIE.trafiony(...poz(e), e.pointerType == "mouse" ? 1 : 1.5) : null;
      w ? dymek(...w) : dymek(null);
    };
    ram.addEventListener("pointermove", e => {
      if (e.pointerType != "mouse" || P.size || !ruch) return;
      ram.classList.toggle("jest", !e.target.closest("button,.spis,.dymek") && !!ZYCIE.trafiony(...poz(e)));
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
        pokaz(wyb == null ? ogrn(scena + d, 0, 8) : scena);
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
    dym_.innerHTML = `<b>${n}</b><p>${o}</p><small>Spotkani na mapie: ${a} z ${b}</small>`;
    dym_.hidden = false;
    dD = { q, X: X / k + cx, Y: Y / k + cy, t: performance.now() };
    if (q == "wici") ZYCIE.zapal(performance.now() / 1000);
    brud = true;
    ustDymek(performance.now());
  }
  function ustDymek(t) {
    if (!dD) return;
    if (t - dD.t > 11000) return dymek(null);
    let [X, Y] = E(dD.X, dD.Y);
    const w = ZYCIE.gdzie(dD.q, X, Y);
    if (w) {
      [X, Y] = w;
      dD.X = X / k + cx;
      dD.Y = Y / k + cy;
    }
    if (X < -40 || X > VW + 40 || Y < -40 || Y > VH + 40) return dymek(null);
    const s = dym_.offsetWidth / 2 + 10,
      gora = Y - dym_.offsetHeight - 34 > okno[1] * 0.6;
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
  function uloz() {
    kUl = k;
    const z = J * k,
      f = VW < 700 ? 15.5 : 18,
      c = VW < 700 ? 9 : 11, /* promień znaczka */
      T = [],
      wolny = r => !T.some(q => r[0] < q[2] && r[2] > q[0] && r[1] < q[3] && r[3] > q[1]);
    mE = Math.round(Math.max(26, mZ * ogrn(z / 95, 0.62, 1)));
    ram.style.setProperty("--m", mE + "px");
    const mal = ram.classList.contains("daleko"),
      ET = MN.map((b, i) => {
        const p = etap(i),
          cu = b.classList.contains("cur"),
          w = (mE * (cu ? 1.18 : 1)) / 2 + 2,
          x = p[0] * k,
          y = p[1] * k + Math.max(NIZ[i] * z, mE * 0.72);
        T.push([x - w, y - w, x + w, y + w]);
        return { b, i, x, y, w, cu, tu: b.classList.contains("tu"), ok: b.classList.contains("ok") };
      });
    /* nazwa etapu: pod znacznikiem, a gdy tam ciasno, to z boku albo nad nim */
    ET.sort((a, b) => b.cu - a.cu || b.tu - a.tu || a.i - b.i).forEach(e => {
      if (mal && !e.cu && !e.tu) return;
      const h = mE * (e.cu ? 0.72 : 0.6);
      X2.font = `${h}px Fondamento, "Palatino Linotype", Georgia, serif`;
      const { x, y, w } = e,
        s = X2.measureText(e.b.querySelector("b").textContent).width + 8,
        g = e.ok ? mE * 0.4 : 0,
        L = [
          ["d", [x - s / 2, y + w, x + s / 2, y + w + h + 6 + g]],
          ["p", [x + w, y - h / 2 - 2, x + w + s, y + h / 2 + 2 + g]],
          ["l", [x - w - s, y - h / 2 - 2, x - w, y + h / 2 + 2 + g]],
          ["g", [x - s / 2, y - w - h - 6 - g, x + s / 2, y - w]]
        ];
      if (e.i == 6 && VW > 700) L.unshift(L.splice(1, 1)[0]);
      const M = L.find(q => wolny(q[1]));
      e.b.dataset.s = (M || L[0])[0];
      e.b.classList.toggle("bez", !M && !e.cu && !e.tu);
      if (M || e.cu || e.tu) T.push((M || L[0])[1]);
    });
    /* napisy krain ustępują etapom, a nazwy punktów szukają miejsca obok napisów */
    const T2 = [];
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
      o[1] = P.every(wolny) ? 1 : 0;
      if (o[1]) T2.push(...P);
    });
    const wolny2 = r => wolny(r) && !T2.some(q => r[0] < q[2] && r[2] > q[0] && r[1] < q[3] && r[3] > q[1]);
    X2.font = `${f}px Fondamento, "Palatino Linotype", Georgia, serif`;
    const kol = PU.map((p, i) => i).sort((a, b) => (b == wyb) - (a == wyb) || PU[a].w - PU[b].w);
    for (const i of kol) {
      const p = PU[i],
        b = PK[i],
        x = p.x * k,
        y = (p.y + p.d) * k,
        tu = i == wyb;
      let st = tu || z > [0, 0, 96, 150][p.w] ? 1 : 0;
      if (st && !tu && !wolny([x - c, y - c, x + c, y + c])) st = 0;
      if (st) {
        T.push([x - c, y - c, x + c, y + c]);
        const w = (szer[p.n + f] = szer[p.n + f] || X2.measureText(p.n).width) + 6,
          h = f * 0.62;
        /* kolejno: z prawej, z lewej, pod spodem, nad znaczkiem */
        const Q = [
          ["p", [x + c, y - h, x + c + w, y + h]],
          ["l", [x - c - w, y - h, x - c, y + h]],
          ["d", [x - w / 2, y + c, x + w / 2, y + c + 2 * h]],
          ["g", [x - w / 2, y - c - 2 * h, x + w / 2, y - c]]
        ],
          M = Q.find(q => wolny2(q[1])) || Q.find(q => wolny(q[1]));
        if (M || tu) {
          T.push(M ? M[1] : [x + c, y - h, x + c + w, y + h]);
          st = 2;
        }
        b.dataset.s = M ? M[0] : "p";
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
  function napisy() {
    const z = J * k,
      zb = ogrn((z - 150) / 110, 0, 1); /* z bliska bledną, żeby nie zasłaniały krajobrazu */
    X2.textAlign = "center";
    X2.textBaseline = "middle";
    for (let i = 0; i < MEO.length; i++) {
      const [q, n, w, kat, r] = MEO[i],
        p = D.obszary[q],
        na = NAPO[i] || [1, 1];
      na[0] = ruch ? na[0] + ogrn(na[1] - na[0], -0.07, 0.07) : na[1];
      if (!p || na[0] < 0.02) continue;
      const f = w * 0.34 * z,
        [X, Y] = E(p[0] * WW, p[1] * WH),
        o = f * n.length * 0.6;
      if (f < 8.5 || X < -o || X > VW + o || Y < -o || Y > VH + o) continue;
      /* nazwa krainy blednie, gdy wjeżdża pod tytuł gry albo pod różę wiatrów i podziałkę */
      const kr = (kat * Math.PI) / 180,
        gor = X - Math.abs(Math.cos(kr)) * o < (VW < 700 ? VW : 545) ? ogrn((Y - Math.abs(Math.sin(kr)) * o - f * 0.4 - (VW < 700 ? 124 : 92)) / 46, 0, 1) : 1;
      const dol = VW >= 700 && VH > 520 && X - Math.abs(Math.cos(kr)) * o < 260 ? ogrn((VH - 104 - Y - Math.abs(Math.sin(kr)) * o - f * 0.4) / 40, 0, 1) : 1,
        wid = gor * dol;
      if (wid < 0.03) continue;
      X2.save();
      X2.translate(X, Y);
      X2.rotate((kat * Math.PI) / 180);
      X2.font = `${f}px Fondamento, "Palatino Linotype", Georgia, serif`;
      if ("letterSpacing" in X2) X2.letterSpacing = f * (r == "w" ? 0.08 : 0.2) + "px";
      X2.lineJoin = "round";
      X2.globalAlpha = wid * na[0] * ogrn((f - 8) / 4, 0, 1) * (0.42 - 0.2 * zb);
      X2.strokeStyle = KOL[r][1];
      X2.lineWidth = Math.max(2, f * 0.13);
      X2.strokeText(n, 0, 0);
      X2.globalAlpha = wid * na[0] * ogrn((f - 8) / 4, 0, 1) * (0.86 - 0.34 * zb);
      X2.fillStyle = KOL[r][0];
      X2.fillText(n, 0, 0);
      X2.restore();
    }
    X2.globalAlpha = 1;
  }

  /* ---- WebGL: tylko efekty, sam obraz jest pod spodem ---- */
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
  function ruszaj() {
    const r = ram;
    Promise.all([OBRAZY.obrazek("mapa-maska"), OBRAZY.obrazek("mapa-mrok")])
      .then(L => {
        if (r !== ram || gl) return;
        const g = cv.getContext("webgl", { alpha: true, premultipliedAlpha: true, antialias: false, depth: false, powerPreference: "low-power" });
        if (!g) return;
        const sh = (q, s) => {
            const o = g.createShader(q);
            g.shaderSource(o, s);
            g.compileShader(o);
            if (!g.getShaderParameter(o, g.COMPILE_STATUS)) throw g.getShaderInfoLog(o);
            return o;
          },
          p = g.createProgram();
        g.attachShader(p, sh(g.VERTEX_SHADER, VS));
        g.attachShader(p, sh(g.FRAGMENT_SHADER, FS));
        g.linkProgram(p);
        if (!g.getProgramParameter(p, g.LINK_STATUS)) throw "program";
        g.useProgram(p);
        g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer());
        g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), g.STATIC_DRAW);
        const l = g.getAttribLocation(p, "p");
        g.enableVertexAttribArray(l);
        g.vertexAttribPointer(l, 2, g.FLOAT, false, 0, 0);
        U = {};
        for (const x of ["M", "R", "K", "t", "zb", "ch"]) U[x] = g.getUniformLocation(p, x);
        g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL, g.NONE);
        L.forEach((im, i) => {
          g.activeTexture(g.TEXTURE0 + i);
          g.bindTexture(g.TEXTURE_2D, g.createTexture());
          for (const [a, b] of [
            [g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE],
            [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE],
            [g.TEXTURE_MIN_FILTER, g.LINEAR],
            [g.TEXTURE_MAG_FILTER, g.LINEAR]
          ])
            g.texParameteri(g.TEXTURE_2D, a, b);
          g.texImage2D(g.TEXTURE_2D, 0, g.RGB, g.RGB, g.UNSIGNED_BYTE, im);
        });
        g.uniform1i(U.M, 0);
        g.uniform1i(U.R, 1);
        cv.addEventListener("webglcontextlost", () => {
          gl = null;
          cv && cv.classList.remove("on");
        });
        gl = g;
        brud = true;
      })
      .catch(e => console.warn("mapa bez efektów:", e));
  }
  function obraz(t) {
    gl.viewport(0, 0, cv.width, cv.height);
    gl.uniform4f(U.K, cx / WW, cy / WH, VW / k / WW, VH / k / WH);
    gl.uniform1f(U.t, (t / 1000) % 5000);
    gl.uniform1f(U.zb, ogrn((k / kMin() - 1) / 1.6, 0, 1));
    gl.uniform1f(U.ch, lek() ? 0.7 : 1);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    cv.classList.add("on");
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
  const E = (x, y) => [(x - cx) * k, (y - cy) * k];

  /* ---- obraz krainy: mała mapa zawsze pod spodem, kafle i dokładne budowle dokładane przy zbliżeniu ---- */
  let kE = 1,
    mala = null;
  const KAF = [];
  for (let j = 0; j < D.kafle.ny; j++) for (let i = 0; i < D.kafle.nx; i++) KAF.push({ n: `mapa/k-${i}-${j}`, x: i * D.kafle.w, y: j * D.kafle.h, w: Math.min(D.kafle.w + D.kafle.z, WW - i * D.kafle.w), h: Math.min(D.kafle.h + D.kafle.z, WH - j * D.kafle.h), o: 0 });
  const DOK = D.dokladne.map(q => ({ n: "mapa/d-" + q[0], x: q[1] * WW, y: q[2] * WH, w: q[3] * WW, h: q[4] * WH, o: 0 }));
  /* zwraca true, gdy coś się jeszcze wyłania i trzeba rysować dalej */
  function podklad(t) {
    const g = K2,
      s = k * kE;
    let dalej = false;
    g.globalAlpha = 1;
    g.fillStyle = "#2b3a42";
    g.fillRect(0, 0, VW, VH);
    if (mala) g.drawImage(mala, -cx * k, -cy * k, WW * k, WH * k);
    const warstwa = (L, prog, moc, zapas) => {
      const wl = s > prog;
      for (const q of L) {
        const X = (q.x - cx) * k,
          Y = (q.y - cy) * k,
          w = q.w * k,
          h = q.h * k,
          wid = wl && X < VW + zapas && X + w > -zapas && Y < VH + zapas && Y + h > -zapas;
        if (wid) q.t = t;
        if (wid && !q.lad) {
          q.lad = true;
          OBRAZY.obrazek(q.n)
            .then(async im => {
              try {
                await im.decode();
              } catch (e) {}
              q.im = im;
              q.o = 0;
              q.t0 = performance.now();
              brud = true;
              if (ram && !raf) rys(performance.now());
            })
            .catch(() => {});
        } else if (!wid && q.im && t - q.t > 15000) {
          /* dawno nieoglądane kawałki zwalniają pamięć */
          q.im = null;
          q.lad = false;
        }
        if (!q.im || !wl || X > VW || Y > VH || X + w < 0 || Y + h < 0) continue;
        q.o = ruch ? ogrn((performance.now() - q.t0) / 380, 0, 1) : 1;
        if (q.o < 1) dalej = true;
        g.globalAlpha = q.o * moc;
        g.drawImage(q.im, X, Y, w, h);
      }
    };
    warstwa(KAF, mala ? 0.3 : 0, 1, VW * 0.2);
    warstwa(DOK, 0.72, ogrn((s - 0.72) / 0.2, 0, 1), 40);
    g.globalAlpha = 1;
    /* mgła za północnym brzegiem mapy */
    const Y0 = -cy * k,
      m = J * 0.9 * k;
    if (Y0 + m > 0) {
      const d = g.createLinearGradient(0, Y0, 0, Y0 + m);
      d.addColorStop(0, "rgba(43,58,66,1)");
      d.addColorStop(0.2, "rgba(43,58,66,.9)");
      d.addColorStop(0.5, "rgba(43,58,66,.5)");
      d.addColorStop(0.8, "rgba(43,58,66,.12)");
      d.addColorStop(1, "rgba(43,58,66,0)");
      g.fillStyle = d;
      g.fillRect(0, 0, VW, Math.max(0, Y0 + m));
    }
    /* i za wschodnim */
    const XK = (WW - cx) * k;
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
      if (!p.w && (z < 62 || X < -z || X > VW + z || Y < -z || Y > VH + z)) continue;
      const wy = p.w ? 1.7 : 0.24,
        ro = (p.w ? 0.13 + 0.5 * f : 0.012 + 0.036 * f) * z * p.s,
        x = X + (f * f * (p.w ? 1.25 : 0.16) + p.o * 0.07 * f * (p.w ? 1.6 : 0.4) + 0.03 * Math.sin(s * 0.7 + p.o * 9) * f) * z,
        y = Y - f * wy * (1 - 0.25 * f) * z;
      if (x < -ro || x > VW + ro || y < -ro || y > VH + ro) continue;
      X2.globalAlpha = Math.sin(Math.PI * Math.pow(f, 0.55)) * (p.w ? 0.42 : 0.34);
      X2.drawImage(kula(p.w ? (f < 0.12 ? "#8a4a33" : f < 0.3 ? "#5a4742" : "#4a4244") : "#efe9df"), x - ro, y - ro, 2 * ro, 2 * ro);
    }
    /* żar i iskry nad kraterem */
    {
      const [X, Y] = E(D.krater[0] * WW, D.krater[1] * WH);
      if (X > -z && X < VW + z && Y > -z * 2 && Y < VH + z) {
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
        if (X < -20 || X > VW + 20 || Y < -20 || Y > VH + 60) continue;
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
  function droga(t) {
    const do_ = sw >= 0 ? sw : DR[et[ogrn(nrE, 0, 8)]],
      q = ogrn(k * 1.35, 0.55, 1.15);
    for (const [x, y, s] of KR) {
      const X = (x - cx) * k,
        Y = (y - cy) * k;
      if (X < -20 || X > VW + 20 || Y < -20 || Y > VH + 20) continue;
      const pod = s > TUN[0] && s < TUN[1] ? 0.5 : 1; /* droga pod górami: jaśniejszy ślad */
      if (s <= do_) {
        const bl = ruch ? 0.5 + 0.5 * Math.sin(s * 0.02 - t * 0.0024) : 0.5,
          z = (8 + 5 * bl) * q;
        X2.globalAlpha = 0.6 * pod;
        X2.fillStyle = "#2a1503";
        X2.beginPath();
        X2.ellipse(X, Y + 1.3 * q, 5.4 * q, 4.2 * q, 0, 0, 7);
        X2.fill();
        X2.globalAlpha = (0.35 + 0.4 * bl) * pod;
        X2.drawImage(kula("#ffb63a"), X - z, Y - z, 2 * z, 2 * z);
        X2.globalAlpha = pod;
        X2.fillStyle = "#ffd566";
        X2.beginPath();
        X2.ellipse(X, Y, 3.9 * q, 3 * q, 0, 0, 7);
        X2.fill();
      } else {
        X2.globalAlpha = 0.5 * pod;
        X2.fillStyle = "#1a0f05";
        X2.beginPath();
        X2.ellipse(X, Y + 1 * q, 4.2 * q, 3.3 * q, 0, 0, 7);
        X2.fill();
        X2.globalAlpha = 0.9 * pod;
        X2.fillStyle = "#fbf1d9";
        X2.beginPath();
        X2.ellipse(X, Y, 2.8 * q, 2.1 * q, 0, 0, 7);
        X2.fill();
      }
    }
    X2.globalAlpha = 1;
  }
  /* ---- drużyna: na każdym etapie taka, jaka naprawdę wtedy wędrowała ---- */
  const HO = ["frodo", "sam", "merry", "pippin"],
    KTO = {
      0: HO,
      1: ["aragorn", ...HO],
      3: ["gandalf", "aragorn", ...HO, "legolas", "gimli", "boromir"],
      4: ["aragorn", ...HO, "legolas", "gimli", "boromir"],
      5: ["frodo", "sam"],
      6: ["gollum", "frodo", "sam"]
    },
    GDZ = [KTO[0], KTO[1], KTO[3], KTO[3], KTO[4], KTO[4], KTO[6], KTO[6], KTO[5]]; /* na postoju przy etapie */
  /* w drodze z etapu na etap; s = miejsce na szlaku */
  function ktoIdzie(s) {
    let i = 0;
    while (i < 8 && s >= DR[et[i + 1]]) i++;
    if (i == 0) return KTO[0];
    if (i == 1) return KTO[1];
    if (i == 2) return KTO[3];
    if (i == 3) return s > TUN[1] - 1 ? KTO[4] : KTO[3]; /* Gandalf został w Morii */
    if (i == 4) return KTO[4];
    if (i == 5) return KTO[6];
    if (i == 6) return KTO[6];
    return KTO[5];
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
      nr = ogrn(nrE, 0, 8),
      s = idzie ? sw : DR[et[nr]],
      h = ogrn(J * k * 0.2, 27, 58), /* wysokość człowieka na ekranie */
      LO = D.lodz ? [DR[D.lodz[0]], DR[D.lodz[1]]] : [1, 0],
      u = gladko(ogrn((t - tZm) / 700, 0, 1)),
      post = idzie ? 1 - u : u, /* 1 = stoją obok siebie, 0 = idą gęsiego po szlaku */
      S0 = gdzie(s),
      /* stopy drużyny na postoju: tuż nad znacznikiem etapu, żeby jej nie zasłaniał */
      pod0 = Math.min(NIZ[nr] * 0.62 * J * k, Math.max(NIZ[nr] * J * k, mE * 0.72) - mE * 0.66),
      woda = idzie && s > LO[0] && s < LO[1],
      L = woda ? ["lodz1", "lodz2", "lodz3"] : idzie ? ktoIdzie(s) : GDZ[nr],
      od = ((woda ? 2.1 : 0.62) * h) / k,
      ry = [];
    L.forEach((n, i) => {
      const sp = Math.max(0, s - i * od),
        p = gdzie(sp),
        a = gdzie(Math.max(0, sp - J * 0.07)),
        b = gdzie(Math.min(DR[et[8]], sp + J * 0.07));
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
      if (X < -90 || X > VW + 90 || Y < -70 || Y > VH + 110) continue;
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
  function rys(t, dt = 0) {
    if (!ram) return;
    const byl = brud || dt == 0;
    brud = false;
    if (byl) brud = podklad(t);
    if (gl) obraz(t);
    X2.clearRect(0, 0, VW, VH);
    if (Math.abs(k / (kUl || 1e-9) - 1) > 0.025) uloz();
    if (ruch) {
      const o = { X2, s: t / 1000, dt, z: J * k, E, VW, VH, kula, swiat: (X, Y) => [cx + X / k, cy + Y / k] };
      ZYCIE.rys(o);
      zywe(t, dt);
      ZYCIE.rysNoc(o);
    }
    napisy();
    droga(t);
    druzyna(t);
    ustDymek(t);
    podzialka();
    MN.forEach((b, i) => {
      const p = etap(i),
        [x, y0] = E(p[0], p[1]),
        y = y0 + Math.max(NIZ[i] * J * k, mE * 0.72),
        w = x > -200 && x < VW + 200 && y > -120 && y < VH + 120;
      if (w != b._w) {
        b._w = w;
        b.style.visibility = w ? "" : "hidden";
      }
      if (!w) return;
      b.style.transform = `translate3d(${x}px,${y}px,0) translate(-50%,-50%)`;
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
        [x, y] = E(p.x, p.y + p.d),
        w = (p.st > 0 || b._o) && x > -160 && x < VW + 160 && y > -40 && y < VH + 40;
      if (w != b._w) {
        b._w = w;
        b.style.visibility = w ? "visible" : "hidden";
      }
      if (!w) return;
      const u = podUI(x, y);
      if (u != b._u) {
        b._u = u;
        b.classList.toggle("pod", u);
      }
      const s = `translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0)`;
      if (s != b._t) b.style.transform = b._t = s;
    });
    const dal = k < kMin() * 1.12 && VW < 700;
    if (dal != ram.classList.contains("daleko")) {
      ram.classList.toggle("daleko", dal);
      kUl = 0;
    }
  }
  let wol = 0,
    ile = 0;
  function klatka(t) {
    if (!ram || !ram.isConnected) return stop();
    raf = requestAnimationFrame(klatka);
    if (document.hidden) return;
    const d = t - ost;
    if (!brud && d < (lek() ? 46 : 31)) return;
    ost = t;
    /* za wolny komputer: zostaje obraz i szlak, bez fal i chmur */
    if (gl && d < 900) {
      wol += d;
      if (++ile == 40) {
        if (wol / ile > (window.WOLNO || 170)) {
          gasGL();
          cv.classList.remove("on");
        }
        wol = ile = 0;
      }
    }
    rys(t, Math.min(0.06, d / 1000));
  }
  function gasGL() {
    if (!gl) return;
    const e = gl.getExtension("WEBGL_lose_context");
    gl = null;
    if (e) e.loseContext();
  }
  function stop() {
    cancelAnimationFrame(raf);
    cancelAnimationFrame(anim);
    raf = 0;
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
  function wstaw(r, rch, nr, co) {
    stop();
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
    dym_ = r.querySelector(".dymek");
    dD = null;
    miL = 0;
    { const b = r.querySelector('.lupa [data-z="noc"]'), n = !!ZYCIE.noc(); b.setAttribute("aria-pressed", n); b.classList.toggle("wl", n); if (!rch || bezR()) b.style.display = "none"; }
    MN = [...r.querySelectorAll(".men")];
    PS = [...r.querySelectorAll(".pasek button")];
    PK = [...r.querySelectorAll(".pkt")];
    wyb = null;
    kUl = 0;
    OBRAZY.adres("medaliony")
      .then(u => r.style.setProperty("--med", `url("${u}")`))
      .catch(() => {});
    if (!mala)
      OBRAZY.obrazek("mapa-mala")
        .then(im => {
          mala = im;
          brud = true;
          if (ram && !raf) rys(performance.now());
        })
        .catch(() => {});
    rozm();
    gesty();
    wybrany(nr);
    /* pierwsze wejście: cała kraina z lotu ptaka, potem kamera zniża się do drużyny */
    if (pierwszy && ruch && !lek()) {
      ustaw(...cel([WW / 2, WH / 2], kMin()), kMin());
      const rr_ = r;
      setTimeout(() => {
        if (ram === rr_ && k <= kMin() * 1.001) lec(etap(nr), kDom(), 3200);
      }, 1500);
    } else ustaw(...cel(etap(nr), kDom()), kDom());
    pierwszy = false;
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
        brud = true;
        if (ram && !raf) rys(performance.now());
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
    const a = DR[et[ogrn(nr - 1, 0, 8)]],
      b = DR[et[ogrn(nr, 0, 8)]];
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
        const o = u < 1 && p.o < 0.62 * J && Math.abs(sw - p.s) < 0.62 * J;
        if (o == !!PK[i]._o) return;
        PK[i]._o = o;
        PK[i].classList.toggle("obok", o);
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
  return { html, wstaw, stop, idz, pokaz, ustaw: (x, y, q) => ustaw(x * WW - VW / 2 / q, y * WH - VH / 2 / q, q), gotowe: () => ({ mala: !!mala, kafle: KAF.filter(q => q.im).length, dokladne: DOK.filter(q => q.im).length }), dymek: () => (dD ? dD.q : null), punkty: () => PU.map(p => ({ k: p.k, n: p.n, st: p.st })), pokazP: q => pokazP(PU.findIndex(p => p.k == q)), gra: () => !!gl, widok: () => ({ cx, cy, k, scena, wyb: wyb == null ? null : PU[wyb].k, idzie: sw >= 0, min: kMin(), max: kMax() }) };
})();
