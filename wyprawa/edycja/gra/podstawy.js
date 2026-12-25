/* ===== Podstawy: aplikacja czy Claude, dźwięk, małe narzędzia ===== */
window.APKA = location.protocol == "file:" || !!window.WQApp;
window.WQ_WSZYSTKO = 1;
window.WYPRAWA = 1;
window.STOP = true;
window.LEKKO = (() => {
  try {
    const v = localStorage.getItem("wrlekko");
    if (v === "1") return true;
    if (v === "0") return false;
  } catch (e) {}
  return !!window.WQApp || (matchMedia("(pointer:coarse)").matches && Math.min(screen.width, screen.height) < 700);
})();
if (LEKKO) document.documentElement.classList.add("lekko");
if (window.WQApp) document.documentElement.classList.add("apk");
const ls = {
  g: (k, d) => {
    try {
      const v = localStorage.getItem(k);
      return v === null ? d : v;
    } catch (e) {
      return d;
    }
  },
  s: (k, v) => {
    try {
      v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v);
    } catch (e) {}
  },
  j: k => {
    try {
      return JSON.parse(localStorage.getItem(k));
    } catch (e) {
      return null;
    }
  }
};
window.wqTloOn = ls.g("wrmtlo", "1") !== "0";
window.wqCiszaT = false;
window.wqUkryta = () => document.hidden && !(window.WQApp && typeof WQApp.muzyka == "function" && wqTloOn && !wqCiszaT);
const $ = x => document.getElementById(x),
  esc = x => String(x).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]),
  rr = n => Math.floor(Math.random() * n);
let TBL = "shire",
  AC = null,
  TMR = null,
  SND = ls.g("wrsnd", "1") !== "0",
  VOL = Math.max(0, Math.min(100, +ls.g("wrvol", 50) || 0));
function toast(t) {
  let e = $("toast");
  if (!e) {
    e = document.createElement("div");
    e.id = "toast";
    e.setAttribute("role", "status");
    document.body.appendChild(e);
  }
  e.textContent = t;
  e.classList.add("on");
  clearTimeout(e._t);
  e._t = setTimeout(() => e.classList.remove("on"), 2600);
}
window.drawScene = function () {};
function sfx() {}
const MUSIC = (() => {
  let on = ls.g("wrmus", "1") !== "0",
    mv = Math.max(0, Math.min(100, +ls.g("wrmusv", 35))),
    armed = false;
  const start = () => {
      try {
        window.DZW && DZW.start(armed);
      } catch (e) {}
    },
    arm = () => {
      if (armed && AC && AC.state == "running") return;
      armed = true;
      start();
    };
  ["pointerdown", "pointerup", "click", "touchend", "keydown"].forEach(e => addEventListener(e, arm, true));
  setTimeout(arm, 400);
  document.addEventListener("visibilitychange", start);
  return {
    start,
    duck() {},
    get on() {
      return on;
    },
    get vol() {
      return mv;
    },
    wl(v) {
      on = !!v;
      ls.s("wrmus", on ? 1 : 0);
      start();
    },
    setVol(v) {
      mv = v;
      ls.s("wrmusv", v);
      start();
    }
  };
})();
/* ===== Kamera: obraz miejsca jest większy niż ekran, a widok wędruje po nim z każdym pytaniem ===== */
window.KAM = document.getElementById("dryf");
const KAMERA = (() => {
  const k = document.getElementById("kamera");
  let w = 0,
    h = 0,
    p = 0.5,
    q = 0.5;
  const ust = (a, b, nagle) => {
    p = a;
    q = b;
    if (nagle) k.style.transition = "opacity 1.1s";
    k.style.transform = `translate3d(${-(w - innerWidth) * (0.03 + 0.94 * p)}px,${-Math.max(0, h - innerHeight) * (0.05 + 0.9 * q)}px,0)`;
    if (nagle) {
      k.offsetWidth;
      k.style.transition = "";
    }
  };
  const roz = () => {
    const W = innerWidth,
      H = innerHeight;
    h = W < H ? H * 0.66 : Math.max(H * 1.16, (W * 1.16 * 9) / 16);
    w = (h * 16) / 9;
    if (w < W * 1.12) {
      w = W * 1.12;
      h = (w * 9) / 16;
    }
    k.style.width = w + "px";
    k.style.height = h + "px";
    window.KADR = [w, h];
    document.documentElement.style.setProperty("--kh", h + "px");
    ust(p, q, 1);
  };
  roz();
  addEventListener("resize", roz);
  return { ust, etap: (i, n) => ust(n < 2 ? 0.5 : 0.04 + (0.92 * i) / (n - 1), 0.5 + 0.42 * Math.sin(i * 2.1 + 0.6)) };
})();
