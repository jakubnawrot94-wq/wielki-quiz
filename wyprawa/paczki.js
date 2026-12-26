/* Aplikacja na telefon: obrazy mapy leżą w paczkach mapa-1.js, mapa-2.js… i wczytują się dopiero wtedy, gdy któryś jest potrzebny.
   Składa je zbuduj.py. W Claude i w wersji z osobnymi plikami ten kawałek nic nie robi. */
if (window.APKA)
  (() => {
    const GDZIE = @@spismap@@,
      paczki = {},
      mam = {},
      A = OBRAZY.adres,
      O = OBRAZY.obrazek;
    window.WQM = {};
    const paczka = i =>
      paczki[i] ||
      (paczki[i] = new Promise((ok, no) => {
        const s = document.createElement("script");
        s.src = "mapa-" + i + ".js";
        s.onload = () => {
          s.remove();
          WQM[i] ? ok(WQM[i]) : no("pusta mapa-" + i + ".js");
        };
        s.onerror = () => {
          s.remove();
          delete paczki[i];
          no("brak mapa-" + i + ".js");
        };
        document.head.appendChild(s);
      }));
    const adres = n =>
      mam[n] ||
      (mam[n] = paczka(GDZIE[n])
        .then(g => {
          const b = atob(g[n]),
            u = new Uint8Array(b.length);
          for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);
          delete g[n];
          return URL.createObjectURL(new Blob([u], { type: "image/webp" }));
        })
        .catch(e => {
          delete mam[n];
          throw e;
        }));
    OBRAZY.adres = n => (GDZIE[n] ? adres(n) : A(n));
    OBRAZY.obrazek = n =>
      GDZIE[n]
        ? adres(n).then(
            u =>
              new Promise((ok, no) => {
                const i = new Image();
                i.onload = () => ok(i);
                i.onerror = () => no(n);
                i.src = u;
              })
          )
        : O(n);
  })();