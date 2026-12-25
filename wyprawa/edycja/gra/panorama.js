/* Panorama wyprawy (od 2.2.0): dziewięć malowanych miejsc sklejonych w jeden długi obraz w kolejności szlaku. Obrazy: grafika/pan-*.webp, wymiary i przebieg szlaku: PANORAMA w panorama-dane.js (robi je malarz/panorama.py w repozytorium).
   To nie mapa: odległości i kształt krain nie są tu odwzorowane, a gdzie leży dane miejsce, mówi opis (pole g w MES).
   Warstwy: kafle jako zwykłe obrazki, nad nimi WebGL (kołysanie, woda, ogień, chmury, mgła na złączach), potem płótno 2D ze szlakiem i pogodą, na wierzchu znaczniki etapów i pasek miniatur.
   Współrzędne „świata”: piksele panoramy (T.w × T.h); cx = lewy brzeg ekranu w świecie, k = skala. */
const MAPA = (() => {
  const T = PANORAMA,
    pt = T.szlak,
    et = T.etapy,
    WW = T.w,
    WH = T.h;
  let ram = null,
    cv = null,
    px = null,
    X2 = null,
    gl = null,
    raf = 0,
    U = {},
    cx = 0,
    k = 1,
    VW = 0,
    VH = 0,
    ruch = false,
    zm = null,
    nrE = 0,
    ost = 0,
    scena = -1,
    brud = true,
    obs = null,
    sw = -1,
    kl = null;
  const lek = () => !!window.LEKKO,
    bezR = () => matchMedia("(prefers-reduced-motion:reduce)").matches,
    los = (a, b) => a + Math.random() * (b - a),
    wyb = a => a[(Math.random() * a.length) | 0];
  /* szlak: kropki co 27 px drogi; DR = odległość punktu od początku */
  const DR = [0];
  for (let i = 1; i < pt.length; i++) DR.push(DR[i - 1] + Math.hypot(pt[i][0] - pt[i - 1][0], pt[i][1] - pt[i - 1][1]));
  const gdzie = s => {
    let a = 0,
      b = pt.length - 1;
    while (b - a > 1) {
      const m = (a + b) >> 1;
      DR[m] <= s ? (a = m) : (b = m);
    }
    const u = Math.max(0, Math.min(1, (s - DR[a]) / (DR[b] - DR[a] || 1)));
    return [pt[a][0] + (pt[b][0] - pt[a][0]) * u, pt[a][1] + (pt[b][1] - pt[a][1]) * u];
  };
  const KR = [];
  for (let s = 0; s < DR[pt.length - 1]; s += 27) KR.push([...gdzie(s), s]);
  const ktora = x => {
    let i = 0;
    while (i < 8 && x > T.szw[i]) i++;
    return i;
  };
  function html(M, S, skok) {
    const done = S ? S.st : 0;
    return `<div class="kafle">${Array.from({ length: T.n }, (_, i) => `<img alt="" draggable="false" data-n="${i}">`).join("")}</div><canvas class="zywa" aria-hidden="true"></canvas><canvas class="pog" aria-hidden="true"></canvas><div class="dolny"></div>
  ${M.map((g, i) => {
    const st = i < done ? "ok" : i == done ? "cur" : "",
      g3 = (S && S.stars[i]) || 0;
    return `<button class="men ${st}" data-i="${i}" ${st == "cur" ? "" : 'tabindex="-1"'} aria-label="${g.n}${st == "ok" ? ", zaliczone, gwiazdki: " + g3 : st == "cur" ? ", następny etap" : ""}"><i>${st == "ok" ? '<svg viewBox="0 0 24 24"><path d="M5 12.500l4.500 4.500L19 7.500"/></svg>' : i + 1}</i><b>${g.n}</b>${st == "ok" ? `<s>${"★".repeat(g3)}<u>${"★".repeat(3 - g3)}</u></s>` : ""}</button>`;
  }).join("")}
  <nav class="pasek" aria-label="Etapy">${M.map((g, i) => `<button data-m="${i}" class="${i < done ? "ok" : i == done ? "cur" : ""}" title="${g.n}" aria-label="Pokaż: ${g.n}"><i style="background-position:${(i / 9) * 100}% 0"></i></button>`).join("")}</nav>`;
  }
  /* ---- kamera ---- */
  const strefa = () => {
    const p = document.querySelector("#gra .pan");
    let r = VW;
    if (p) {
      const q = p.getBoundingClientRect();
      if (q.width < VW * 0.6 && q.left > VW * 0.4) r = q.left - 10;
    }
    return r;
  };
  const maxX = () => Math.max(0, WW - VW / k),
    ogr = x => Math.max(0, Math.min(maxX(), x)),
    naEtap = i => ogr(pt[et[Math.min(i, 8)]][0] - strefa() / 2 / k);
  function rozm() {
    VW = ram.clientWidth;
    const h = ram.clientHeight;
    {
      const p = document.querySelector("#gra .pan:not(.otw)"),
        g = p ? p.getBoundingClientRect().top : h;
      VH = VW < h ? Math.round(Math.max(h * 0.52, Math.min(h * 0.86, g * 1.06))) : h;
    }
    /* pionowy ekran: szlak ma być widać nad panelem */ k = VH / WH;
    ram.style.setProperty("--ph", VH + "px");
    const d = Math.min(devicePixelRatio || 1, Math.max(1, WH / VH)) * (lek() ? 0.85 : 1);
    if (cv) {
      cv.width = Math.round(VW * d);
      cv.height = Math.round(VH * d);
    }
    const e = Math.min(devicePixelRatio || 1, lek() ? 1.5 : 2);
    px.width = Math.round(VW * e);
    px.height = Math.round(VH * e);
    X2.setTransform(e, 0, 0, e, 0, 0);
    ram.querySelectorAll(".kafle img").forEach((im, i) => {
      im.style.left = (i * T.tw - T.pad) * k + "px";
      im.style.width = (T.tw + 2 * T.pad) * k + 1 + "px";
      im.style.height = VH + "px";
    });
    ram.style.setProperty("--m", Math.max(46, Math.min(74, VH * 0.082)) + "px");
    brud = true;
  }
  let anim = 0;
  function plyn(x, ms = 900) {
    cancelAnimationFrame(anim);
    const a = cx,
      b = ogr(x);
    if (bezR() || Math.abs(a - b) < 2) {
      cx = b;
      brud = true;
      if (!raf) rys(performance.now());
      return;
    }
    ms = Math.min(2600, ms + Math.abs(a - b) * 0.22);
    const t0 = performance.now(),
      kr = t => {
        let u = Math.min(1, (t - t0) / ms);
        u = u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
        cx = a + (b - a) * u;
        brud = true;
        if (!raf) rys(t);
        if (u < 1) anim = requestAnimationFrame(kr);
      };
    anim = requestAnimationFrame(kr);
  }
  function gesty() {
    let id = null,
      x0 = 0,
      odl = 0,
      v = 0,
      tt = 0,
      ciag = false;
    ram.onpointerdown = e => {
      if (id != null || e.target.closest(".pasek")) return;
      cancelAnimationFrame(anim);
      id = e.pointerId;
      x0 = e.clientX;
      odl = v = 0;
      ciag = false;
      tt = e.timeStamp;
    };
    ram.onpointermove = e => {
      if (e.pointerId !== id) return;
      const d = e.clientX - x0;
      if (!ciag) {
        if (Math.abs(d) < 7) return;
        ciag = true;
        x0 = e.clientX;
        try {
          ram.setPointerCapture(id);
        } catch (x) {}
        ram.classList.add("ciag");
        return;
      }
      x0 = e.clientX;
      const q = Math.max(6, e.timeStamp - tt);
      tt = e.timeStamp;
      v = 0.65 * v + 0.35 * (-d / k / q);
      cx = ogr(cx - d / k);
      brud = true;
      if (!raf) rys(e.timeStamp);
    };
    ram.onpointerup = ram.onpointercancel = e => {
      if (e.pointerId !== id) return;
      id = null;
      ram.classList.remove("ciag");
      if (ciag) {
        setTimeout(() => (ciag = false), 50);
        if (Math.abs(v) > 0.1 && e.timeStamp - tt < 70) {
          let p = performance.now();
          const kr = t => {
            const d = Math.min(40, t - p);
            p = t;
            cx = ogr(cx + v * d);
            v *= Math.pow(0.9965, d);
            brud = true;
            if (!raf) rys(t);
            if (Math.abs(v) > 0.03) anim = requestAnimationFrame(kr);
          };
          anim = requestAnimationFrame(kr);
        }
      }
    };
    ram.addEventListener(
      "click",
      e => {
        if (ciag) {
          ciag = false;
          e.stopPropagation();
          e.preventDefault();
        }
      },
      true
    );
    let cel = null,
      ct = 0;
    ram.addEventListener(
      "wheel",
      e => {
        e.preventDefault();
        const d = (Math.abs(e.deltaX) > Math.abs(e.deltaY) ? e.deltaX : e.deltaY) * (e.deltaMode ? 30 : 1);
        if (performance.now() - ct > 260 || cel == null) cel = cx;
        ct = performance.now();
        cel = ogr(cel + (d * 1.6) / k);
        if (Math.abs(d) < 40) {
          cancelAnimationFrame(anim);
          cx = cel;
          brud = true;
          if (!raf) rys(ct);
        } else plyn(cel, 240);
      },
      { passive: false }
    );
    ram.querySelectorAll(".pasek button").forEach(b => (b.onclick = () => plyn(naEtap(+b.dataset.m))));
    ram.querySelectorAll(".men:not(.cur)").forEach(b => (b.onclick = () => plyn(naEtap(+b.dataset.i), 500)));
    kl = e => {
      if (!ram || e.ctrlKey || e.altKey || e.metaKey || document.getElementById("ust") || /^(INPUT|TEXTAREA)$/.test(e.target.tagName || "")) return;
      const d = e.key == "ArrowRight" ? 1 : e.key == "ArrowLeft" ? -1 : 0;
      if (d) {
        e.preventDefault();
        plyn(naEtap(Math.max(0, Math.min(8, scena + d))));
      }
    };
    addEventListener("keydown", kl);
  }
  /* ---- kafle: obrazki od razu przy ekranie, reszta po chwili; tekstury tylko w pobliżu widoku ---- */
  const TK = {};
  let wolne = false;
  function kafle() {
    const a = Math.floor(cx / T.tw) - 1,
      b = Math.floor((cx + VW / k) / T.tw) + 1;
    ram.querySelectorAll(".kafle img").forEach((im, i) => {
      if (!im.dataset.ok && (wolne || (i >= a && i <= b))) {
        im.dataset.ok = 1;
        const r = ram;
        OBRAZY.adres("pan-" + i)
          .then(u => {
            im.onload = () => {
              im.classList.add("on");
              brud = true;
            };
            im.src = u;
          })
          .catch(() => {
            if (r === ram) delete im.dataset.ok;
          });
      }
    });
    if (!gl) return;
    for (let i = Math.max(0, a); i <= Math.min(T.n - 1, b); i++) if (!TK[i]) tekst(i);
    if (lek())
      for (const i in TK)
        if ((+i < a - 1 || +i > b + 1) && TK[i].t) {
          TK[i].t.forEach(x => gl.deleteTexture(x));
          delete TK[i];
        }
  }
  function tekst(i) {
    const o = (TK[i] = {}),
      g = gl;
    Promise.all(["pan-" + i, "pan-m" + i, "pan-z" + i].map(n => OBRAZY.obrazek(n)))
      .then(L => {
        if (g !== gl || TK[i] !== o) return;
        gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
        o.t = L.map(im => {
          const x = gl.createTexture();
          gl.activeTexture(gl.TEXTURE0);
          gl.bindTexture(gl.TEXTURE_2D, x);
          for (const [q, w] of [
            [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE],
            [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE],
            [gl.TEXTURE_MIN_FILTER, gl.LINEAR],
            [gl.TEXTURE_MAG_FILTER, gl.LINEAR]
          ])
            gl.texParameteri(gl.TEXTURE_2D, q, w);
          gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, im);
          return x;
        });
        o.od = performance.now();
        brud = true;
      })
      .catch(() => {
        if (TK[i] === o) delete TK[i];
      });
  }
  const VS = "attribute vec2 p;uniform vec2 A;varying vec2 v;void main(){v=vec2(p.x,p.y);gl_Position=vec4(A.x+A.y*p.x,1.-2.*p.y,0.,1.);}";
  /* ruch jak w scenach gry (grafika/modul.html): R kołysanie, G woda, B chmury; Z: światła i przepływ. g = współrzędne wspólne dla całej panoramy, żeby na styku kafli nic nie skakało */
  const FS = `precision highp float;varying vec2 v;uniform sampler2D T,M,Z;uniform float t,X0,TW,ob;uniform vec4 N0,N1;
float h(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),f.x),f.y);}
vec4 mg(vec4 N,float x,vec2 g){float d=clamp(1.-abs(x-N.x+(n(g*vec2(3.,2.)+vec2(t*.03,0.))-.5)*260.)/430.,0.,1.),q=n(g*vec2(5.,6.)-vec2(t*.045,t*.012))*.6+n(g*vec2(12.,15.)-vec2(t*.08,-t*.02))*.4;return vec4(N.yzw,d*d*(3.-2.*d)*smoothstep(.30,.80,q)*(.30+.45*smoothstep(.25,.72,g.y)));}
void main(){float x=X0+v.x*TW;vec2 g=vec2(x/1920.,v.y),px=vec2(1.2/TW,1./900.);vec3 m=texture2D(M,v).rgb;
 float por=.35+.65*n(vec2(g.x*2.1-t*.085,g.y*1.2+t*.02)),a=t*.62+g.x*7.+g.y*3.;
 vec2 w=vec2(sin(a)*.62+sin(a*.47+g.y*13.)*.38+.25,.16*sin(a*.8+g.x*23.));w+=.5*(vec2(n(g*vec2(64.,40.)+t*.22),n(g*vec2(64.,40.)-t*.19+7.))-.5);
 vec2 d=m.r*10.*por*w;d+=m.g*(1.-min(1.,m.r*5.))*vec2(1.3*sin(g.y*210.+t*.55+5.*n(g*vec2(9.,22.)+t*.07)),1.*sin(g.x*70.+t*.4+4.*n(g*16.-t*.06)));
 float qy=clamp(v.y,.003,.997)*.5;vec3 L=texture2D(Z,vec2(v.x,qy)).rgb,F=texture2D(Z,vec2(v.x,qy+.5)).rgb;float A=L.r,fa=L.g,ty=floor(L.b*15.94);vec2 f=(F.rg-.502)*2.;f*=step(.03,length(f));
 if(A>.01&&ty==1.)d+=A*vec2((n(vec2(g.x*88.,g.y*52.+t*1.25))-.5)*10.,(n(vec2(g.x*76.+9.,g.y*46.+t*1.5))-.5)*11.);
 vec3 c;if(F.b>.5){d+=f*9.*sin(t*(.42+fa*.22)+fa*34.);c=texture2D(T,v-d*px).rgb;}
 else if(dot(f,f)>.0008){float q=t*.36+n(g*vec2(15.,10.))*.9,f0=fract(q),f1=fract(q+.5);c=mix(texture2D(T,v-(d+f*30.*(f0-.5))*px).rgb,texture2D(T,v-(d+f*30.*(f1-.5))*px).rgb,abs(f0-.5)*2.);}
 else c=texture2D(T,v-d*px).rgb;
 float cm=smoothstep(.70,.95,m.b);if(cm>0.){float q=t*.022,f0=fract(q),f1=fract(q+.5);vec2 o=vec2(58.*px.x,0.),a0=v-o*(f0-.5),a1=v-o*(f1-.5);float z=abs(f0-.5)*2.,w0=(1.-z)*smoothstep(.70,.95,texture2D(M,a0).b)+1e-4,w1=z*smoothstep(.70,.95,texture2D(M,a1).b)+1e-4;vec3 s=(texture2D(T,a0).rgb*w0+texture2D(T,a1).rgb*w1)/(w0+w1);c=mix(c,s,cm*smoothstep(0.,.25,w0+w1));}
 c*=1.+m.g*.20*(n(vec2(g.x*70.,g.y*150.)+vec2(t*.16,-t*.10))-.5);
 if(A>.01){float q;
  if(ty<1.){q=.5+.5*sin(t*(.8+fa*1.5)+fa*97.);c*=1.+A*(q*.62-.22);}
  else if(ty<2.)c*=1.+A*.46*(n(vec2(t*1.9,fa*60.))-.5);
  else if(ty<3.){}
  else if(ty<6.)c*=1.+A*(.08+.40*sin(t*(.42+fa*.34)+fa*40.));
  else if(ty<8.&&ty>6.5){vec2 r=g*vec2(320.,180.),i=floor(r);float e=h(i+3.),b=pow(max(0.,sin(t*(.45+e*.9)+e*620.)),22.)*step(.76,h(i+5.));vec2 o=fract(r)-.5-(vec2(h(i+11.),h(i+23.))-.5)*.5;c+=A*b*smoothstep(.36,.04,length(o))*(.22+c)*1.15;}
  else if(ty<9.)c*=1.+A*.46*(n(vec2(t*1.6,fa*70.))-.5+.5*(n(vec2(t*.35,fa*31.+5.))-.5));
  else if(ty>10.5&&ty<11.5||ty>12.5){q=n(vec2(g.x*15.-t*.05,g.y*10.-t*.08))*.65+n(vec2(g.x*41.+t*.04,g.y*27.-t*.13))*.35;q=1.+A*(q-.46)*1.2;c*=q<1.?pow(vec3(q),vec3(.55,1.25,1.7)):vec3(q);}}
 vec4 q=mg(N0,x,g);c=mix(c,q.rgb,q.a);q=mg(N1,x,g);c=mix(c,q.rgb,q.a);gl_FragColor=vec4(c*ob,ob);}`;
  function ruszaj() {
    if (gl || !cv) return;
    try {
      gl = cv.getContext("webgl", { alpha: true, premultipliedAlpha: true, antialias: false, depth: false, powerPreference: "low-power" });
      if (!gl) return;
      const sh = (q, s) => {
          const o = gl.createShader(q);
          gl.shaderSource(o, s);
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
      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), gl.STATIC_DRAW);
      const l = gl.getAttribLocation(p, "p");
      gl.enableVertexAttribArray(l);
      gl.vertexAttribPointer(l, 2, gl.FLOAT, false, 0, 0);
      for (const x of ["T", "M", "Z", "t", "A", "X0", "TW", "ob", "N0", "N1"]) U[x] = gl.getUniformLocation(p, x);
      gl.uniform1i(U.T, 0);
      gl.uniform1i(U.M, 1);
      gl.uniform1i(U.Z, 2);
      gl.uniform1f(U.TW, T.tw + 2 * T.pad);
      gl.enable(gl.SCISSOR_TEST);
      gl.enable(gl.BLEND);
      gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      cv.addEventListener("webglcontextlost", () => {
        gl = null;
        cv && cv.classList.remove("on");
      });
    } catch (e) {
      gl = null;
    }
  }
  function obraz(t) {
    if (!gl) return;
    const Wp = cv.width,
      Hp = cv.height,
      q = Wp / (VW / k);
    gl.viewport(0, 0, Wp, Hp);
    gl.scissor(0, 0, Wp, Hp);
    gl.clearColor(0, 0, 0, 0);
    gl.clear(gl.COLOR_BUFFER_BIT);
    gl.uniform1f(U.t, ((t / 1000) * 1.25) % 4000);
    const sr = cx + VW / k / 2,
      S = T.szw.map((x, i) => [Math.abs(x - sr), i]).sort((a, b) => a[0] - b[0]);
    [U.N0, U.N1].forEach((u, j) => {
      const i = S[j][1];
      gl.uniform4f(u, T.szw[i], ...T.kol[i]);
    });
    for (let i = Math.max(0, Math.floor(cx / T.tw)); i < T.n && i * T.tw < cx + VW / k; i++) {
      const o = TK[i];
      if (!o || !o.t) continue;
      const a = (i * T.tw - cx) * q,
        x0 = Math.max(0, Math.round(a)),
        x1 = Math.min(Wp, Math.round(a + T.tw * q));
      if (x1 <= x0) continue;
      gl.scissor(x0, 0, x1 - x0, Hp);
      const X0 = i * T.tw - T.pad;
      gl.uniform1f(U.X0, X0);
      gl.uniform2f(U.A, (((X0 - cx) * q) / Wp) * 2 - 1, (((T.tw + 2 * T.pad) * q) / Wp) * 2);
      gl.uniform1f(U.ob, Math.min(1, (t - o.od) / 900 + 0.02));
      o.t.forEach((x, j) => {
        gl.activeTexture(gl.TEXTURE0 + j);
        gl.bindTexture(gl.TEXTURE_2D, x);
      });
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    }
    cv.classList.add("on");
  }
  /* ---- pogoda: każda cząstka żyje tylko nad swoim miejscem, więc deszcz pada wyłącznie w Bree, a iskry lecą tylko w Morii i Mordorze ---- */
  const POG = [
    [
      ["pyl", 20, ["#fff4b8"]],
      ["motyl", 3, ["#ffd35a", "#ffffff", "#8fd0ff"]]
    ],
    [["deszcz", 130]],
    [["lisc", 16, ["#e08a2c", "#c9541f", "#f0b545"]]],
    [["iskra", 20, ["#ff8a2a", "#ffb95a"]]],
    [
      ["lisc", 14, ["#f2c14e", "#e0a030"]],
      ["pyl", 16, ["#a8e4ff", "#ffe9a0"]]
    ],
    [["wiatr", 16, ["#ffd9b0"]]],
    [["ognik", 16, ["#7dffd8", "#9ffff0"]]],
    [
      ["pyl", 16, ["#fff6cf"]],
      ["motyl", 3, ["#ffffff", "#ffb84a", "#b98cf0"]]
    ],
    [["iskra", 46, ["#ff6a1c", "#ffa03c", "#ff3b12"]]]
  ];
  const spr = {},
    kula = c => {
      if (spr[c]) return spr[c];
      const o = document.createElement("canvas");
      o.width = o.height = 48;
      const g = o.getContext("2d"),
        d = g.createRadialGradient(24, 24, 0, 24, 24, 24);
      d.addColorStop(0, "#fff");
      d.addColorStop(0.18, c);
      d.addColorStop(0.5, c + "55");
      d.addColorStop(1, c + "00");
      g.fillStyle = d;
      g.fillRect(0, 0, 48, 48);
      return (spr[c] = o);
    };
  let PC = [];
  function siej() {
    PC = [];
    const g = (lek() ? 0.55 : 1) * Math.max(0.6, Math.min(1.3, VW / 1300));
    POG.forEach((L, i) =>
      L.forEach(([r, n, c]) => {
        for (let j = 0; j < n * g; j++)
          PC.push({ r, i, c: c ? wyb(c) : "", x: los(0, 1), y: los(0, 1), f: los(0, 6.3), s: los(0.6, 1.4), v: los(0.6, 1.4) });
      })
    );
  }
  function pogoda(t, dt, dx) {
    const q = VH / 900,
      s = t / 1000;
    for (const p of PC) {
      const X = p.x * VW;
      p.x -= (dx * k) / VW;
      const w = cx + X / k,
        l = p.i ? T.szw[p.i - 1] : -9e3,
        r = p.i < 8 ? T.szw[p.i] : 9e6,
        a = Math.max(0, Math.min(1, (w - l) / 170 + 0.3, (r - w) / 170 + 0.3));
      let y = p.y * VH;
      if (p.r == "deszcz") {
        p.y += dt * 1.25 * p.v;
        p.x -= dt * 0.05;
      } else if (p.r == "lisc") {
        p.y += dt * 0.045 * p.v;
        p.x += dt * (0.012 + 0.03 * Math.sin(s * 0.7 + p.f));
      } else if (p.r == "iskra") {
        p.y -= dt * 0.055 * p.v;
        p.x += dt * 0.016 * Math.sin(s * 1.1 + p.f);
      } else if (p.r == "wiatr") {
        p.x += dt * 0.07 * p.v;
        p.y += dt * 0.008 * Math.sin(s + p.f);
      } else if (p.r == "motyl") {
        p.x += dt * 0.03 * Math.sin(s * 0.33 + p.f);
        p.y += dt * 0.035 * Math.cos(s * 0.71 + p.f * 2);
      } else {
        p.x += dt * 0.006 * Math.sin(s * 0.4 + p.f);
        p.y -= dt * 0.006 * Math.cos(s * 0.3 + p.f * 2);
      }
      if (p.x < -0.04) p.x += 1.08;
      if (p.x > 1.04) p.x -= 1.08;
      if (p.y > 1.03) p.y -= 1.06;
      if (p.y < -0.03) p.y += 1.06;
      if (a <= 0.02) continue;
      if (p.r == "deszcz") {
        X2.globalAlpha = a * 0.34 * p.s;
        X2.strokeStyle = "#d5e6ff";
        X2.lineWidth = 1.1 * q;
        X2.beginPath();
        X2.moveTo(X, y);
        X2.lineTo(X - 1.6 * q, y + 19 * q * p.s);
        X2.stroke();
      } else if (p.r == "lisc") {
        X2.save();
        X2.translate(X, y);
        X2.rotate(s * 0.6 * p.v + p.f);
        X2.scale(1, 0.35 + 0.65 * Math.abs(Math.sin(s * 0.9 + p.f)));
        X2.globalAlpha = a * 0.92;
        X2.fillStyle = p.c;
        const z = 7.5 * q * p.s;
        X2.beginPath();
        X2.moveTo(-z, 0);
        X2.quadraticCurveTo(0, -z * 0.8, z, 0);
        X2.quadraticCurveTo(0, z * 0.8, -z, 0);
        X2.fill();
        X2.restore();
      } else if (p.r == "motyl") {
        y = VH * (0.42 + 0.36 * p.y);
        const z = 6.5 * q * p.s,
          m = 0.25 + 0.75 * Math.abs(Math.sin(s * 7.5 + p.f));
        X2.save();
        X2.translate(X, y);
        X2.rotate(Math.sin(s * 0.5 + p.f) * 0.5);
        X2.globalAlpha = a * 0.95;
        X2.fillStyle = p.c;
        X2.strokeStyle = "rgba(50,30,10,.55)";
        X2.lineWidth = 0.8 * q;
        for (const e of [-1, 1]) {
          X2.beginPath();
          X2.ellipse(e * z * 0.62 * m, -z * 0.25, z * 0.62 * m, z * 0.7, e * 0.45, 0, 7);
          X2.ellipse(e * z * 0.45 * m, z * 0.5, z * 0.42 * m, z * 0.46, -e * 0.4, 0, 7);
          X2.fill();
          X2.stroke();
        }
        X2.fillStyle = "#3a2412";
        X2.fillRect(-0.8 * q, -z * 0.6, 1.6 * q, z * 1.3);
        X2.restore();
      } else {
        const og = p.r == "ognik",
          z = (og ? 26 : p.r == "iskra" ? 8 : p.r == "wiatr" ? 6 : 10) * q * p.s;
        if (og) y = VH * (0.5 + 0.38 * p.y);
        X2.globalAlpha =
          a *
          (og
            ? 0.18 + 0.72 * Math.max(0, Math.sin(s * 0.5 * p.v + p.f * 3))
            : p.r == "iskra"
              ? 0.45 + 0.5 * Math.sin(s * 5 * p.v + p.f)
              : 0.25 + 0.55 * (0.5 + 0.5 * Math.sin(s * 1.1 + p.f * 5)));
        X2.drawImage(kula(p.c), X - z, y - z, 2 * z, 2 * z);
      }
    }
    X2.globalAlpha = 1;
  }
  function droga(t) {
    const a = cx - 60,
      b = cx + VW / k + 60,
      do_ = sw >= 0 ? sw : DR[et[Math.min(nrE, 8)]],
      q = Math.max(0.62, k);
    for (const [x, y, s] of KR) {
      if (x < a || x > b) continue;
      const X = (x - cx) * k,
        Y = y * k;
      if (s <= do_) {
        const bl = ruch ? 0.5 + 0.5 * Math.sin(s * 0.012 - t * 0.0024) : 0.5;
        X2.globalAlpha = 0.55;
        X2.fillStyle = "#2a1503";
        X2.beginPath();
        X2.ellipse(X, Y + 1.5 * q, 6.4 * q, 4.6 * q, 0, 0, 7);
        X2.fill();
        X2.globalAlpha = 1;
        X2.fillStyle = "#ffcf5c";
        X2.beginPath();
        X2.ellipse(X, Y, 5 * q, 3.5 * q, 0, 0, 7);
        X2.fill();
        const z = (9 + 7 * bl) * q;
        X2.globalAlpha = 0.35 + 0.45 * bl;
        X2.drawImage(kula("#ffb63a"), X - z, Y - z, 2 * z, 2 * z);
      } else {
        X2.globalAlpha = 0.42;
        X2.fillStyle = "#120b04";
        X2.beginPath();
        X2.ellipse(X, Y + 1.2 * q, 5 * q, 3.6 * q, 0, 0, 7);
        X2.fill();
        X2.globalAlpha = 0.82;
        X2.fillStyle = "#f7ecd2";
        X2.beginPath();
        X2.ellipse(X, Y, 3.4 * q, 2.4 * q, 0, 0, 7);
        X2.fill();
      }
    }
    if (sw >= 0) {
      const [x, y] = gdzie(sw),
        X = (x - cx) * k,
        Y = y * k - 10 * q + Math.sin(t * 0.006) * 3 * q;
      for (const [z, c, o] of [
        [70, "#ffa52e", 0.55],
        [34, "#ffd98a", 1],
        [15, "#ffffff", 1]
      ]) {
        X2.globalAlpha = o;
        X2.drawImage(kula(c), X - z * q, Y - z * q, 2 * z * q, 2 * z * q);
      }
    }
    X2.globalAlpha = 1;
  }
  let ocx = 0;
  function rys(t, dt = 0) {
    if (!ram) return;
    const dx = cx - ocx;
    ocx = cx;
    kafle();
    ram.querySelector(".kafle").style.transform = `translate3d(${-cx * k}px,0,0)`;
    if (gl) obraz(t);
    X2.clearRect(0, 0, VW, VH);
    droga(t);
    if (ruch) pogoda(t, dt, dx);
    MN.forEach((b, i) => {
      const p = pt[et[i]],
        x = (p[0] - cx) * k,
        w = x > -240 && x < VW + 240;
      if (w != b._w) {
        b._w = w;
        b.style.visibility = w ? "" : "hidden";
      }
      if (w) b.style.transform = `translate3d(${x}px,${p[1] * k}px,0) translate(-50%,-50%)`;
    });
    const s = ktora(cx + strefaR / 2 / k);
    if (s != scena) {
      scena = s;
      PS.forEach((b, i) => b.classList.toggle("tu", i == s));
      zm && zm(s);
    }
    brud = false;
  }
  let MN = [],
    PS = [],
    strefaR = 0,
    wol = 0,
    ile = 0,
    pop = 0;
  function klatka(t) {
    if (!ram || !ram.isConnected) return stop();
    raf = requestAnimationFrame(klatka);
    if (document.hidden) return;
    const d = t - ost;
    if (!brud && d < (lek() ? 46 : 31)) return;
    ost = t;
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
    if (gl) {
      const e = gl.getExtension("WEBGL_lose_context");
      gl = null;
      if (e) e.loseContext();
    }
    for (const i in TK) delete TK[i];
  }
  function stop() {
    cancelAnimationFrame(raf);
    cancelAnimationFrame(anim);
    clearTimeout(pop);
    raf = 0;
    if (kl) removeEventListener("keydown", kl);
    kl = null;
    gasGL();
    if (obs) obs.disconnect();
    obs = null;
    ram = null;
    sw = -1;
    PC = [];
  }
  /* r = ramka, nr = etap, na którym stoi kamera, co(i) = wołane, gdy na środku znajdzie się inne miejsce */
  function wstaw(r, rch, nr, co) {
    stop();
    ram = r;
    ruch = !!rch && !bezR();
    zm = co;
    nrE = nr;
    scena = -1;
    wolne = false;
    wol = ile = 0;
    cv = r.querySelector(".zywa");
    px = r.querySelector(".pog");
    X2 = px.getContext("2d");
    MN = [...r.querySelectorAll(".men")];
    PS = [...r.querySelectorAll(".pasek button")];
    OBRAZY.adres("medaliony")
      .then(u => r.style.setProperty("--med", `url("${u}")`))
      .catch(() => {});
    rozm();
    strefaR = strefa();
    cx = ocx = naEtap(nr);
    gesty();
    if (ruch) {
      siej();
      ruszaj();
    }
    rys(performance.now());
    let a = VW + "x" + r.clientHeight;
    obs = new ResizeObserver(() => {
      if (!ram) return;
      const b = ram.clientWidth + "x" + ram.clientHeight;
      if (b == a) return;
      a = b;
      const s = scena;
      rozm();
      strefaR = strefa();
      cx = naEtap(s);
      if (!raf) rys(performance.now());
    });
    obs.observe(r);
    pop = setTimeout(() => {
      wolne = true;
      brud = true;
      if (ram && !raf) rys(performance.now());
    }, 2600);
    if (ruch) {
      ost = performance.now();
      raf = requestAnimationFrame(klatka);
    }
  }
  /* przejście do następnego etapu: światełko idzie po szlaku, a kamera za nim */
  function idz(r, nr, koniec) {
    const a = DR[et[Math.min(nr - 1, 8)]],
      b = DR[et[Math.min(nr, 8)]];
    if (nr < 1 || bezR()) {
      nrE = nr;
      cx = naEtap(nr);
      rys(performance.now());
      koniec();
      return;
    }
    const t0 = performance.now() + 650,
      cz = 5200;
    let pusc = false;
    r.addEventListener("pointerdown", () => (pusc = true), { once: true });
    r.addEventListener("wheel", () => (pusc = true), { once: true, passive: true });
    sw = a;
    const kr = t => {
      if (!ram || r !== ram) return;
      let u = Math.max(0, Math.min(1, (t - t0) / cz));
      u = u * u * (3 - 2 * u);
      sw = a + (b - a) * u;
      if (!pusc) cx = ogr(gdzie(sw)[0] - strefaR / 2 / k);
      brud = true;
      if (!raf) rys(t);
      if (u < 1) requestAnimationFrame(kr);
      else {
        sw = -1;
        nrE = nr;
        brud = true;
        koniec();
      }
    };
    requestAnimationFrame(kr);
  }
  return { html, wstaw, stop, idz, pokaz: i => plyn(naEtap(i)), gra: () => !!gl, widok: () => ({ cx, k, scena, max: maxX() }) };
})();
