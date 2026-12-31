# Wielki Quiz – zasady pracy w tym repozytorium

Gra planszowa z pytaniami (6 kategorii × 1000 pytań, 1–6 graczy, gra przez internet P2P).
Właściciel: Jakub. Komunikacja po polsku.

## Jak działają aktualizacje
- `game/` to zawartość gry. Aplikacja na Windows (Electron, `app/main.js`) przy każdym starcie
  pobiera `game/version.json` z `https://raw.githubusercontent.com/jakubnawrot94-wq/wielki-quiz/main/game/`.
  Jeśli wersja jest wyższa niż zainstalowana, pobiera pliki z listy `files`, sprawdza `sha256`
  i uruchamia nową wersję. Bez internetu działa ostatnia pobrana.
- Gracze online muszą mieć tę samą wersję (`<meta name="wq-version">`), inaczej gra blokuje dołączenie.

## Wydanie zmiany w grze (bez nowego instalatora)
1. Zmień `game/index.html` (jeden plik: pytania w `const Q=[...]`, style, logika).
2. Podbij wersję i przelicz sumy: `python3 scripts/release.py X.Y.Z "opis zmian"`.
   Bez tego kroku aplikacje NIE pobiorą zmiany, a zła suma = aktualizacja odrzucona.
3. Commit + push na `main`. Raw GitHub cache'uje do ~5 minut.
4. Ta sama gra jest też artefaktem w Claude: https://claude.ai/artifact/QcdSj1whpQth6cH2cntfce – opublikuj tam też.

## Nowy instalator (tylko przy zmianach w `app/main.js` lub Electronie)
`scripts/build-win.sh` (Linux + wine64 + p7zip-full). Wynik `app/dist/WielkiQuiz-Instalator-*.exe`;
do wysłania przez czat pakuj w .zip (czat nie pozwala pobrać .exe).

## Stan projektu (notatka robocza, 12.12.2026)
- Gra (opis z 3.15.0; nowsze zmiany niżej) – 20 000 pytań (od 3.33.0), 72 flagi, zgłaszanie błędnych pytań (w Claude: db `reports`; w aplikacji: przycisk „Wyślij do Claude” otwiera issue na GitHubie – czytaj `gh api repos/jakubnawrot94-wq/wielki-quiz/issues`), łączenie graczy w statystykach, czat w grze online (kolekcja `rooms/KOD/chat`, skrypt „Czat w grze online” przed </body>), pojedynki (bilans gier 1 na 1, `wrduel`, karta „⚔️ Pojedynki” na górze statystyk ogólnych), stałe profile graczy `PROF` (Kuba, Mikołaj – przyciski na ekranie imion), lektor pytań (w Claude: capability tts, poza Claude: speechSynthesis; `wrtts`, przełącznik w panelu Ustawienia).
- Gra online poza Claude (3.14.0): host i gość łączą się równolegle przez publiczne brokery MQTT po WebSocket (`MQB`: HiveMQ wss:8884, EMQX wss:8084; tematy `wielkiquiz-jn7/KOD/h` i `/c/<gid>`, własny klient `mqClient`) oraz przez WebRTC/PeerJS; wygrywa pierwsza droga, która odeśle stan pokoju (`NET.via`). Powód: WebRTC nie przechodził przez NAT u Jakuba i Mikołaja (timeout 20 s). Test lokalny: `python3 /home/claude/work/net/mqt.py mq|both|rtc` (broker amqtt `net/broker.py` na ws://127.0.0.1:18832, PeerServer `cd desk && npx peerjs --port 9000 --path / --host 127.0.0.1`). Nadpisanie listy brokerów: localStorage `wrmqb`. Test czatu (też po ponownym dołączeniu): `python3 net/chat.py mq --rejoin`.
- Okno „Gra online” (3.15.0): wybór trybu (normalny/szybki) i czasu odpowiedzi (`oModeUI`, `oModeSave`); organizator zapisuje `qm`/`tm` w dokumencie pokoju, goście widzą je tylko do odczytu; przy starcie `P[0].qm`, `P[0].tm`, `P[0].gid`, `P[0].t0` (online timer bierze `G.p[0].tm`, nie lokalne TMS). Czat w poczekalni jest wbudowany w okno (`#olc`, klasa `#chp.inl`), po starcie gry wraca jako pływający przycisk. Test: `python3 net/lob.py`.
- Nowe pytania dodawane są blokiem `const ADDQ=[...]` tuż przed linią `Q.forEach(...hk(...))`.
- Testy Playwright (stare, poza repo): /home/claude/work (qn, kb, endt, fitst, rt4, hdr3t, svdel, thc, mus, me/t2.py, rp/t.py, rp/mg.py);
  przed testami `cp game/index.html /home/claude/work/game.html`.
- Narzędzie do wykrywania duplikatów pytań: /home/claude/work/add/dd.py <plik> <kategoria>.
- Artefakt: slug bf3bae24-d7c5-4502-8ec9-3b6ad15a2d53 (wersję bazową bierz z get_artifact).
- Instalator 12.12.2026: app/dist/WielkiQuiz-Instalator-1.1.0.exe (gra 3.2.0), zip w /home/claude/work.
  Sprawa zamknięta – Jakub ma instalator.

## Grafika 3D (3.16.0 i 3.17.0, 16.12.2026)
- Wszystkie motywy (57 od 3.26.0) mają tła wyrenderowane w Blenderze. Źródła: `grafika/` (`kit.py` – materiały, niebo, kamera, render i obróbka; `props.py` – rekwizyty;
  `sc_*.py` – sceny `s_<motyw>`; `sc_biblioteka.py` – osobny skrypt „Biblioteki”; `assets.py` – faktury planszy, kostka, pionek, puchar; `lights.py` – pozycje płomieni do migotania).
- Blender działa bez instalacji programu: `uv venv v && uv pip install --python v/bin/python bpy numpy OpenEXR opencv-python-headless pillow` (działało: bpy 5.3.1, Python 3.13).
  Podgląd sceny: `v/bin/python -W ignore grafika/run.py plaza -o /tmp/prev` (ok. 10–20 s). Pełny render: `-w 1440 -s 14` (ok. 1 min na scenę na 2 rdzeniach).
  Układ kadru 1600×900 od 3.19.0: plansza zasłania trapez ok. (205,80) (1080,80) (1265,850) (15,850), panele x 1283–1588 (sceny sprzed 3.19.0 projektowano pod mniejszą planszę: (180,98) (965,98) (1130,783) (20,783), panele od x 1156). Rekwizyty stawiaj w wolnych miejscach przez `at(px,py)` / `scr(px,py)`.
- `python3 grafika/wstaw.py <katalog renderów .png> <katalog dodatków>` pakuje tła do `game/grafika.js` (dla aplikacji),
  zapisuje osobne `grafika/artefakt/grafika/*.webp` (dla artefaktu w Claude) i wstawia blok z `grafika/modul.html` do `game/index.html` (między znacznikami „GRAFIKA 3D”).
  Zmiany w module rób w `grafika/modul.html`, nie w `index.html`.
- „Rohan” (3.17.0) i „Fantasy” (3.26.0), a do 3.48.1 także „Shire”, to obrazy z generatora na Hugging Face (Z-Image Turbo, 2048×1152), źródła w `grafika/zrodla/`; darmowy limit konta Jakuba to ok. 4 obrazy na dobę.
  Reszta to nadal Blender. Jakub nie chce kanciastych, „minecraftowych” brył – domki, skały i góry mają być zaokrąglone, organiczne (`clif()`, `mountains()` z erozją, `house()` z giętym dachem).
- Ruch w tle (3.17.0): ma być **delikatny i powolny** (wprost życzenie Jakuba). WebGL w `modul.html` (`FS`) kołysze sam obraz według maski `ruch-<motyw>.webp` (480×270):
  R = wychylenie drzew/trawy/tkanin, G = woda i lawa, B = niebo (chmury płyną `CHMURY[motyw]` px). Siła wiatru: `SILAW`. Cząsteczki: `FXT`. Błędne ogniki na Martwych Bagnach: `BLEDNE` (pozycje z `lights.py`), dym z kominów w Shire: `DYM`.
  Maski: `v/bin/python -W ignore grafika/run.py --maska -o <maski> <motywy>` (obiekty oznaczone `rr(o,'drzewo')` / `woda()`), a dla obrazów z generatora i „Biblioteki” `maski_reczne.py`. `wstaw.py` szuka ich w katalogu `maski` obok katalogu dodatków.
  Gdy WebGL nie działa, jest za wolno (średnio > 70 ms na klatkę) albo system ma ograniczony ruch, zostaje nieruchomy obraz. Przełącznik: Ustawienia → „Ruch w tle” (`localStorage wrruch`).
  Test ruchu bez karty graficznej: `window.WOLNO=9e9` w skrypcie startowym testu (inaczej gra wyłącza falowanie jako za wolne i widać tylko cząsteczki) i Chromium z `--use-angle=swiftshader --enable-unsafe-swiftshader`.
- Rysowanych teł i plansz nie ma od 3.34.0 (życzenie Jakuba), przełącznika „Grafika” też nie – patrz ostatnia sekcja.
- Publikacja w Claude: `index.html` + wszystkie pliki z `grafika/artefakt/grafika/` pod ścieżką `grafika/` (bez `grafika.js`).

## Dźwięk (3.18.0, 16.12.2026)
- Najważniejsze dla Jakuba: muzyka i odgłosy mają **pasować** do motywu i do obrazu; odgłosy otoczenia są **ciche**, pod muzyką.
- Moduł: `dzwiek/modul.html` (`window.DZW`), wstawiany do `game/index.html` między znacznikami „DŹWIĘK”. `SCENY` = odgłosy każdego motywu (`l` – pętle z głośnością w dB, `j` – pojedyncze dźwięki z odstępem w sekundach),
  `MAT`/`KROK` – dźwięk pionka zależnie od planszy, `DZW.grzmot(x)` – grzmot po błyskawicy (wywołuje go moduł grafiki), `DZW.stan()` – podgląd do testów. Suwak „Odgłosy otoczenia”: `localStorage wrotov` (0–100, domyślnie 50).
- Pliki: `game/audio/{m,o,j}-<nazwa>.<skrót>.mp3` (m – muzyka, o – pętla otoczenia, j – pojedynczy dźwięk). **Nie ma ich w `version.json`**: aplikacja pobiera je przy pierwszym użyciu z raw GitHub i trzyma w IndexedDB `wqdzwiek`,
  a artefakt bierze je z `audio/`. Gdy pliku nie da się pobrać, gra dawna muzyka generowana na żywo (`MUSIC`). Efekty gry (kostka, odpowiedzi) są wbudowane w `index.html`.
- Budowanie (pliki robocze poza repo, w `/home/claude/audio`): `graj.py` (40 utworów własnych), `zrob_el.py` (pętle z 13 utworów ElevenLabs), `otoczenie.py`, `gra.py`, potem
  `python3 dzwiek/pakuj.py <muz> <oto> <gra>`, `python3 dzwiek/szwy.py` (kontrola złączeń pętli) i `grafika/wstaw.py`. Źródła i licencje: `dzwiek/ZRODLA.md`.
- ElevenLabs: darmowe 10 000 kredytów miesięcznie (muzyka 15 kredytów/s, efekty ok. 3,3/s), odnawiają się 25. dnia. W grudniu 2026 zużyte 9 966 z 10 000 (następne dopiero po 25.12). **Nie przekraczać limitu bez zgody Jakuba.**
- Publikacja w Claude: oprócz `index.html` i `grafika/*.webp` także wszystkie `game/audio/*.mp3` jako `audio/<nazwa>.mp3`.

## Ekran startowy – jeden panel (3.18.0)
- Na życzenie Jakuba menu, imiona graczy i „Gra online” są w **jednym** panelu: `#startrow` to karta i siatka 12 kolumn, a `#setup` i `#prefs` mają `display:contents`; kolejność ustala CSS `order` w bloku „JEDEN PANEL” w `index.html`.
  Nowy element dodany do `#setup` trafia na całą szerokość (order 40). Skalowanie: `startFit()`.
- Przełącznik „Ruch w tle” dokłada `doPanelu()` z `grafika/modul.html` także po kliknięciu zębatki (do 3.17.0 nie było ich widać).
- Kostka: biała, oczka wyraźnie pomarańczowe (`grafika/kostka_biala.py` po `assets.py`).

## Nowe motywy i układ (3.19.0, 16.12.2026)
- Motywy: `grabow` („Miasto Grabów nad Prosną” – rynek po remoncie według zdjęć: biała fontanna z granitową kulą, czarne latarnie, kamienice, hełmy wież, chorągiew z pelikanem z herbu: `grafika/herb.py`), `halloween` (25–31.10 w „Motywie dnia”),
  `niepodleglosc` („11 listopada”, 10–11.11). Sceny: `grafika/sc_e.py`, muzyka: `dzwiek/utwory3.py` (Grabów – walc własny, 11 listopada – polonez „Pożegnanie Ojczyzny”), Halloween – ElevenLabs.
- Dodanie motywu: scena `s_<nazwa>` → `run.py` (render i `--maska`) → `lights.py <nazwa>`; `wstaw.py` (lista `K`; arkusz miniatur ma od 3.26.0 8×8 = 64 miejsca; przy 65. motywie zwiększyć w `wstaw.py` i dwa razy w `modul.html`), `modul.html` grafiki (`MAT`, `FXT`, `CHMURY`, `SILAW`),
  `modul.html` dźwięku (`SCENY`, `MAT`), `pakuj.py` (lista `K`), a w `index.html`: `TNAMES`, `dayTbl`, lista w ustawieniach, kafelek `data-t` w `#prefs`, grupy motywów, style `data-tbl`, `TH`, a do planszy wpis w `M` w `plansza_motywy.py`.
- Ekran gry: panele po prawej mają 285 px przy skali 1 (`PW` w `fit()`), czyli ok. 19% szerokości okna (wcześniej 27%), a plansza bierze resztę – wprost życzenie Jakuba, żeby plansza była jak największa.
- „Czas na odpowiedź” i „Ile osób gra?”: etykieta stoi tuż przy przyciskach (`.rz`, `--lw`), też w oknie „Gra online”.
  Od 3.22.3 przyciski wypełniają całą resztę szerokości panelu (życzenie Jakuba): liczby graczy to siatka 6 szerokich, zaokrąglonych przycisków, też na telefonie. Od 3.22.4 napis „Ile osób gra?” stoi przy lewej krawędzi (bez `--lw`), a przyciski zaczynają się zaraz za nim.

## Poprawki wyglądu (3.19.1 i 3.19.2, 17.12.2026)
- Panel tury (`#act`): wszystko wyśrodkowane. Czarny pasek ikon ma w grze dokładnie szerokość paneli pod nim (`--sw` ustawiane w `fit()`, od 900 px szerokości okna).
- Pola na szprychach mają ten sam rozmiar co na obręczy (32×34; środki w odległości `53.2+35.6*k` od środka planszy), dlatego koło w środku jest nieco mniejsze (pierścień r=32). Rozmiar pola jest w dwóch miejscach: `board()` i efekt śladu pionka.
- Na dużym ekranie gra nie przewija strony po rzucie (`scrollIntoView` tylko poniżej 900 px), bo przy płaskiej planszy ucinało to górny pasek.
- Ekran startowy: wiersz „Masz zapisaną grę” + przyciski to jedna wyśrodkowana grupa `.wzn` (`wznRow()`, 3.19.2); pokazuje się też po powrocie z „Gry online” (wcześniej znikał).

## Aplikacja na telefon i odporne połączenie (3.20.0, 17.12.2026)
- `app-android/` – aplikacja na Androida (pakiet `pl.wielkiquiz.gra`, Android 7+, WebView). Budowanie: `app-android/build.sh <katalog>` z paczek Ubuntu (lista w skrypcie; hosty Google są tu zablokowane).
  Kompilujemy względem API 23, więc nowsze funkcje tylko pośrednio (refleksja, `stub/`), a Java bez lambd (dx). `targetSdk 33` celowo: od 34 usługa w tle wymaga typu, od 35 obowiązkowy jest tryb bez ramek.
- **Klucz podpisu**: stary (17.12.2026) zaginął. Od 22.12.2026 obowiązuje **nowy** w `/home/claude/klucz-android/` (p12 + hasło; NIE w repozytorium), odcisk SHA-256 certyfikatu zaczyna się od `7d58f43b8347acb0`. Kopię dostał Jakub (`Klucz-Wielki-Quiz-ZACHOWAJ.zip`). Gdy nie ma go w środowisku, poprosić o ten plik; nie tworzyć kolejnego.
  Identyfikator aplikacji w telefonie zmienił się na `pl.wielkiquiz.quiz` (`PAK` w `build.sh`; kod dalej w pakiecie `pl.wielkiquiz.gra`), dlatego nowa aplikacja instaluje się obok starej (1.0–1.2, `pl.wielkiquiz.gra`), a statystyki przenosi synchronizacja. Wyprawa przy następnym APK: `pl.wielkiquiz.podroz`.
  Nowy APK jest potrzebny tylko przy zmianach w `app-android/` (podbij `versionCode` i `versionName`). Zmiany gry aplikacja pobiera sama z `game/version.json`: tylko zmienione pliki, z kontrolą sum, także po powrocie z tła (co 30 min).
- Gra rozpoznaje aplikację po `window.APKA` (`file:` albo most `window.WQApp`). Most: `online`, `ekran`, `powiadom`, `udostepnij`, `czytaj`/`cicho`/`glos`, `uruchomNowa`; z Androida do gry: `wqWstecz()`, `wqNowaWersja(v)`. Kod w bloku „TELEFON” przed `</body>`.
- Telefon (≤700 px): pochylenie planszy domyślnie 20°, plansza na całą szerokość, dotyk trafia w najbliższe podświetlone pole (do 34 px), na niskich ekranach kostka jest tuż pod planszą. Aplikacja na telefonie działa tylko w pionie (na tablecie dowolnie).
- Sieć: organizator numeruje zmiany (`n`) i odsyła je wszystkim; gość trzyma niepotwierdzone zmiany w `NET.pend` i ponawia je, więc ruch z chwili przerwy nie ginie. `netBudz()` po powrocie na ekran, `netWroc()` pełne ponowne dołączenie, baner `#netst`.
  Trwająca partia jest zapamiętana 12 h (`wrhost` u organizatora z całym stanem, `wrgosc` u gościa) – przycisk „Wróć do gry online” w menu. Komunikat `end` = organizator wyszedł.
- Testy (poza repo, `/home/claude/shots`): `tl.py` (telefon z udawanym mostem, komputer), `on2.py gosc|org|zabity|wyjscie`, `on3.py rtc|mix`, `kon.py`, `tel.py`, `tel2.py`, `klaw.py`, `rozm.py`; przed nimi uruchom `net/broker.py`, `net/proxy.py` i `peerjs` na porcie 9000.
- APK 1.1 (17.12.2026): wersja 1.0 padała przy starcie (w anonimowym `Thread` wywołanie `start()` trafiało w `Thread.start()`). Od tej pory **przed każdym nowym APK puść `app-android/test.sh`** – uruchamia prawdziwy kod z `src/` na atrapie Androida (`app-android/test/`).
  Po awarii aplikacja przy następnym włączeniu pokazuje opis błędu z przyciskiem „Wyślij opis błędu” (`awaria.txt`).

## Płynność na telefonie i muzyka w tle (3.21.0, APK 1.2, 17.12.2026)
- **Tryb lekki** `window.LEKKO` / `html.lekko` (aplikacja na telefonie i małe ekrany dotykowe; wymuszenie: localStorage `wrlekko` 1/0). Blok „PŁYNNOŚĆ” w `index.html`: plansza 3D jest sklejana w jeden obrazek (`pokaz3()` w `grafika/modul.html`),
  w `#bd` są tylko podświetlenia; bez `backdrop-filter`, bez niekończących się animacji, konfetti rzadsze, „Ruch w tle” domyślnie wyłączony (włączony: 20 kl./s, pół rozdzielczości, pauza przy rzucie, skoku i pytaniu – `window.PAUZA`). **W bezruchu telefon ma nie rysować żadnej klatki.**
- Ruch pionka (`hopTo`) i kostki to animacje `transform` (WAAPI) liczone przez układ graficzny, na wszystkich urządzeniach. Nie wracać do `left/top`, bo na słabym telefonie widać wtedy tylko ostatnie pole. `board()` rysuje tylko podświetlenia (`#bdt`).
- Na telefonie nie pobieramy na zapas muzyki wszystkich motywów (38 MB), tylko wybrany motyw.
- **Muzyka w tle** (od APK 1.2): most `WQApp.muzyka(bool)`, z Androida `wqCisza(0/1)`; `wqUkryta()` zastępuje `document.hidden` w kodzie muzyki; przełącznik w Ustawieniach (`wrmtlo`). `Usluga` trzyma grę przy życiu i ma przycisk „Wycisz”, rozmowa telefoniczna ucisza muzykę (audio focus), wyrzucenie z listy aplikacji zamyka wszystko.
- Testy: `perf.py [katalog gry] [spowolnienie] [motywy]`, `zacina.py` (co widać przy zapchanym telefonie), `muztlo.py`.

## Synchronizacja urządzeń (3.22.0, 17.12.2026)
- Wspólne na telefonie, komputerze i w Claude: statystyki, pojedynki, historia, zapisane gry, zadane pytania, zapamiętani gracze, motyw i tryb gry. Źródło: `synchro/modul.html` (blok „SYNCHRONIZACJA”), wstawiane przez `python3 synchro/wstaw.py`
  (zmiany rób tam, nie w `index.html`). Podpisy: `synchro/podpis.src.js` → esbuild → `podpis.min.js` (@noble/curves 2.5.0, MIT), liczone w wątku w tle.
- **Dane lokalne się nie mieszają**: `wrcareer` i `wrduel` to zawsze dane TEGO urządzenia. Dokumenty innych są w `wrsyd`. Wszystko, co pokazuje statystyki, czyta przez `window.WD` (`WD.kariera()`, `WD.partie()`; blok „WSPÓLNE DANE” w `index.html`):
  partie łączą się po `gid`, liczniki sumują po urządzeniach, ta sama partia online na dwóch połączonych urządzeniach liczy się raz. Nigdy nie wpisuj danych z `WD` z powrotem do `wrcareer`/`wrduel` (policzyłyby się podwójnie).
- Łączenie graczy, jego cofnięcie i „Wyczyść statystyki” to zdarzenia `wrsye` (nic nie jest przepisywane; stare liczniki dostają klucz „imię|zdarzenie”). Po zmianie danych podbij `window.wqVer`.
- Aplikacje: 8 publicznych serwerów Nostr (`SERW`, kind 30078, dokument `urządzenie.część`), treść AES-GCM, klucze z kodu 12-znakowego (PBKDF2). Bez konta i bez opłat. Repozytorium jest publiczne, więc żadnego kodu ani klucza nie wolno tu zapisać.
  Każde urządzenie trzyma kopię danych wszystkich i odtwarza je, gdy serwery je zgubią. Sprawdzone na żywo 17.12: nos.lol, relay.primal.net, nostr.mom, relay.snort.social, offchain.pub, relay.nostr.net, nostr.bitcoiner.social.
- Kiedy: 2–3,5 s po starcie, po partii, po powrocie na ekran, przy otwarciu statystyk, co ok. 3 min w menu. Nigdy w trakcie ruchu.
- Gra w Claude: CSP blokuje internet, więc zapis idzie do prywatnej części bazy artefaktu (`data/users/<id>/…`, wspólna dla wszystkich miejsc, gdzie Jakub otwiera Claude), a z aplikacjami dane przenosi się wklejeniem tekstu `WQ1.…` (Ustawienia → Synchronizacja).
  Most przez Hugging Face odpadł: darmowe konto nie może już uruchamiać programów (Gradio/Docker wymagają PRO).
- Testy: `synchro/test/` (`node relay.mjs 19201 19202 19203` w katalogu z `ws` i `@noble/curves`, potem `sy2.py` dwa urządzenia, `sy3.py` Claude, `sy4.py` prawdziwa gra online, `sy5.py` duże dane). Nadpisanie listy serwerów: localStorage `wrsyn`.
  Uwaga na testy z `file://`: skrypt startowy (`add_init_script`), który dotyka `localStorage`, sprawia, że Chromium gubi zapisy zrobione tuż przed przeładowaniem (także na pustej stronie; bez niego 0 na 96). `przyg()` to sprawdza i powtarza.

## Pytania bez powtórek w jednej partii (3.22.1, 17.12.2026)
- Wprost życzenie Jakuba: pytanie, które padło w danej partii (u dowolnego gracza), nie może w niej paść drugi raz. Lista zadanych jest w stanie gry: `G.p[0].uq` (po 5 znaków na pytanie: kategoria + 4 ostatnie znaki `q.k`), więc wędruje z zapisem gry i online.
  `nextQ(c)` najpierw odrzuca pytania z `uq`, potem wybiera nieznane z historii `HIST`, a gdy historia jest pełna, najdawniej zadane. Do 3.22.0 online każde urządzenie patrzyło tylko na swoją historię, stąd powtórki.
- Test: `synchro/test/pyt.py [stara]`.

## Odstęp 5 partii online między pytaniami (3.22.2, 17.12.2026)
- Wprost życzenie Jakuba: pytanie, które padło w partii online (komukolwiek), wraca do losowania dopiero po `ODST`=5 kolejnych **ukończonych** partiach online; przerwane się nie liczą, ale ich pytania też są odłożone. Potem wraca do puli na równych prawach (online historia `HIST` nie ma znaczenia).
- Kod: `WQO` przy `nextQ` w `index.html`, dane `wronq` = `[{g:gid,t,o:online,f:ukończona,q:kody}]`. Wchodząc do pokoju, gracz wpisuje swoją listę do `rooms/KOD/pl/ID` (pole `pq`), a losowanie omija listy wszystkich grających. Lista synchronizuje się między urządzeniami (dokument `c`, pole `O`).
  Przy pierwszym uruchomieniu odkładane jest 40 ostatnio widzianych pytań z każdej kategorii. Gra na jednym urządzeniu: bez zmian, najpierw pytania niewidziane. Test: `synchro/test/odst.py`; trwałość zapisu bez skryptów testowych: `lt3.py`.
- Testy z przeładowaniem strony rób na `tl.telefon` (adres https), bo na `tl.komputer` (`file://`) skrypt startowy testu gubi zapisy.

## Pionek w spoczynku (3.22.5, 17.12.2026)
- Wprost życzenie Jakuba: pionek, który się nie porusza, ma stać nieruchomo. Usunięte animacje `idle` (unoszenie) i `ring` (pulsowanie obwódki); czyja jest kolej, pokazuje stała, świecąca obwódka `.pw.act::before`. Nie dodawać ruchu pionkom w spoczynku. Test: `synchro/test/stoi.py`.

## Rewanż online, sezony pojedynków, odznaki (3.23.0, 17.12.2026)
- **Rewanż online**: blok „Rewanż online” przy `startOnline()`. Zgoda gracza = pole `rw` (gid zakończonej partii) w `rooms/KOD/pl/ID`; po zgodzie wszystkich nową partię zapisuje organizator (w Claude: pierwszy obecny gracz, `rwProw()`), w tym samym pokoju, z tym samym trybem i czasem.
  `onState()` poznaje nową partię po zmianie `G.p[0].gid` i sprząta (`rwNowa()`). Przyciski to elementy `.rwz` (okno po partii i panel tury), odświeża je `rwOdswiez()`. Przy 3+ graczach organizator ma „Zacznij bez czekania”. Wyjście z pokoju zawsze przez `wyjdz()`, nie samo `location.reload()`.
- Okno po partii: pasek przycisków jest przyklejony do dołu (widoczny bez przewijania); na telefonie czat przenosi się wtedy na górę.
- **Sezony** (`sezon()` w bloku „Pojedynki”, `window.DUEL`): seria do `SERIA`=10 wygranych i puchar miesiąca (remis rozstrzyga procent dobrych odpowiedzi). Liczone wyłącznie z `WD.partie()`, nic nie jest zapisywane osobno.
- **Odznaki** (`window.ODZ`, 31 szt.): też tylko z `WD`, więc działają wstecz i synchronizują się same. Warunki muszą być rosnące (raz zdobyta nie może zniknąć) – żadnych procentów z całej kariery. Nowe ogłasza okno po partii (porównanie z `migawka()` sprzed partii), serie 5/10/20 także od razu dymkiem. Gracze „Gracz 1” itp. bez odznak.
  Wpisy `wrduel` mają od tej wersji także `d` (czas gry) i `pl[].b` (najdłuższa seria w partii).
- Testy: `synchro/test/rem.py dwa|wyj|siec|trzech`, `remcl.py` (gra w Claude, atrapa bazy z powiadomieniami), `sez.py` (sezony i odznaki kontra niezależne liczenie w Pythonie).

## Pionek dokładnie na środku pola (3.23.1, 17.12.2026)
- Wprost życzenie Jakuba: pionek ma zawsze stać symetrycznie na środku pola. Wyśrodkowana jest cała sylwetka (krążek + bok 4 px): `.pb{top:calc(-17px - 2px*var(--k,1))}`, a pionek w spoczynku leży tuż nad planszą (`translateZ(1px)`, obwódka `.5px`), bo przy 5 px perspektywa odsuwała go na zewnątrz.
  Zmieniając grubość boku (`boxShadow` w `board()`) albo `translateZ`, popraw też `top` i puść `synchro/test/srodek.py` (mierzy wszystkie 67 pól przy czterech pochyleniach i na telefonie; norma: do 0,2 px na płasko, poniżej 1 px w pochyleniu).

## „Wyprawa przez Śródziemie” to osobna gra (3.24.0 i Wyprawa 1.0.0, 17.12.2026)
- Wprost życzenie Jakuba: w Wielkim Quizie zostają **tylko stoły** ze Śródziemia (15 motywów, grupa „Władca Pierścieni”). Tryb, mapa i 1000 pytań są w katalogu `wyprawa/`. Nie wstawiać ich z powrotem. Pytania o książki i filmy Tolkiena (autor, reżyser, aktorzy) zostały w zwykłej puli.
- Na górze panelu startowego są trzy takie same przyciski `.mdr.trzy`: Tryb normalny, Tryb szybki, Gra online (dwa pierwsze się zaznaczają, trzeci otwiera `lobby()`). Test: `synchro/test/trzy.py`.
- Źródła Wyprawy (podział od 25.12.2026): `wyprawa/zrodlo.html` (szkielet), `wyglad.css`, `podstawy.js`, `miejsca.js`, `gra.js`, `mapa-dane.js`, `punkty.js`, `mapa-zycie.js`, `mapa.js`, `paczki.js`, `muzyka.json`, `zadania.js`, `pytania.js` (kolejności nie zmieniać, nowe na koniec działu: postęp graczy pamięta numery), `fonty/`, `ikona/` (`zrob.py`). Grafika i dźwięk to te same moduły `grafika/modul.html` i `dzwiek/modul.html`, przycięte do 10 miejsc.
  Zmiany rób w źródłach, nigdy w `wyprawa/gra/index.html`. Po zmianie modułu grafiki albo dźwięku złóż też Wyprawę.
- **Wydanie**: `python3 wyprawa/zbuduj.py X.Y.Z "opis"` → commit + push (aplikacje aktualizują się z `main/wyprawa/gra/version.json`; muzykę biorą z `main/game/audio/`) → artefakt w Claude (slug `9b8af167-a5a5-4fb6-9dbe-8703e4645753`, https://claude.ai/artifact/LD1d4nr3z67KG7AFNKXgq8, zadeklarowane `db`, `user`, `tts`): pliki według `wyprawa/pliki-claude.json`, przy zmianie samej gry wystarczy `index.html`.
- Aplikacje: `wyprawa/aplikacje/android.sh <wynik>` (pakiet `pl.wielkiquiz.wyprawa`, ten sam klucz podpisu, najpierw puszcza `test.sh`) i `wyprawa/aplikacje/windows.sh <roboczy> <wynik>` (Electron, program `Wyprawa`, wymaga `wine64` i `p7zip-full`). Robią kopię `app-android/` i `app/` i podmieniają nazwy, więc poprawki w tamtych katalogach działają dla obu gier.
- Postęp: `wrme` (trwająca wyprawa), `wrmebest`, `wrmeu` (użyte pytania, także między wyprawami: pytania z jednej wyprawy nie wracają w następnej, póki dział się nie wyczerpie), `wrmet` (czas zmiany). W Claude kopia w prywatnej części bazy (`data/users/<id>/wyprawa`). Między urządzeniami: Ustawienia → „Skopiuj postęp” / „Wklej postęp” (tekst `WP1.…`); w Wielkim Quizie wiersz do kopiowania dawnego postępu usunięto w 3.33.0 na życzenie Jakuba.
- Testy: `wyprawa/test/gra.py` (cała wyprawa, porażki, czas, klawiatura), `inne.py` (Claude, telefon, rozmiary ekranów), `foto.py`.
- `sy4.py` używa teraz adresów https, bo na `file://` gubił zapisy przed przeładowaniem (wada testu, ta sama co wyżej).
- Pierwsze aplikacje Wyprawy zbudowane 17.12.2026: Android 1.0, Windows 1.0.0 (do wysłania przez czat w .zip). Instalatora Windows nie da się tu uruchomić (wine bez 32 bitów); sprawdzona jest jego zawartość i sam program (`main.js` pod Electronem na Linuksie, także pobranie nowszej wersji z GitHuba).

## „Zagraj jeszcze raz” w grze jednoosobowej (3.24.1, 17.12.2026)
- Wprost życzenie Jakuba: gdy gra jedna osoba, po wygranej przycisk nazywa się „Zagraj jeszcze raz” (`rmNap()` przy `rematch()`; okno po partii, panel tury i dymek nowej partii). „Rewanż” jest tylko przy 2+ graczach i online. Test: `synchro/test/jeszcze.py`.

## Podpis na ekranie startowym (3.24.2, 17.12.2026)
- Wprost życzenie Jakuba: pod „Trivial Pursuit” ma być „Quiz dla 1–6 graczy”, bez słowa „Wielki”.

## Puchar roku i roczne podsumowanie (3.25.0, 17.12.2026)
- Wprost życzenie Jakuba: w „Pojedynkach” obok serii i pucharu miesiąca jest rok, liczony **dopiero od 1 stycznia 2027** (`ROK0`); gry z 2026 się do niego nie liczą, ale dalej liczą się do serii, miesiąca i ogólnego bilansu.
- `sezon()` zwraca `lata` (wynik, procent dobrych, najdłuższa seria wygranych w roku, wygrane zamknięte miesiące, wyniki 12 miesięcy), kartę rysuje `rokHTML()`. Remis rozstrzyga procent dobrych odpowiedzi, jak w miesiącu. Po Nowym Roku, dopóki nikt nie zagrał, widać podsumowanie minionego roku; od drugiego roku są przyciski lat.
  Po zakończonym roku mistrz trafia do „Historii mistrzów”, a w pucharach pojawia się 👑. Nic nie jest zapisywane osobno.
- `wrduel` trzyma do 4000 pojedynków (było 1500), żeby rok nie został ucięty. Test: `synchro/test/rok.py` (zegar strony ustawiany, wynik porównany z liczeniem w Pythonie).

## Pytania, które same zdradzały odpowiedź (3.25.1, 17.12.2026)
- Wprost życzenie Jakuba: treść pytania nie może podpowiadać odpowiedzi (jak „Przydomek Laskonogi nosił książę” → Władysław Laskonogi, „Stolicą Panamy jest” → Panama). Wymieniono 316 pytań, każde w swoim miejscu, więc nadal jest 13 200.
- Po dodaniu pytań puść `node scripts/zdradza.mjs` (ma wypisać „do poprawy 0”). Uważaj też na gramatykę: odpowiedź nie może być jedyną pasującą liczbą lub rodzajem. Nowe pytanie nie może powtarzać istniejącego innymi słowami.

## Motyw „Fantasy” (3.26.0, 17.12.2026)
- Wybrany przez Jakuba z listy pomysłów: zamek na wzgórzu po prawej, smok na skale po lewej, rzeka i skrzynia ze skarbem (projekt własny, nie z żadnej gry). Grupa „Tematyczne”, klucz `fantasy`, bez stałej daty w „Motywie dnia”.
- Tło z generatora (`grafika/zrodla/fantasy.webp`, Z-Image Turbo, seed 2027). `popraw_fantasy()` w `grafika/maski_reczne.py` robi retusz i przesuwa pomniejszonego smoka do krawędzi, żeby w grze nie zasłaniała go plansza; `fantasy()` robi maskę ruchu.
  Uruchomienie: `python3 grafika/maski_reczne.py fantasy` (bez nazwy: wszystkie obrazy z generatora). Podczas gry widać tylko lewy górny trójkąt i pas x 1080–1283, więc to, co najważniejsze, musi stać tam.
- Dymek z nozdrzy smoka: `DYM` w `modul.html` (`[x,y,wielkość,kolor,krycie]`). Muzyka: `dzwiek/utwory4.py` (kompozycja własna, 56 taktów na 3/4, D-dur: lutnia, flet, rogi, obój, smyczki).
- `grafika/wstaw.py` podmienia blok GRAFIKA 3D na jego miejscu (wcześniej przenosił go na koniec pliku, za „Telefon” i „Synchronizację”).
- Inne propozycje motywów, których Jakub jeszcze nie wybrał: podwodny świat, Warszawa lat 20., skarbiec, andrzejki, 3 Maja, Barbórka w kopalni soli, średniowieczny zamek, Egipt, Rzym, japoński ogród, kajuta pirata, skocznia.

## Jeden przycisk po grze solo i większa plansza (3.26.1, 20.12.2026)
- Wprost życzenie Jakuba: dwa przyciski nie mogą robić tego samego. Po grze jednoosobowej zostaje „Zagraj jeszcze raz” (bez „Nowa gra”), a online nie ma „Nowa gra”, bo robiła to samo co „Menu główne”. „Nowa gra” (`nowaGra()`) jest tylko przy 2+ graczach na jednym urządzeniu, obok „Rewanżu”: prowadzi do wyboru imion. Test: `synchro/test/jeszcze.py`.
- Wprost życzenie Jakuba: „szybki” stoi **pod** tytułem, a plansza jest tak wysoka jak prawa kolumna: rama od górnej krawędzi czarnego paska do dolnej krawędzi paneli. Liczy to `fit()` (od 900 px szerokości): lewa kolumna ma ujemny `margin-top`, tytuł jest `position:absolute` obok planszy i w razie potrzeby łamie się (`.logo.dwa`, `.logo.pion`) albo zmniejsza (`zoom`).
  Gdy okno jest prawie kwadratowe i tytuł nie zmieściłby się obok, zostaje dawny układ z tytułem nad planszą. Nie wstawiać niczego nad planszę. Test: `synchro/test/uklad.py`.

## Reakcje u przeciwnika online (3.26.2, 20.12.2026)
- Jakub pytał, czy na każdym motywie i w każdym trybie są wszystkie reakcje po zdobyciu trójkąta. Są wspólne dla wszystkich motywów (`burst`, `rain`, `flyWedge`, `pulse`, `celebrate`, `tpo`/`tpi`, `.trl`, `.hubw.spin1`, `.stage.finfx`, `podium`). Brakowało ich tylko u **patrzącego w grze online**: widział sam napis i zwykły dźwięk.
- Teraz grający wysyła więcej: `rev` ma `wg` (trójkąt) i `h` (pole z trójkątem), po „Dalej” idzie faza `cel` (świętowanie), teleport to `msg` z `tp`. Patrzący w `spec()` odtwarza: lot trójkąta z przycisku dobrej odpowiedzi, konfetti, powiększenie pionka, fanfarę, świętowanie, teleport (`tpRuch(i,o)`, wspólne z `teleport()`) i błysk finału (`window.finFx`, wydzielone z `finalPick`).
  `specFx(ph)` (klucz w `FXO`) pilnuje, żeby ponownie odesłany ten sam stan nie odpalał efektów drugi raz. Napis u patrzącego: „X zdobywa trójkącik: Kat”, nie „Zdobywasz”. Przyciski odpowiedzi u patrzącego mają `box-sizing:border-box` (wychodziły poza okno).
- Testy: `synchro/test/efekty.py [adres] [motywy]` (wszystkie motywy, tryb normalny i szybki, telefon w trybie lekkim; ok. 25 min) i `synchro/test/efekty_online.py` (telefon ↔ komputer w obie strony; wymaga `net/broker.py` i `net/proxy.py`).
  Liczba konfetti zależy od liczby klatek: przy obciążonym procesorze wygrana potrafi pokazać tylko ~15 cząsteczek, więc testy sprawdzają obecność efektu, a nie jego wielkość.

## „Kto zaczyna?” w grze online (3.27.0, 20.12.2026)
- Wprost życzenie Jakuba: partia online (2+ graczy, także rewanż) zaczyna się od osobnego okna `#rov` (klasy z przedrostkiem `kz`, bo `.rkm`, `.win`, `.st` itp. były już zajęte). Każdy klika „Rzuć kostką” na swoim urządzeniu, zaczyna najwyższy wynik, przy remisie rzucają tylko remisujący (dogrywka), reszta jest przygaszona. Gra lokalna ma nadal swoje `rollOff()` w panelu tury.
- Faza w dokumencie pokoju: `ph.t=="ro"` (zapisują ją `startOnline()` i `rwStart()`, `cur:0`). Rzut gracza idzie do **jego własnego** dokumentu `rooms/KOD/pl/ID` jako `ro={g:gid,r:[pierwszy rzut, dogrywka, …]}` – dzięki temu dwa rzuty w tej samej chwili się nie nadpisują (wspólny dokument pokoju jest zapisywany w całości). Ponowne dołączenie (`enter0`) zachowuje `ro`.
- Każde urządzenie liczy wynik samo (`roWynik`), a wynik pokazuje dopiero po animacji kostki (`ROA`). Partię zaczyna organizator (`rwProw()`): 2,4 s po ogłoszeniu ustawia `G.cur` i woła `turn()`, które zapisuje stan `turn`; u pozostałych `onState()` zamyka okno (`roZamknij()`). `ROM` = własny rzut, zanim wróci z bazy/od organizatora.
- Kostki w oknie mają ściany jak główna kostka (`--v` → ta sama grafika). Nie dawać `opacity` na ścianki (prześwituje przeciwna ściana) – przygasza się cały `.kzd`.
- Testy: `synchro/test/kto.py [p2p|trzech|claude]` (remis i dogrywka, kliknięcie w tej samej chwili, trzech graczy, powrót gościa w trakcie, rewanż, gra w Claude). Pomocnik `tl.start()` (oba `tl.py`) przechodzi losowanie sam (`los=False` wyłącza), `tl.krok()` też klika „Rzuć kostką” w oknie.

## Plansza 3D, nowe tła i przegląd pytań (3.28.0, 21.12.2026)
- **Plansza 3D**: każdy motyw (`retro` od 3.34.0) ma własną planszę wyrenderowaną z góry w Blenderze: rama, faktura, ozdoby w rogach. Na niej leży wspólna warstwa pól (szkliwione kafelki, w ciemnych motywach neonowe) i obrotowe koło.
  Pionki, medaliony kategorii i kostka też są z renderów. Źródła: `grafika/plansza_kit.py` (narzędzia), `plansza_pola.py` (pola: `emalia`, `neon`), `plansza_motywy.py` (57 plansz, słownik `M`), `plansza_dodatki.py` (koło, pionek, medaliony).
  1 jednostka Blendera = 10 px układu 560×560; kadr obejmuje 59 jednostek (margines na ramę), stąd `inset:-2.679%` w `modul.html`. Położenia pól są w `plansza_pola.json` – po zmianie układu pól w `board()` trzeba je wygenerować od nowa i puścić `srodek.py`.
- **Budowanie**: `v/bin/python grafika/plansza_motywy.py -o <plansze> -w 1280 -s 8 [motywy] [--skip]` (ok. 45 s na planszę) → `plansza_pola.py emalia|neon <plik.png> 1640 28` → `python3 grafika/plansze.py <plansze> <emalia.png> <neon.png> <dodatki>`
  (zapisuje `game/plansze/*.webp` i spis `grafika/plansze.json`) → `python3 grafika/wstaw.py --dod <dodatki>`. `plansze.py` usuwa pliki, których nie ma w podanym katalogu, więc podawaj zawsze komplet.
- **`wstaw.py` działa teraz przyrostowo**: bierze dotychczasowe tła z `game/grafika.js`, podmienia tylko podane (`--ren <tła .png> --maski <maski>`), resztę zostawia. Nie trzeba już mieć wszystkich renderów. Kostka, puchar, światła i ogniki leżą w `grafika/wbudowane/`.
- **`game/plansze/*` nie są w `version.json`** (tak samo jak `audio/`): aplikacja pobiera planszę wybranego motywu z raw GitHub i trzyma w IndexedDB `wqgrafika`. Dopóki się nie pobierze (albo bez internetu), widać planszę zapasową 3D z paczki `grafika.js` (od 3.34.0). W artefakcie są pod `plansze/`, więc przy publikacji trzeba wysłać także ten katalog.
  W testach z `file://` ustaw `window.PLBAZA='http://127.0.0.1:8099/plansze/'` (dowolny serwer plików z nagłówkiem CORS wystawiający `game/`).
- Rama 3D jest grubsza niż dawna, dlatego `fit()` liczy jej grubość (`RA`), gdy `body` ma klasę `p3`. Klasy warstw planszy to `p3a`, `p3b`, `p3c` (nie skracać do `.b` – to klasa przycisków gry).
- Okno pytania jest większe na dużych ekranach (`zoom` od 1500, 1800 i 2400 px szerokości).
- **Przebudowane tła** (`grafika/sc_f.py`, nadpisuje sceny o tych samych nazwach): `swieta`, `sylwester`, `karnawal`, `walentynki`, `jesien`, `las`, `puszcza`, `steampunk`, `mordor`, `isengard`. Ogień (`bonfire` w `props.py`, `plomienie` w `sc_f.py`) to wiele cienkich języków, nie bryły.
  `lights.py <motywy>` zapisuje światła wprost do `grafika/wbudowane/lights.json`; migotać mają tylko płomienie, więc lampy i lawę usuń z listy ręcznie.
- **Pytania**: 21.12.2026 przeczytana cała pula. Poprawionych 57 pytań: błędy rzeczowe, nieaktualne fakty, literówki, pytania zdradzające odpowiedź; liczba bez zmian: 13 200.
- Podświetlenie pól na planszy 3D nie ma wypełnienia (kolor kafelka zostaje żywy), a biała ramka ma ciemną obwódkę, żeby była widoczna na jasnych planszach, także na telefonie w trybie lekkim.
- Wyprawa 1.0.1: tylko nowa sceneria Mordoru (moduł grafiki jest wspólny; plansza 3D i medaliony są tam wyłączone przez puste `@@plansze@@` w `zbuduj.py`).
- Do testów online służą teraz `synchro/test/net/broker.py` (wymaga `amqtt`) i `net/proxy.py`; testy oczekują pomocników w `/home/claude/shots` (wystarczy dowiązanie do `synchro/test`).

## Więcej życia w tle (3.29.0, 21.12.2026)
- Wprost życzenie Jakuba: na każdym motywie ma się coś lekko ruszać (np. w Sylwestrze delikatnie wybuchają fajerwerki), ale tak, żeby **nie rozpraszało** w trakcie gry. Trzy warstwy:
  1. **Światło i przepływ** w WebGL: maska `zyc-<motyw>.webp` (640×720 bez strat; góra: R siła, G faza, B rodzaj/16; dół: kierunek ruchu, B>128 = kołysanie). Robi ją `grafika/zycie.py` (funkcja na motyw, `--podglad kat` pokazuje, co zaznaczono). Rodzaje: lampki, ogień, okna, fala, ekrany, żar, zorza, błyski, migot, neon, oczy, lawa, gwiazdy.
     Przygaszanie nie może schodzić poniżej ok. 0,8, bo prześwietlone lampki robią się szare. Tempo przepływu: `PRZEPLYW` w `modul.html`.
  2. **Elementy ruchome** na płótnie `#tfx`: `grafika/zycie.js` (`AKTY` = rodzaje, `AKT` = co jest w którym motywie): fajerwerki, ptaki, motyle, nietoperze, latarnia morska, reflektory, mgła, żaglówki, sanie Mikołaja, kręgi na wodzie, błyski itd. Współrzędne jak w obrazku 1600×900. `miejsce()` wybiera punkty, których nie zasłania plansza ani panele.
  3. **Życie na planszy** (`PLE`, płótno `.p3z` między planszą a polami): lampki w ramie, biegnące żarówki, gwiazdy, żarząca się lawa i neony, obracające się zębatki, cienie liści i chmur. Pola i pionki pozostają nieruchome. Punkty: `grafika/zycie_plansze.py` → `plansze_zycie.json`. Na telefonie w trybie lekkim nie ma tej warstwy.
- Sylwester i steampunk mają drugie tło `noc-<motyw>` bez fajerwerków / bez zębatek i wskazówek (`grafika/warstwy.py`), bo te elementy rysuje gra; zegar w steampunku pokazuje prawdziwą godzinę. Przy wyłączonym ruchu albo bez internetu widać zwykłe tło `tlo-<motyw>`.
  Zębatki: `warstwy.py steampunk` → `zebatki.py <kat>` (arkusz + `wbudowane/maszyna.json`); zębatki na planszach: `zebatki_plansza.py <kat>`.
- Nowe pliki (`zyc-*`, `noc-*`, `zeb-*`, `zeby-*`) leżą w `game/plansze/` i w spisie `plansze.json`: aplikacja pobiera je przy pierwszym użyciu motywu, więc paczka `grafika.js` nie rośnie. Wstawianie: `python3 grafika/wstaw.py --zyc <kat masek> --warstwy <kat warstw>`.
- Przełącznik ten sam co dotąd: Ustawienia → „Ruch w tle” (na telefonie domyślnie wyłączony dla płynności). Wyprawa 1.0.2 dostała te same efekty dla swoich 10 miejsc.

## Wspólny styl Śródziemia (3.30.0, 22.12.2026)
- Wprost życzenie Jakuba: tła w jednej grupie mają mieć **wspólny styl**, przede wszystkim Władca Pierścieni; Shire „źle wyglądało” (plastikowe kopuły, a w grze widać było tylko ucięte drzwi).
- Styl: malarski realizm z generatora Z-Image Turbo (opis zaczyna się od „Cinematic fantasy landscape in painterly realism, storybook matte painting, highly detailed, eye-level wide-angle view.”, seed 2031, 2048×1152). Od 3.42.0 mają go wszystkie 16 miejsc (darmowy dobowy limit konta HF to ok. 8 obrazów).
- `grafika/srodziemie.py <ren> <maski> [miejsca] --podglad`: obraz z `zrodla/` → tło i maska ruchu. Słownik `DST` rozsuwa obraz w poziomie, żeby najważniejsze rzeczy stały w pasach widocznych obok planszy (x 0–150 i 1090–1283). Potem `zycie.py` (współrzędne przez `Q_()`), `lights.json`, `DYM`, `wstaw.py --ren --maski --zyc`, Wyprawa.
- Shire: od 3.48.2 scena 3D (Blender), opis przy wersji 3.48.2. Stare `grafika/shire/zloz.py` (składanka z `zrodla/shire-generator.webp`) już nie jest używane; Jakub nie chciał tych kopuł.

## 6000 nowych pytań (3.31.0, 22.12.2026)
- Wprost życzenie Jakuba: po 1000 nowych pytań w każdej kategorii, sprawdzonych kilka razy. Pula: 19 200 (6 × 3200). Nowe są na końcu tablic `ADDQ` (numery 2200–3199), kolejność starych bez zmian, bo historia pytań (`wrh0`–`wrh5`) i synchronizacja trzymają numery.
- Jak sprawdzane: korekta przy pisaniu; druga kontrola „w ciemno” (odpowiadanie bez klucza na wymieszane warianty i porównanie z kluczem); trzecia – określenia typu „pierwszy, jedyny, rekordzista” i dopowiedzenia w nawiasach; wątpliwe fakty w internecie. Ok. 490 pytań wymieniono, bo pytały o to samo co wcześniejsze.
- **Po dodaniu pytań** puść: `node scripts/zdradza.mjs` (ma być „do poprawy 0”) i `node scripts/powtorki.mjs 1000` (nowe pytania o ten sam fakt co stare, także innymi słowami; to lista do obejrzenia, większość to fałszywe alarmy), potem `synchro/test/trzy.py` (liczba pytań), `pyt.py`, `odst.py`. Liczba pytań jest też w „Zasadach” w `index.html` i w `synchro/test/trzy.py`.
- Uwaga na pytania o rzeczy zmienne (rekordy, aktualni mistrzowie, zasady gry): pytać z datą albo o coś stałego. Złe odpowiedzi nie mogą być innym zapisem dobrej (np. „nad Czechami” i „nad Czechami i Polską”).
- **Bez pytań o dawnych zwycięzców z konkretnego roku** (3.31.1): Jakub zgłosił Złotą Piłkę 2002 jako „zbyt dawne i szczegółowe” (issue #1). Dlatego 73 takie pytania (Złota Piłka, F1, Puchar Europy sprzed lat) wymieniono na lżejsze. Zwycięzców pytać najwyżej z ostatnich kilkunastu lat; w sporcie i wypoczynku dawać też turystykę, hobby, gry i rekreację.
- `odst.py` czasem zgłasza błąd „pytania z innej gry Mikołaja” albo „start: …”, gdy Chromium zgubi zapis `localStorage` na `file://` (sprawdzone 22.12: lista `wronq` jest wtedy pusta już po przeładowaniu). To wada testu, nie gry – powtórz go.

## Gra online dla 2–6 osób i rozmowa głosowa (3.32.0, APK 1.3, 22.12.2026)
- Wprost życzenie Jakuba: online ma się dać grać w 2–6 osób („nie tylko z Mikołajem”), a przy czacie ma być dzwonienie, żeby gracze słyszeli się w trakcie gry.
- **Pokój**: najwyżej 6 osób (`MAXG`, siódma dostaje komunikat), start od 2; zajęty kolor zamienia się na wolny, a powtórzone imię dostaje numer („Kuba 2”), bo statystyki idą po imieniu. W pokoju można jeszcze zmienić kolor (`ciWybierz`).
- **Kto stracił połączenie, nie zatrzymuje reszty** (od 3 graczy, gdy zostaje co najmniej dwoje): organizator trzyma `rooms/KOD/stan/nie` = `{g,brak,out}`. Baner ma u niego przycisk „Graj dalej bez tej osoby”, po 90 s dzieje się to samo z siebie, wyjście z gry pomija od razu; powrót przywraca do kolejki.
  Następnego gracza zawsze licz przez `nastepny(i)`, nigdy `(G.cur+1)%n`. Kto jest połączony, ale nic nie robi 60 s: organizator ma „Pomiń kolejkę” (`afk`). Kategorię finału wybiera następna **obecna** osoba, a po 30 s można ją wylosować (`pickLos`). We dwoje gra czeka jak dotąd.
- **Rozmowa głosowa**: źródło `rozmowa/modul.html`, wstawiane przez `python3 rozmowa/wstaw.py` (`window.GLOS`). Dwie drogi dla każdej pary: WebRTC albo przekaźnik MQTT (Opus 24 kb/s, ramki 60 ms, w ciszy nic nie leci). Start zawsze przez przekaźnik; gdy WebRTC naprawdę odbiera dźwięk, para się przełącza, a po zerwaniu wraca.
  Pakiety są szyfrowane AES-GCM kluczem nowym w każdej rozmowie (wymiana ECDH przez dokumenty pokoju). Opis dokumentów jest na początku modułu.
- Zmierzone u Jakuba 22.12 (16 wiadomości/s): HiveMQ i test.mosquitto.org bez strat, 65–80 ms; EMQX ucina powyżej ok. 10/s, więc dostaje ramki po dwie. Serwery TURN `*.turn.peerjs.com` nie odpowiadały (stąd nieudane WebRTC między Jakubem a Mikołajem).
- Wątek dźwięku (AudioWorklet) ładuje się z adresu `data:`, bo z `file://` (aplikacja na Windows) `blob:` nie działa. W trakcie rozmowy muzyka i otoczenie cichną do 32% (`wqRozmowa` w `dzwiek/modul.html`).
- Windows: nowy instalator niepotrzebny (Electron daje mikrofon sam). Android: potrzebny **APK 1.3** (zgoda na mikrofon, most `WQApp.rozmowa(bool)`); na starszym APK gracz tylko słucha. `foregroundServiceType` dopisuje `app-android/typ_uslugi.py`, bo aapt z API 23 go nie zna. Wyprawa mikrofonu nie prosi.
  W grze w Claude rozmowy nie ma (strona nie ma tam dostępu do internetu), przyciski są ukryte.
- APK 1.3 zbudowany 22.12.2026 nowym kluczem (patrz „Aplikacja na telefon”) i wysłany Jakubowi. Za jego zgodą leży też w `pobierz/WielkiQuiz-1.3.apk` (link do pobrania na telefon, także dla Mikołaja); przy nowym APK podmienić plik i link w `pobierz/README.md`. Wydań (releases) ta sesja tworzyć nie może (403).
- Testy: `synchro/test/glos.py [dwa|rtc|bez|szesc]` (każdy „mówi” innym tonem, test mierzy, co wychodzi z głośnika, i opóźnienie), `synchro/test/szesc.py [pokoj|przerwa|partia]`; oba wymagają `net/broker.py` i `net/proxy.py`.

## Równo 20 000 pytań, ikony na polach głównych (3.33.0, 22.12.2026)
- Wprost życzenie Jakuba: 800 nowych pytań, żeby było równo 20 000: Geografia i Rozrywka po 3334, pozostałe kategorie po 3333 (**kategorie nie muszą być równe**, kod wszędzie bierze `Q[c].length`). Nowe są na końcu tablic `ADDQ`.
- Najszybsza droga do pytań bez powtórek: najpierw wypisać hasła (zwierzęta, postaci, gry…) i sprawdzić, których w puli w ogóle nie ma, a pytania pisać tylko do brakujących. Pisanie „z głowy” dawało ok. 60% powtórek. Potem podobieństwo do starych, `zdradza.mjs`, `powtorki.mjs 134` i odpowiadanie „w ciemno” bez klucza.
- **Ikony na sześciu polach głównych** wchodziły na ramkę kafelka, bo kafelek jest obrócony, a ikona stoi prosto. `ikona_w_polu()` w `grafika/plansza_kit.py` środkuje ją w obróconym kwadracie i w razie potrzeby zmniejsza. Po zmianie: `plansza_pola.py emalia|neon <png> 1640 28`; gdy nie ma pod ręką kompletu 56 plansz, nie puszczać `plansze.py` (usunie brakujące), tylko podmienić dwa pliki `game/plansze/pola-*.webp` i ich wpisy w `grafika/plansze.json`, potem `wstaw.py`.
- W Ustawieniach nie ma już wiersza „Wyprawa przez Śródziemie” (życzenie Jakuba); osobna gra bez zmian.

## Bez rysowanej grafiki (3.34.0, 22.12.2026)
- Wprost życzenie Jakuba: rysowane tła i plansze są „tak kiepskie, że nie ma sensu, żeby jeszcze były w grze”. Usunięte: przełącznik „Grafika”, sceny SVG (`SC`), rysowana plansza (pola w `board()`, `.bdi`, `bdObraz`), stare tła CSS (`#scn`, `#amb`, `#introbg`), rysowane miniatury i faktury `mat-*`. **Nie przywracać, także jako awaryjnych.**
- Zamiast awaryjnej rysowanej planszy: `ZAPAS` w `grafika/wstaw.py` (plansza „wood”, pola `emalia` i `neon`, koło) leży w paczce `grafika.js`. `plansza3()` pokazuje ją, gdy plansza motywu nie przyjdzie w 0,9 s albo nie ma internetu, i podmienia, gdy się pobierze (ponawia też po powrocie sieci). Zanim wczyta się tło, widać ciemny gradient `#tlo`.
- Klasy `tlo` i `p3` na `body` są teraz zawsze włączone (moduł grafiki dodaje je na starcie). `drawScene()` jest już tylko miejscem, pod które moduł podpina zmianę motywu. W SVG `#bd` zostały podświetlenia oraz puste znaczniki `.hubg` (środek błysku finału) i `.hubw` (obrót koła) – używa ich CSS modułu i testy.
- Motyw `retro` dostał własną planszę 3D (`r_pixel`, `piksele` w `plansza_motywy.py`: różowa rama z klocków, serce, moneta, klejnot i gwiazda z błyszczących kostek) i pionek 3D.
- Sprawdzone przez porównanie pikseli starej i nowej wersji na wszystkich motywach (menu, gra, telefon): poza `retro` bez różnic.
- Opis trybu normalnego: „czas wybierasz poniżej” (życzenie Jakuba).
- Wyprawa korzysta z tego samego modułu (`ZAPAS` puste); złożona próbnie i sprawdzona, ale niewydana – wejdzie w 1.0.4 razem z nowymi tłami.
- `kto.py p2p` mniej więcej raz na pięć uruchomień zgłasza „jego rzut (5)”, bo wypada 4 zamiast narzuconej piątki (oba urządzenia pokazują to samo; tak samo w 3.33.0). To wada testu, powtórz go. Wydanie rób dopiero po obejrzeniu wyników testów, nie w jednym poleceniu z nimi.

## Nowe logo i ikony aplikacji (3.34.1, instalator 1.2.0, 22.12.2026)
- Wprost życzenie Jakuba: ładniejsze logo aplikacji na komputerze i telefonie. Koło 3D z sześcioma szkliwionymi trójkątami, złotą obręczą i kremowym środkiem, **bez znaku zapytania w środku** (proponowany, odrzucony).
- Źródło: `grafika/logo.py` (`v/bin/python -W ignore grafika/logo.py <kat> -w 1024 -s 96 kolo`; są też warianty `ikony`, `kolo_tlo`, `ikony_tlo`), gotowy render `grafika/zrodla/logo-kolo.png`. `python3 grafika/ikony.py grafika/zrodla/logo-kolo.png` zapisuje `game/icon.png`, ikony Windows i Androida (adaptive: koło na fioletowym tle `ic_tlo`).
  To samo koło jest w menu i w nagłówku gry (klasa `.logo3` w `index.html`, obrazek wklejony w CSS). Po zmianie `game/icon.png` trzeba zrobić wydanie gry, bo jego suma jest w `version.json`.
- Ikona na pulpicie i w systemie jest w programie, więc zmienia ją dopiero nowy instalator (1.2.0; można zainstalować na stary, statystyki zostają, bo są w danych użytkownika) i nowy APK (1.3). Skróty Windows wskazują teraz `logo.ico` (nowa nazwa omija pamięć podręczną ikon).
- `scripts/build-win.sh` pobiera NSIS z GitHuba, gdy nie ma go w pamięci podręcznej (potrzebne `wine64` i `p7zip-full`), i nie kopiuje `audio/` ani `plansze/`.
- Wyprawa ma własne `ic_tlo.png` w swoim kolorze, więc jej ikona się nie zmienia.

## Panel startowy na środku ekranu (3.34.2, 22.12.2026)
- Wprost życzenie Jakuba: na komputerze panel startowy, imiona, „Gra online” i pokój stoją **dokładnie na środku okna**, a logo z podpisem zostaje u góry. Liczy to `startFit()` (`#startrow` ma `position:relative` i `top`; margines odpada, bo skleja się z marginesem logo). Działa od 901 px szerokości, telefon bez zmian.
- Przeliczenie idzie od razu po zmianie zawartości `#setup` i `#prefs` (przed narysowaniem klatki), żeby panel nie przeskakiwał. Gdy panel jest wyższy niż miejsce pod logo (pokój z czatem na małym laptopie), stoi zaraz pod logo i stronę można przewinąć. Test: `synchro/test/pulpit.py`.

## Prawdziwy rynek w Grabowie i podłogi do samej ściany (3.35.0, 22.12.2026)
- Wprost życzenie Jakuba: motyw „Miasto Grabów nad Prosną” ma **dokładnie odwzorowywać rynek**. Scena zbudowana od nowa: `grafika/sc_g.py` (`s_grabow`, zastępuje tę z `sc_e.py`), w metrach, (0,0) = środek fontanny, według planu z OpenStreetMap (Rynek Władysława Jagiełły) i zdjęć po rewitalizacji z 2022 r. (modernizacjaroku.org.pl, obiekt 5167; ostrzeszow.eska.pl).
  Widok z południowej pierzei na północ. Z lewej zachodnia pierzeja: hotel (kremowy, dwie łukowe loggie, lukarna, łukowy daszek nad drzwiami), różowa kamienica, niski żółty. Na wprost od lewej: kamienica z wykuszem i srebrnym hełmem, dom ze szczytem, biały z czerwonym dachem i trójkątną facjatą, dwa niskie pod pomarańczową dachówką, żółty z bordowym dachem.
  Skwer: pięć prostych ścieżek z szarych płyt z dwoma ciemnymi pasami, biała fontanna ⌀ 8,5 m z kulą, rabata z białego grysu z bukszpanem i wrzosem, pomarańczowobrązowe ławki, młode drzewa z palikami, herb w czarnej ramie, skośne parkingi, biało-czerwone przejście. **Głazów, wielkich klombów i świerka już tam nie ma** (zniknęły przy remoncie) – nie dodawać ich z powrotem.
- Animacja fontanny: `AKTY.basen` w `zycie.js` (krople po łukach z obrzeża i pióropusz); położenie na ekranie wylicza się z kamery, więc po zmianie kamery trzeba przeliczyć też `zycie.py` (`grabow`).
- Wprost uwaga Jakuba: podłoga w motywie świątecznym urywała się po bokach. `table(..., dl=52)` = deski na całą szerokość kadru; w scenach z `cam_table2` zawsze dawać `dl` i tyle desek (`n`), żeby sięgały ściany. Poprawione: `swieta` (też listwa przypodłogowa, kominek i choinka stoją na podłodze), `walentynki`, `karnawal`, `sylwester`, `steampunk`.
- `zycie.py` bierze tło `noc-<motyw>` z `game/plansze/`, jeśli istnieje (bez tego maska Sylwestra łapała fajerwerki).

## Burza od nowa i śnieg za oknem (3.36.0, 22.12.2026)
- Wprost życzenie Jakuba: w motywie świątecznym śnieg za oknem ma **padać** (był nieruchomy), a „Burza” ma mieć **intensywny deszcz, pioruny i grzmoty**. To jedyny motyw, w którym ruch nie jest „delikatny”.
- **Zasada na przyszłość**: nic, co z natury się rusza (śnieg, deszcz, fajerwerki, iskry w powietrzu), nie może być wrenderowane na stałe w tło bez wersji `noc-<motyw>` bez tych elementów i ruchu w grze.
- `swieta`: `noc-swieta` (`warstwy.py <kat> swieta` usuwa obiekt `snieg_za_oknem`), płatki rysuje `AKTY.snieg_w_oknie([szyby])` w `zycie.js`. Za oknem jest teraz wioska o zmierzchu (`widok_zimowy()` w `sc_f.py`). Po zmianie kamery albo okna popraw wielokąty szyb.
- `burza`: katalog `grafika/burza/`. `scena.py` (Blender: morze z modyfikatora Ocean, latarnia z domkiem, żaglowiec, skały; trzy oświetlenia tej samej sceny) → `chmury.c` (chmury liczone marszem promienia, kompiluje je `zloz.py`) → `zloz.py`, który daje cztery obrazy:
  `burza` (nieruchomy, z błyskawicami), `noc-burza` (pod ruch), `blysk-lewy` i `blysk-prawy` (scena rozświetlona piorunem). Potem `wstaw.py --ren --maski --warstwy`, `zycie.py … burza`, `wstaw.py --zyc`. Latarnia stoi tak, żeby w grze mieściła się w pasie między planszą a panelami.
- Ruch: `AKTY.ulewa`, `AKTY.pioruny` (trzy rodzaje: blisko, daleko, rozbłysk w chmurach; miejsce wybierane tak, by nie zasłaniała go plansza; w trakcie pytania rzadziej i słabiej), `AKTY.bryzgi`, na planszy `PLA.krople` i `PLA.odblask`. Rozkołys morza: `FALE` w `modul.html`.
  **Najwyżej dwa błyski w jednym uderzeniu i kilka sekund przerwy** – szybsze migotanie jest groźne przy padaczce światłoczułej, nie zwiększać.
- Grzmot jest zgrany z błyskiem: `DZW.grzmot(x, rodzaj, opóźnienie)`; nagrania i głośność w `GRZMOTY` (`dzwiek/modul.html`). Gdy ruch jest wyłączony (telefon), grzmi samo co 13–28 s. Dźwięki robi `dzwiek/burza.py` (grzmoty policzone z kształtu błyskawicy, ulewa).
- **`dzwiek/dodaj.py`** dokłada lub podmienia pojedyncze dźwięki (`o:ulewa=plik.wav:112`) bez kompletu plików roboczych; bez argumentów tylko wstawia moduł. `pakuj.py` potrzebuje wszystkich plików, których już nie ma.
- `wolny()` w `zycie.js` nie rozpoznawał paneli gry (`.fill>*`), więc część ruchu szła pod panele; poprawione dla wszystkich motywów.
- `burza` nie ma już sceny w `sc_a.py`, więc `run.py` i `lights.py` jej nie znają; światła wpisane ręcznie w `wbudowane/lights.json`.

## Motyw „Nocny pociąg” (3.37.0, 22.12.2026)
- Wybrany przez Jakuba z listy pomysłów; za oknem mają być **przede wszystkim lasy** (wprost życzenie). Klucz `pociag`, grupa „Tematyczne”, bez daty w „Motywie dnia”. Projekt własny w stylu dawnych ekspresów, bez nazw i znaków prawdziwych pociągów.
- Źródła w `grafika/pociag/`: `wagon.py` (Blender: wnętrze z przezroczystymi szybami i osobno odbicie w szybach), `las.py` (pasy lasu w rzucie równoległym, zawijane bez szwu: grzbiet, las, polana z leśniczówką, skarpa i 8 pojedynczych drzew; `swierk()`, `brzoza()`, `sosna()` nadają się też do innych scen),
  `warstwy.json` (prędkości i wysokości pasów), `zloz.py <wagon> <las> <wynik>` → `pociag.png`, `noc-pociag.png` (bez wskazówek zegarka), `kraj-pociag.webp` (arkusz pasów), `okno-pociag.webp` (RGB = odbicie w szybie, A = kształt szyb), `uklad.json`.
  `uklad.json` i `zegarek.json` (z `wagon.py`) kopiuje się do `grafika/wbudowane/` jako `kraj-pociag.json` i `zegarek.json`, potem `wstaw.py --ren --warstwy`, `zycie.py … pociag`, `wstaw.py --zyc`, plansza: `plansze.py --dodaj <png>`.
- Ruch: `AKTY.pociag` w `zycie.js` składa las na osobnym płótnie i przycina do szyb; co 24–50 s mija nas latarnia (ciepłe światło przesuwa się po stole, a `DZW.raz("pociag","przejazd",…)` gra dzwonek z efektem Dopplera). `AKTY.zegarek` pokazuje prawdziwą godzinę.
- Dźwięk: `dzwiek/pociag.py` (stukot kół, gwizd, łyżeczka, przejazd – sama synteza), muzyka własna `dzwiek/utwory5.py` (swing: klarnet, trąbka z tłumikiem, wibrafon, miotełki w rytmie kół).
  Do muzyki trzeba: `apt install fluidsynth`, `pip install mido pyloudnorm librosa soundfile` i SoundFont `MS Basic.sf3` z repozytorium MuseScore (gałąź `main`, `share/sound/`) w `/home/claude/audio/sf/ms.sf3`.
- Arkusz miniatur ma 64 miejsca (zajęte: patrz niżej).

## Motyw „Korytarz pociągu” (3.38.0, 22.12.2026)
- Wprost życzenie Jakuba: drugi pociąg w tym samym stylu, ale korytarz z przedziałami i drzewami za oknem. Klucz `korytarz`, grupa „Tematyczne”; „Nocny pociąg” zostaje osobno. Bez nazw i znaków prawdziwych pociągów.
- `grafika/pociag/korytarz.py` (Blender; po lewej okna, po prawej przedziały, otwarty nr 7) → `las.py <kat> cale podszyt` (całe drzewa i krzaki, 80 i 120 px na metr) → `zloz_korytarz.py <wagon> <drzewa> <wynik>` (obraz, arkusz drzew z ziemią, odbicie w szybach).
  `uklad.json` → `wbudowane/kraj-korytarz.json`, potem `wstaw.py --ren --warstwy`, `zycie.py … korytarz`, `wstaw.py --zyc`; plansza `r_kufer` + `bagaze` (kufer, walizki, klucze): `plansze.py --dodaj`. Niebo i dalekie pasy lasu bierze z arkusza `kraj-pociag`, więc przy jego zmianie sprawdź oba motywy.
- Las jest w prawdziwej perspektywie. Rzut, rozstaw drzew, prędkość i mgła są w `grafika/pociag/korytarz.json`: te same liczby czyta scena nieruchoma i gra (`AKTY.korytarz` w `zycie.js`). Po zmianie kamery w `korytarz.py` popraw `f`, `vx`, `vy`, `okna` w tym pliku.
  Paski dalekiego lasu są ścinane (`pan()`), a ziemia kreślona poziomymi paskami; to najdroższy ruch w grze (ok. 33 ms bez karty graficznej), nie dokładać warstw.
- Latarnia zbliża się z oddali, a gdy nas mija, jasne plamy okien suną po ścianie przedziałów (gradient, nie zagnieżdżone prostokąty, bo robiły pasy).
- Dźwięk: `dzwiek/utwory6.py` (własne tango: bandoneon, skrzypce, fortepian), `dzwiek/korytarz.py` (`deski`, `drzwi`); stukot, gwizd i przejazd wspólne z „Nocnym pociągiem”. `dodaj.py` podmienia dźwięk o tej samej nazwie bez pytania, a nazwa `skrzyp` jest zajęta przez Halloween – przed dodaniem sprawdź, czy nazwa jest wolna.
- Arkusz miniatur ma 64 miejsca (zajęte: patrz niżej).

## Motywy „Jezioro o północy” i „Spadające gwiazdy” (3.39.0, 22.12.2026)
- Wprost życzenie Jakuba: nocna natura – jezioro o północy oraz deszcz spadających gwiazd **na ładnej łące na nizinie, nie w górach**; trzeci z tego zamówienia to „Stary Las” w grupie Władca Pierścieni. Klucze `jezioro`, `meteory`, grupa „Tematyczne”.
- `grafika/noc/`: `niebo.py` (gwiazdy i Droga Mleczna liczone na piksel; `obraz()` do kadru, `swiat()` do odbić i światła), `scena.py` (kamera bez pochylenia, render z przezroczystym tłem i odległością z przebiegu Mist, który nie robi czarnych kropek na trawie), `jezioro.py`, `laka.py`, `zloz.py jezioro|meteory <render> <wynik>`.
  Maski ruchu: ten sam skrypt z `--maska` (`kit.maska` ustawia teraz materiał raz na wspólną siatkę, bo tysiące kopii kwiatów zapychały pamięć). Potem `wstaw.py --ren --maski --warstwy`, `zycie.py`, `wstaw.py --zyc`. Drzewa z bliska: `grafika/drzewa.py` (wspólne z `pociag/las.py`).
- Ruch: `AKTY.meteory` (smugi rozbiegają się z jednego punktu nieba, w trakcie pytania rzadziej; nieruchomy obraz `meteory` ma smugi narysowane, `noc-meteory` nie), `AKTY.plusk` (ryba, kręgi w perspektywie, dźwięk `plusk`). `OGNG` w `modul.html`: jak wysoko latają świetliki w danym motywie.
- Plansze: `r_pomost` + `grzybienie`, `r_laka` + `komety`, `r_korzenie` + `zoledzie` (Stary Las). Muzyka własna `dzwiek/utwory7.py` (`jezioro`, `meteory`, `starylas`), odgłosy `dzwiek/noc.py` (`zaby`, `plusk`, `konar`).
- Arkusz miniatur ma 64 miejsca (zajęte: patrz niżej).

## Motyw „Stacyjka w lesie” (3.40.0, 22.12.2026)
- Wprost życzenie Jakuba: mała stacja w lesie zimą, piękne rozgwieżdżone niebo, które **się rusza**. Mówi, że bardzo lubi motywy nocne, gwiaździste i nostalgiczne (rozgwieżdżone miasto, pustka, las) i pozwala wymyślać kolejne w tym duchu. Klucz `peron` (klucz `stacja` to stacja kosmiczna), grupa „Tematyczne”. Stacja nazywa się „Gwiezdna” (zmyślona), pociąg to projekt własny, bez znaków prawdziwych kolei.
- `grafika/peron/`: `uklad.json` (rzut kamery, biegun nieba, tor, ruch pociągu – te same liczby czytają scena, składanie, gra i dźwięk), `tarcza.py <tarcza>` (niebo jako obracana tarcza wokół Gwiazdy Polarnej), `scena_stacji.py <render> -s 30` (Blender, ok. 3 min), `sklad.py <elementy> -s 40` (parowóz, wagony, koła, wiązary, ramię semafora i mała kolejka na planszę, każde osobno),
  `arkusz.py <elementy> <render> <tarcza> <arkusz>` (→ `kraj-peron.webp` i `uklad.json`, który kopiuje się do `wbudowane/kraj-peron.json`), `zloz.py <render> <tarcza> <wynik> <arkusz>/pociag.png` (→ `peron.png` nieruchomy z pociągiem i gwiazdami, `noc-peron.png` bez nich, `maska-`, `przod-`). Do katalogu `--warstwy` idą też `gwiazdy-peron.webp` (to `tarcza-peron.webp`), `maska-*`, `przod-*`, `kraj-*`.
- Ruch: `AKTY.gwiazdozbior(nazwa, biegun, promień, stopnie/s, gwiazdy, wysokość)` – obracające się i migoczące niebo za drzewami; **nadaje się do następnych gwiaździstych motywów** (wystarczy tarcza, maska nieba i `noc-<motyw>`). `AKTY.peron(PERON)` – semafor, wjazd, postój, odjazd (co 45–100 s), para, światło z okien na śniegu. Zegar na stacji pokazuje prawdziwą godzinę (`AKTY.zegarek`). `AKTY.meteory` ma piąty parametr (ile razy rzadziej).
- Plansza: `r_tory` (tor z szyn na ośnieżonych podkładach dookoła planszy) + `zegary` (zegar dworcowy, skrzydlate koło); po torze jeździ powoli kolejka `PLA.kolejka` (wymiary toru: `TOR` w `plansza_motywy.py`).
- Dźwięk: `dzwiek/utwory8.py` (własny walc: fortepian, skrzypce, wiolonczela, harmonijka), `dzwiek/peron.py` (`przyjazd`, `odjazd`: suwy zgrane z obrotem kół, liczone z `wbudowane/kraj-peron.json`; po zmianie `ruch` w `uklad.json` policz je od nowa).
- `swierk(..., snieg=materiał)` w `drzewa.py` kładzie czapy śniegu na gałęziach.
- Arkusz miniatur: patrz niżej.

## Wyprawa 2.0.0 – gruntowna przebudowa (22.12.2026)
- Wprost życzenie Jakuba: gra była „prostacka”; ma się nią **zachwycać**. W każdym miejscu ma być w tle ładny, **ruszający się** obraz, mapa od nowa i więcej pytań.
- Mapa z 2.0.0 (zmyślony krajobraz) została w 2.2.0 zastąpiona panoramą – patrz sekcja „Wyprawa 2.2.0”.
- **Tła** `emynmuil` i `bagna` liczy `wyprawa/malarz/pejzaz.py` (z `pejzaz.c`), na razie tylko dla Wyprawy; pozycje ogników w `obrazy/bledne.json`. Pliki w `wyprawa/obrazy/` mają pierwszeństwo przed tłami Wielkiego Quizu; reszta teł jest brana z `game/grafika.js`.
- **Kamera** (`KAMERA` w `zrodlo.html`): obraz jest większy niż ekran i przesuwa się z każdym pytaniem; na telefonie w pionie obraz zajmuje górne 66% ekranu. Moduł grafiki zna rozmiar z `window.KADR`.
- We wspólnym module grafiki wszystko dla Wyprawy jest za `window.WYPRAWA` (ruch domyślnie włączony także na telefonie, bez pauzy w trakcie pytania, więcej mgły, ptaków i iskier). Wielki Quiz działa bez zmian; `game/index.html` nie był składany od nowa.
- **Zadania** `wyprawa/zadania.js`: 170 przypisanych do miejsc, rodzaje `w`, `pf`, `kol`, `par`, `kto`, każde z wyjaśnieniem. Numery są w postępie (`S.z`, `wrmeu2`), więc nowe tylko na koniec miejsca. Etap = ok. 60% zadań miejsca (`plan()`), reszta z puli 1000 pytań. Pytać o fakty własnymi słowami, bez cytatów z książek.
- **Pomoce** (`S.po`, najwyżej 3 każdej): dwie odpowiedzi mniej, 15 s więcej, inne pytanie; dochodzą za bezbłędny etap i za każde 5 dobrych z rzędu (`S.se`). Stary zapis gry działa, braki uzupełnia `dopelnij()`.
- Testy: `wyprawa/test/gra.py`, `inne.py`, `ruch.py` (czy obraz żyje na telefonie w trakcie pytania). `WYP.skacz(n)` przenosi do etapu, `WYP.klucz()` podaje dobrą odpowiedź.

## Dwie pustki pod gwiazdami (3.41.0, 22.12.2026)
- Wprost życzenie Jakuba („rusza mnie niebo”): pustka pod gwiazdami w wydaniu pustynnym i zimnym (tundra, tajga). Klucze `wydmy` („Pustka pod gwiazdami”; `pustynia` to osobny, dzienny motyw) i `tundra` („Zimna pustka”), grupa „Tematyczne”.
- `grafika/noc/tarcza.py <uklad.json> <klucz> <tarcze>` – obracana tarcza nieba dla dowolnego motywu (biegun, przebieg i kolory Drogi Mlecznej w JSON); **od tego zaczynać każdy następny gwiaździsty motyw**.
- `grafika/pustka/`: `uklad.json`, `wydmy.py` i `tundra.py` (Blender, ok. 1–2 min przy `-s 26`; zapisują też `rzut-*.json`, tundra dodatkowo maskę lodu `lod.npz`), `zwierz.py` (wielbłąd w dowolnej fazie kroku, renifer; `organ()` zlepia bryły w gładką powierzchnię), `karawana.py <arkusz>` (8 faz kroku × 3 postaci), `zloz.py wydmy|tundra <render> <tarcze> <wynik> [<arkusz>]`,
  `dane.py <render> <tarcze> <arkusz> <złożone>` (→ `wbudowane/kraj-wydmy.json`, `niebo-tundra.json`). Potem `wstaw.py --ren --warstwy` (też `gwiazdy-`, `maska-`, `przod-`, `lod-`), `zycie.py`, `wstaw.py --zyc`.
- Ruch: `AKTY.gwiazdozbior(…, {dod, lod})` – `lod` odbija to samo obracające się niebo w lodzie (kamera bez pochylenia: odbicie = niebo odwrócone względem horyzontu), `dod` rysuje na niebie `AKTY.zorza` (te same wzory liczy nieruchomy obraz w `zloz.py`). `AKTY.karawana` idzie grzbietem wydmy po `droga`, `AKTY.iskry` – iskry nad ogniskiem.
- Plansze: `r_mozaika` + `astrolabia`, `r_brzoza` + `kompasy`. Dźwięk: `dzwiek/utwory9.py` (własne: skala hidżaz; fortepian z wiolonczelą i chórem), `dzwiek/pustka.py` (`dzwonki` karawany, `lod` – śpiew zamarzniętego jeziora).
- Arkusz miniatur ma teraz 8×10 = 80 miejsc (`wstaw.py` i dwa razy `modul.html`), zajęte są 64.
- Uwaga: Jakub prowadzi równolegle drugą rozmowę o Wyprawie, która też zapisuje na `main` – przed zapisem zawsze `git fetch` i `git pull --ff-only`.

## Wyprawa 2.2.0 – jeden długi obraz zamiast mapy (22.12.2026)
- **Nieaktualne od 3.1.0**: zamiast panoramy jest mapa, patrz ostatnia sekcja. Pliki panoramy zostają tylko dla `edycja/`, bo wymaga ich tam `sprawdz.js`.
- Jakub prosił o mapę Śródziemia dokładnie taką jak książkowa. Kopii tej mapy (kształtu i układu, także w innym stylu) **nie robimy**, bo to chronione dzieło; wersja 2.1.0 ze zmyślonym kontynentem i wymyślonymi nazwami („Puszcza Szmaragdowa”) też odpadła – nazwał ją katastrofą (gałąź `wyprawa-2.1.0-wstrzymana`, niewydana).
  Zgodził się na panoramę: **żadnych wymyślonych krain ani nazw**, a prawdziwe położenie jest w słowach.
- `wyprawa/malarz/panorama.py` skleja dziewięć teł gry w obraz 13238×1080 (`obrazy/pan-0…9.webp`, maski ruchu `pan-m*`, `pan-z*`, `panorama.json`): linia szwu tam, gdzie obrazy są najbardziej podobne, mieszanie wielopasmowe, stopniowa zmiana światła, mgła na złączach. `--podglad plik.jpg` pokazuje całość ze szlakiem.
  Ustawienia na górze pliku: `WYC` (wycinki), `ZAK` (zakładki), `NIEBO`, `MGLA`, szlak `SZL` (gwiazdka = etap). Po podmianie któregoś tła trzeba złożyć panoramę od nowa.
- `wyprawa/panorama.js` (`MAPA`): przesuwanie palcem, myszą, kółkiem i strzałkami, pasek miniatur, WebGL z tym samym ruchem co w scenach gry, pogoda tylko nad swoim miejscem (deszcz w Bree, iskry w Morii i Mordorze), światełko wędrujące po szlaku. Muzyka zmienia się po ok. sekundzie zatrzymania przy innym miejscu.
- Położenie miejsc: pole `g` w `MES`, pokazywane w panelu i przy przybyciu. Sprawdzone na stronach Tolkien Gateway i Encyclopedia of Arda; nowe fakty też najpierw sprawdzić.
- Zadań jest 170 (po dwa nowe o geografii w każdym miejscu). `malarz/maska_mordoru.py` wzmacnia ruch dymu i chmur w Mordorze (było ok. 3% obrazu, jest ok. 17%).
- Panel: w pionie na dole i zwinięty, w poziomie po prawej. Test: `wyprawa/test/panorama.py`.

## Stary Las i całe Śródziemie w jednym stylu (3.42.0, 23.12.2026)
- Nowy motyw `starylas` („Stary Las”, grupa „Władca Pierścieni”, stara wierzba nad rzeką i dąb z wydrążonym pniem) oraz nowe tła: Isengard, Helmowy Jar, Mroczna Puszcza, Emyn Muil, Martwe Bagna, Gondor. Wszystkie z tego samego generatora i z tym samym początkiem opisu, więc **cała grupa ma wspólny styl** (życzenie Jakuba).
- `grafika/srodziemie.py`: `czytaj()` robi retusz przed rozsunięciem (`klon()` = wklejenie z dopasowaniem światła, `wiel()` = maska z wielokątów). `isengard_uklad()` przesuwa wieżę ze środka na pas widoczny obok planszy i usuwa dźwigi. Usunięte też: zastygłe krople deszczu (Helmowy Jar), liście w powietrzu (Stary Las), za duży ognik (Bagna).
  Pisząc opis obrazu, od razu prosić o „asymmetrical composition with the main subject at the far right third” – inaczej generator stawia wieżę lub miasto na środku, pod planszą.
- Nowy ruch: `AKTY.slepia` (oczy w ciemności, Mroczna Puszcza), `AKTY.struzki` (mała fontanna, Gondor), dym w Isengardzie (`DYM`), ogniki na Bagnach w nowych miejscach (`wbudowane/bledne.json`, tylko Wielki Quiz; Wyprawa ma własne).
- Dawne sceny tych sześciu miejsc w Blenderze (`sc_*.py`) nie są już używane; nie renderować ich z powrotem.
- Arkusz miniatur: zajęte 65 z 80 miejsc.
- Wyprawy z tej okazji nie wydano (ma własne tła), sprawdzone tylko próbne złożenie. `wyprawa/test/wt.py` ma ścieżkę repozytorium wpisaną na stałe – przy teście na kopii trzeba ją podmienić.

## Przegląd całej gry (3.43.0, 23.12.2026)
- Wprost życzenie Jakuba: przegląd wszystkiego łącznie z pytaniami. Puszczone wszystkie testy, obejrzane wszystkie 65 stołów, okna i telefon.
- **Czcionki** (Baloo 2, Nunito, Lora, Press Start 2P) są wbudowane w `index.html` (blok „CZCIONKI”, `python3 czcionki/wstaw.py`). Wcześniej szły z serwerów Google, więc w Claude i bez internetu gra miała zastępczą czcionkę. Testy też pokazują teraz prawdziwy wygląd.
- **Pytania**: 1267 zmienionych, w tym 260 wymienionych na nowe (powtórki tego samego faktu innymi słowami, oba kierunki tej samej pary, zbyt szczegółowe). Liczba bez zmian: 20 000, kolejność bez zmian. W całości, z odpowiedziami, przeczytane było ok. 3000 najbardziej ryzykownych i 469 zmiennych w czasie; reszta przeszła kontrole automatyczne i pisownię (cała pula była czytana 21.12).
  Zmiana w miejscu: podmiana jednego napisu w `Q`/`ADDQ` (każde pytanie jest w pliku dokładnie raz).
- **Zasady pisania pytań** (czego szukać też w nowych):
  1. dopowiedzenie w nawiasie nie może stać tylko przy dobrej odpowiedzi; dobra odpowiedź nie może być jako jedyna długa;
  2. przyimek („w/we”, „na”, „z/ze”) idzie do odpowiedzi, jeśli końcówka treści pasuje tylko do części z nich;
  3. „Kto napisał…?”, „Kto wygrał…?” zamiast czasownika, którego rodzaj wskazuje kobietę albo mężczyznę;
  4. nie pytać o to samo w dwie strony (symbol ↔ pierwiastek, stolica ↔ państwo), a treść jednego pytania nie może podawać odpowiedzi innego (rok, miasto);
  5. rzeczy zmienne sprawdzić w internecie i pytać z datą.
- **`node scripts/duplikaty.mjs [próg] [nowe.txt]`** – lepsza wyszukiwarka powtórek niż `powtorki.mjs`; nowe pytania najpierw zapisać do pliku i porównać z pulą z progiem 0.55.
- Plansze: `grzyb()` / `grzyby()` w `plansza_motywy.py` – grzyby leżą bokiem do patrzącego, kapeluszem do góry planszy (poprzednie, widziane od góry, wyglądały jak żółwie): las, Mroczna Puszcza, Martwe Bagna, Stary Las. **Ozdoby w rogach mają się dać rozpoznać z góry** – sprawdzać na zrzucie z gry.
  Stal na „Stacji orbitalnej” bez pomarańczowych smug, dynie na Halloween bez różowej. Bałwany w „Zimie” i „Zimie w górach” stoją w pasie między planszą a panelami (wystawała sama ręka).
- `odst.py` czasem zgłasza błąd, który jest wadą testu (gubienie `localStorage` na `file://`), a `rem.py dwa` sam klika „Rewanż” za wcześnie (raz na kilka uruchomień) – powtórzyć. Losowanie w `kto.py` jest już odporne (kostka podstawiana dopiero w chwili kliknięcia).
- Panel startowy, gdy jest odrobinę za wysoki, żeby stać na środku (4 graczy na małym laptopie), sam się lekko zmniejsza (`startFit()`, najmniej do 75%).

## Motyw „Stary Las nocą” (3.44.0–3.44.3, 23.12.2026)
- Wprost życzenie Jakuba: „ruszające się drzewa, gwiazdy błyszczące słabiej i mocniej, las ma żyć”, a po wersji 3.44.0: „ten las się za mocno rusza i musi mieć liście, musi być stary, gęsty, ale jednak zielony”.
  Potem (3.44.2): „trochę ciemniej, dość mroczny las”. Robi to `mrok()` i `MROK` w `scena.py`: ciemne głębie i brzegi, smugi księżyca pod prześwitami i na drzewach widocznych obok planszy (bez nich boki w grze były prawie czarne).
  Potem (3.44.3): „trochę zagęść ten las, on był jednak dość gęsty i mroczny”. Robi to `zagesc()` i spis `DRZEWA` w `scena.py`: 21 dodatkowych pni i kęp paproci w kilku planach mgły. Bliżej stoją dąb i wierzba z tego samego obrazu (`D`, `W`), daleko pnie z obrazu Mrocznej Puszczy (`pnie.py`; z bliska wyglądają na zbyt gładkie). Prześwity są mniejsze, ale u góry w pasie obok planszy zostaje okienko z gwiazdami.
  Dlatego od 3.44.1 **nie ma chodzących, prawie gołych drzew**: jest cały gęsty, ulistniony las w zieleni, a ruch jest ledwo zauważalny (najwyżej ok. 2 px na sekundę). Nie zwiększać go z powrotem. Klucz `starylasnoc`, grupa „Władca Pierścieni”; dzienny `starylas` zostaje osobno, to to samo miejsce.
- `grafika/las.js` (`zywyLas(motyw, dane, opcje)`, scena w `starylasNoc()`): osobne płótno WebGL `.las` nad niebem w `#tlo`: migoczące gwiazdy, a na nich cały obraz lasu z prześwitami, rozpięty na siatce z kośćmi. Pnie i konary uginają się o stopień–dwa (`poza`), dalsze drzewa raz na minutę–dwie przesuwają się o kilka pikseli (`krok`),
  witki wierzby falują, liście lekko drżą (shader), na wierzchu 34 ulistnione gałęzie, w dziupli mruga sowa. **Nadaje się do kolejnych motywów**: wystarczy arkusz i dane. `wstaw.py` i `wyprawa/zbuduj.py` wstawiają go w miejsce `@@las@@` / `@@lasdane@@` (w Wyprawie puste dane). Ok. 0,8 ms na klatkę.
- `grafika/starylasnoc/` (`zrob.sh <katalog>` składa całość; limit generatora był wyczerpany, więc noc powstała z obrazu dziennego): `gleb.py` (głębia z MiDaS; wejście dzielone tylko przez 255), `wytnij.py`, `swiatlo.py` (`zielona_noc()` = przemalowanie dowolnego obrazu na światło księżyca z zachowaną zielenią, **przyda się do innych nocnych wersji**),
  `alfy.npz` z `wytnij.py`: `dab`, `wie` (cała wierzba), `w` (sam pień wierzby), `zas` (same witki) – nie pomylić, do 3.44.2 witki miały maskę pnia i nie falowały.
  `lisc.py` (liście z obrazu Lórien, złoto zamienione na zieleń – gotowe, malowane korony do innych scen), `scena.py` (prześwity o brzegach w kształcie liści, spis gałęzi `GALEZIE`, grzybki), `atlas.py` (arkusz `kraj-starylasnoc`, kości `KOSCI`, dane `wbudowane/las-starylasnoc.json`), `tlo.py`, `sowa.py`, `maski.py`.
- Gdy ruchu nie ma (wyłączony, brak WebGL, za wolno, utrata karty graficznej), widać `tlo-starylasnoc` = zrzut z samego silnika. Tło pod ruch (`noc-starylasnoc`) to niebo i dno lasu. Po zmianie obrazu zrób nowy zrzut (1600×900 bez interfejsu) i `wstaw.py --ren`.
- Plansza: `r_korzenie(noc=True)` + `sowy()` i świecące grzyby, od 3.44.1 ciemnozielona, z zielonym mchem. Dźwięk: `dzwiek/utwory10.py` (własny nokturn, do zastąpienia w turze ElevenLabs), `dzwiek/las_noca.py` (`chod` – ciężki krok, bardzo cicho i rzadko, gdy przesunie się któreś z dalszych drzew).
- Test: `synchro/test/las.py` (las zielony, ruch jest, ale mały i powolny; zmiana stołów, brak WebGL, za wolny komputer, telefon). Podgląd stanu w testach: `window.LASTEST=1` → `window.LASY`.
- Arkusz miniatur: zajęte 66 z 80 miejsc.

## Muzyka w tle na komputerze (3.45.0 i 3.45.1, 25.12.2026)
- Wprost życzenie Jakuba: gdy gra jest w tle (inne okno na pełnym ekranie, zminimalizowana), muzyka ma na komputerze lecieć dalej. Windows oznacza zasłonięte okno jako ukryte (`document.hidden`), a `wqUkryta()` uciszało wtedy muzykę wszędzie poza aplikacją na telefonie. Teraz także komputer (`wqPC`) gra w tle.
- Przełącznik „gra dalej, gdy korzystasz z innego okna” w Ustawieniach pod „Muzyką w tle” (`tloPrzelacznik()`, `wrmtlo`, domyślnie włączony; na telefonie ten sam przełącznik z innym opisem). Przeglądarka na telefonie bez zmian: w tle cicho.
- Grafika w tle nadal stoi (oszczędza procesor). Zapasowa muzyka grana na żywo planuje w tle nuty 2,2 s naprzód, bo zegar ukrytej strony tyka raz na sekundę.
- Test: `xvfb-run -a app/node_modules/electron/dist/electron --no-sandbox synchro/test/tlo_komputer.js` – chowa prawdziwe okno i mierzy dźwięk; `DLUGO=430` sprawdza kilka minut bez przerwy.
- **Zamknięcie = cisza** (3.45.1, wprost życzenie Jakuba: „jak zamknę okno całkowicie, to niech się wyłącza”; grało dalej po zamknięciu Claude). Program Claude po krzyżyku chowa okno przy zegarze i działa dalej, a strona widzi to tak samo jak zasłonięcie (`document.hidden`). Nie da się tego odróżnić, więc w programie Claude (`wqSchowek`) muzyka w tle jest **domyślnie wyłączona**; przełącznik pozwala ją włączyć. W programie Wielki Quiz i w przeglądarce domyślnie włączona, a zamknięcie kończy wszystko.
  Zamknięty panel z grą obok czatu wykrywa `wqZamkniety` (IntersectionObserver i brak klatek przez 2,6 s). `uciszWszystko()` w `dzwiek/modul.html` ucisza też długie pojedyncze odgłosy (przejazd pociągu, grzmot).
  Test: `xvfb-run -a app/node_modules/electron/dist/electron --no-sandbox synchro/test/zamkniecie.js`.
- Wyprawa ma własne `wqUkryta` w `wyprawa/podstawy.js` i na komputerze nadal cichnie w tle.

## Cała muzyka z ElevenLabs (plan, 22.12.2026)
- Wprost życzenie Jakuba: muzyka **wszystkich** motywów ma być z ElevenLabs. Darmowy limit odnawia się 25. dnia ok. 20:31; na jedno odnowienie starcza ok. 18 utworów po 40 s, a brakuje 52, więc są trzy tury (25.12, 25.01, 25.02). Kolejność, gotowe opisy i sposób pracy: `dzwiek/PLAN_ELEVENLABS.md`.
- Do nowych motywów można tymczasowo dać muzykę własną; w następnej turze zastąpić ją utworem z ElevenLabs. Kredytów nie zużywać na nic innego i nie przekraczać limitu bez zgody Jakuba (konto „payg”).

## Wyprawa na komputer, którą mogą zmieniać inne AI (25.12.2026)
- Wprost życzenie Jakuba: gra zainstalowana na komputerze i taka, żeby mogły ją zmieniać także inne AI. Leży w `Pulpit/Gry AI/Wyprawa przez Śródziemie/` (tam trzyma też Pokera): `gra/` (zwykłe pliki, bez składania; F5 pokazuje zmianę), `program/` (Electron 45.7.0), `kopie/`, `AGENTS.md`, `sprawdz.cmd`, skrót obok folderu i na pulpicie.
- `python3 wyprawa/zbuduj.py` tworzy teraz także `wyprawa/edycja/` (te same źródła w osobnych plikach, silnik rozłożony Prettierem, `version.json` z sumami; dźwięki bierze z `game/audio/`). Wymaga `npx`. Instrukcja dla innych AI: `wyprawa/edycja/AGENTS.md` (pisana ręcznie; przy zmianie budowy gry poprawić).
- Program: `wyprawa/aplikacje/komputer/` (`main.js`, `sprawdz.js`). Protokół `gra://`, więc gra działa jak w Claude (`APKA` fałsz, pliki z `grafika/` i `audio/`). Kopia po każdym udanym uruchomieniu zmienionej gry, naprawa po zepsuciu, `--sprawdz` przechodzi grę bez okna.
  Nowe wersje bierze z `main/wyprawa/edycja/version.json`: sam, gdy pliki nie były zmieniane; po zmianach najpierw pyta. **Przy każdym wydaniu Wyprawy zapisuj w repozytorium także `wyprawa/edycja/`**, inaczej komputer jej nie dostanie. Zmiany w samym programie nie aktualizują się same.
- Przeniesienie zmian innych AI na telefon i do Claude: poprosić o dostęp do folderu, porównać `gra/*.js` i `gra/wyglad.css` ze źródłami o tych samych nazwach w `wyprawa/`, przejrzeć, wpisać, przetestować i wydać. Zmiany w `gra/silnik/` przenosi się ręcznie do modułów wspólnych.
- Podział źródeł nie zmienił działania gry (testy 86/86), więc wydana wersja została 2.2.0; `wyprawa/gra/` złoży się z nowych źródeł przy następnym wydaniu.
- Składanie programu na Windows bez wine: paczka `electron-v45.7.0-win32-x64.zip` bez `default_app.asar`, ikona i opis przez `resedit` (npm), pliki z `aplikacje/komputer/` do `program/resources/app/`, `version.json` jako `program/wersja.json`.
- Test: `NODE_PATH=$(npm root -g) xvfb-run node wyprawa/test/program.js <electron> <katalog roboczy>` (22 sprawdzenia).

## Wersje 3.46.0–3.48.0 (25.12.2026, robione na komputerze Jakuba bez tego repozytorium)
- **Każde wydanie musi trafić do `game/` w repozytorium ORAZ do artefaktu.** 3.46.0 i 3.47.0 były tylko w Claude, więc aplikacje zostały na 3.45.1.
- **Zmiany zrobiono wprost w `game/index.html`, a nie w `grafika/modul.html` i `dzwiek/modul.html`.** Przed następnym składaniem modułów przenieś je do źródeł, inaczej `wstaw.py` je cofnie.
- Start gry (życzenie Jakuba): każde uruchomienie zaczyna od motywu dnia. Stół wybrany ręcznie trzyma się do zamknięcia gry (`sessionStorage wrtbl`, tylko przy `location.reload`) i nie jest synchronizowany między urządzeniami (`USTA` bez `wrtbl`).
- Paczka teł dla aplikacji jest w dwóch plikach: `grafika.js` (`window.WQG`, klucz `_2` = nazwa drugiej części) i `grafika2.js`. `paczka()` wczytuje drugą część tylko, gdy jest `_2`, więc jeden duży `grafika.js` też zadziała. `scripts/release.py` sam dopisuje `grafika2.js` do `version.json`.
- Sówka Pytek: arkusze klatek `plansze/pytek-*.webp` przez `PL`/`plik3` (`window.WQPLIK`), nie z `grafika/`, bo tego katalogu aplikacje nie mają.
- Nowe tła, ruch i maski `zyc-*`: pustynia, plaza, gory, mars, zorza, nocne, mikolajki, jarmark, zima, kosmos (tła także kupala, wielkanoc) oraz plansza niepodleglosc.
- Muzyka: `MUZ2` = drugi utwór motywu, grany na zmianę z pierwszym (swieta, jarmark, mikolajki, sylwester: znana melodia zostaje). Nowe z ElevenLabs: gory, jarmark, jezioro, korytarz, meteory, mikolajki, peron, pociag, swieta, sylwester, tundra, wydmy, zima, zorza.

## Wersja 3.48.1 (26.12.2026, tak samo robiona wprost w `game/index.html`)
- **Okna zamyka znaczek X w prawym górnym rogu** (życzenie Jakuba: bez przewijania w dół). Wspólna funkcja `xZ(id)` i klasy `.xzw`/`.xzm` (przyklejony, widać go też po przewinięciu). Przycisków „Zamknij” na dole już nie dodawać. Nowe okno: `${xZ("id")}` jako pierwszy element w `.pc` albo `.hc`; `svModal` robi to sam.
- Sówka Pytek po kliknięciu mówi ciekawostki wiedzowe (`CIEK`, same pewne fakty, do 112 znaków), a co czwarte kliknięcie podpowiedź o grze (`TX.menu`). Ostatnie 60 ciekawostek się nie powtarza (`localStorage wrciek`). Przy pytaniu pomija te, które zawierają którąś z odpowiedzi, a dymek nie wchodzi na kartę.
- Shader tła: rodzaj światła z maski `zyc-*` czytany jest z najbliższego punktu (`N`), a nie uśredniany. Uśrednianie numerów rodzajów robiło obrysy wokół świateł (np. koło w kominku w `swieta`) w 25 motywach. Ogień (1) i jego poświata (8) migoczą tym samym rytmem. Przy przenoszeniu do `grafika/modul.html` zachować.
- `swieta`: widok za oknem to scena 3D `grafika/swieta/wioska.py` (Blender) wstawiona w szyby przez `wioska_zloz.py`; maska ognia w kształcie płomieni z `ogien_kominek.py`. Ścieżki w tych plikach są z katalogu roboczego z komputera Jakuba. Życzenie Jakuba: domki i drzewa naturalne, nie schematyczne.
- Muzyka `nocne` z ElevenLabs.

## Wersja 3.48.2 (26.12.2026)
- **Shire narysowane od nowa** (Jakub dwa razy pisał, że stare mu się nie podoba). Zasady, których trzymać się przy zmianach: norki wkopane w długie zbocze (nie osobne kopuły), okrągłe drzwi w drewnianych ramach z kamiennym łukiem, trawa zwisająca z dachu, lawenda, malwy i maki, polna droga z trawą między koleinami, na wzgórzu daleka wioska i stare drzewo.
- Źródło: `grafika/shire/scena.py` (Blender: `blender -b --factory-startup -P scena.py -- <skala> <próbki> maski`), wspólne klocki `lib.py`, niebo i kolory `shire_niebo.py` (da się puścić osobno na gotowym renderze), potem `malarsko.py` (filtr Kuwahary w samym numpy, daje malarski wygląd wspólny dla Śródziemia). Ścieżki są z katalogu roboczego na komputerze Jakuba.
- Zielone drzwi stoją w wolnym pasie po lewej (x 0–140), czerwone po prawej (x 1130–1300), więc widać je także obok planszy. Przy zmianie kadru policz od nowa `DYM.shire` (kominy) i maskę `zyc-shire` (okna).
- Tło i maska ruchu są w `grafika2.js` (`tlo-shire`, `ruch-shire`). Gra „Wyprawa” ma nadal stary obraz Shire.

## Wersja 3.48.3 (26.12.2026)
- Życzenia Jakuba: **Stary Las nawet za dnia trochę ciemniejszy**, **Bree ciemniejsze, brudniejsze, bez chodnika i ciaśniejsze**, **Hełmowy Jar wciśnięty między góry**. Nie rozjaśniać lasu z powrotem, nie dawać w Bree bruku ani szerokiej ulicy, nie stawiać twierdzy na otwartym wzgórzu.
- Źródła w `grafika/bree-jar/` (uruchamiać razem z `lib.py` i `malarsko.py` z `grafika/shire/`; ścieżki są z katalogu roboczego na komputerze Jakuba). Generator obrazów miał wyczerpany limit, dlatego powstało to w Blenderze.
- Bree: `bree.py` (krzywe domy z wysuniętym piętrem, błoto z koleinami, ganek nad uliczką) → `bree_niebo.py` → `bree_kolor.py` (malowanie, kolory, `bree_uklad.json` = latarnie i dym) → `bree_ruch.py` (łagodna krawędź chmur). Latarnie i szyld z kuflem stoją tak, żeby było je widać obok planszy (x ok. 70 i 1100–1240). Deszcz i dym rysuje gra, w obrazie ich nie ma.
- Hełmowy Jar: twierdza to dawny obraz (`helmowy_baza.webp`), a skały wąwozu są z `helmowy.py` (dwie warstwy: za twierdzą i przed nią). Składa je `helmowy_zloz.py` (maski baszty, muru i tarasu wpisane jako wielokąty, więc działają tylko z tym obrazem). Płomienie, okna i odbicia zostały na miejscu, dlatego `zyc-helmowy` i światła są bez zmian; nowa jest `ruch-helmowy` (chmury tylko w prześwicie).
- Stary Las: `starylas_mrok.py` przyciemnia dawny obraz (siła 0,85). `starylasnoc` bez zmian.
- Tła i maski ruchu są w `grafika2.js`. Gra „Wyprawa” ma nadal dawne obrazy tych miejsc.

## Wyprawa 3.1.0 – żywa mapa i nowa muzyka (26.12.2026, robiona na komputerze Jakuba)
- Wprost życzenie Jakuba: mapa zamiast panoramy, „piękna, potężna”, jak najdokładniejsza, z budowlami z Blendera i ruchem (orły, oddziały, ludziki), bez wymyślonych okrągłych wysepek, Minas Tirith odsunięta od Anduiny. Muzyka mniej „infantylna”, bardziej „śródziemiowa”.
- **Mapa jest własnym rysunkiem**, a nie kopią mapy z książki: położenie i kierunki sprawdzone w źródłach (Tolkien Gateway, Encyclopedia of Arda), linie brzegów, gór i rzek własne. Zasada z 2.2.0 obowiązuje dalej: żadnych wymyślonych krain, wysp ani nazw. Na morzu są tylko Tolfalas i Himling. Świadome przesady: budowle dużo większe niż w skali, Minas Tirith trochę dalej od rzeki.
- Kod: `mapa.js` (`MAPA`: przesuwanie, przybliżanie, wędrówka drużyny, woda, chmury, lawa, spis miejsc, podziałka), `mapa-zycie.js` (`ZYCIE`: oddziały, statki, orły, nazgûle, wici, noc; 39 podpisów postaci), `punkty.js` (`MEP`, `MEO`), `mapa-dane.js` (`MAPA_DANE`, liczone razem z obrazami, nie zmieniać osobno).
- Obrazy (144 pliki) leżą w `obrazy/mapa-kafle.zip` i `obrazy/mapa-postacie.zip`; `zbuduj.py` sam je rozpakowuje. Aplikacja na telefon bierze je z paczek `gra/mapa-1.js`…`mapa-6.js` (`paczki.js`, wczytywane dopiero, gdy są potrzebne), a Claude z `grafika/mapa/` i `grafika/zycie/`. Skrypty do Blendera: `malarz/mapa-3.1-skrypty.zip` (`uklad.py` → `kraina.py` → `pelna.ps1` → `dane.py` → `eksport3.py`).
- Muzyka: `muzyka.json` zastępuje w Wyprawie `MUZ` z Wielkiego Quizu (pliki w `game/audio/` pod nazwą ze skrótem sha256). Wielki Quiz gra dalej swoje utwory. Shire, Bree, Rivendell, Emyn Muil, Ithilien: ACE-Step 1.5 (MIT); reszta to własne kompozycje na próbkach VSCO 2 CE (CC0). Utwory mają do 2,5 minuty, więc na telefonie `dzwiek/modul.html` trzyma w pamięci tylko bieżący (za `window.WYPRAWA`).
- `zbuduj.py` szuka tabel dźwięku po nazwie i zna paczkę teł w dwóch plikach (od 3.48.0 stary sposób się psuł). Bez `npx` można podać gotowy rozłożony silnik przez `WYP_SILNIK`.
- **`edycja/` zostało na 2.2.0**: wydanie szło przez stronę GitHuba po jednym pliku, a komputer Jakuba ma już 3.1.0. Przy następnym wydaniu przez git zapisz całe `edycja/`, które zrobi `zbuduj.py`. `edycja/AGENTS.md` opisuje już 3.1.
- Sprawdzone: przejście etapów i finału w układzie aplikacji (Edge w tle z atrapą `WQApp`, 390×844 i 844×390), układ plików z Claude, `sprawdz.cmd` na komputerze. Nie sprawdzano na prawdziwym telefonie. `test/panorama.py` dotyczy dawnej panoramy.

## Wyprawa 3.2.0 – jedenaście etapów, zapis gry, płynna mapa (26.12.2026, robiona na komputerze Jakuba)
- Życzenia Jakuba: zapis gry, Komarowe Bagna i Las Chetwood za Bree, dodatkowa rozgrywka w Starym Lesie i na Amon Sûl przed Rivendell, koniec zacinania przy przesuwaniu, Kurhany obok Starego Lasu, a nie w nim.
- Etapy: `shire starylas bree wichrowy rivendell moria lorien emynmuil bagna ithilien mordor`. Zapis ma `v:2`; `nowszy()` w `gra.js` przerabia postęp z dziewięciu etapów, a dwa nowe daje jako „do nadrobienia” (przegrana nie zabiera serca). Trwający etap (`S.r`) wraca po ponownym otwarciu do tego samego pytania. Zapisy gracza: `localStorage` `wrzap`, najwyżej 6, plus automatyczny sprzed ostatniego wczytania; w chmurze pole `p`.
- Kod nowych miejsc, który ma tylko Wyprawa: `odglosy.json` (odgłosy, sceny, kroki), `ozywienie.json` (mgły, liście, ogień, chmury). `zbuduj.py` wstawia je do kopii wspólnych modułów. **Nie dopisuj ich do `grafika/modul.html` ani `grafika/zycie.js`**: Wielki Quiz ma własny motyw `starylas` i zmieniłby mu się wygląd.
- `zbuduj.py` usuwa z grafiki reguły `.cf[style*="--v"]` (kostki): przez nie każde przesunięcie mapy przeliczało style wszystkich znaczników. Zasady płynności są w `edycja/AGENTS.md`.
- Pomiar na komputerze Jakuba (Iris Xe, na przemian ze starą wersją): średnio 44 → 67 klatek/s, przy komputerze zajętym innymi programami 32 → 46. Układ telefonu z procesorem zwolnionym czterokrotnie (jeden pomiar): przesuwanie przy Bree 19 → 76, w Gondorze 10 → 19. Przybliżanie palcami na bardzo wolnym telefonie nadal ma poniżej 30 klatek/s.
- Tła Shire i Bree w Wyprawie są starsze niż w Wielkim Quizie 3.48.2–3.48.3: `zbuduj.py` bierze tła z paczki Wielkiego Quizu, więc przy następnym składaniu wejdą nowe. Wtedy sprawdź, czy pasują do nich dymy, światła i miniatury (`medaliony.webp`). Stary Las i Amon Sûl mają własne obrazy w `obrazy/`.
- `aplikacje/komputer/sprawdz.js` (i ten sam plik w programie na komputerze) zna liczbę etapów na sztywno: od 3.5.0 jest to 14 (zgoda Jakuba). Przy nowym etapie trzeba ją zmienić w obu miejscach.

## Program na komputer 1.2.1 – koniec cofania wersji (26.12.2026)
- Zgłoszenie Jakuba: po aktualizacji do 3.48.3 program pokazał grę 3.34.1. Przyczyna w `app/main.js` 1.2.0: po 8 s czekania ruszała stara gra, a kończące się w tle pobieranie kasowało jej folder `game` w trakcie działania. Podmiana się nie udawała i następny start miał tylko wersję wbudowaną. Trzeci start był już dobry.
- Od 1.2.1: każda wersja ma folder `gra-X.Y.Z` w danych programu (jak na Androidzie), `version.json` zapisywany na końcu, działająca gra nie jest ruszana, zostają dwie najnowsze wersje, sprzątanie tylko przy starcie. Pobierane są tylko zmienione pliki. Na sprawdzenie wersji program czeka 8 s, na pobranie 25 s; potem rusza obecna gra, a nowa czeka na następny start. Foldery `game` i `game.tmp` po 1.2.0 są nadal odczytywane.
- Nie wracać do jednego folderu podmienianego w trakcie działania. Każdą zmianę w aktualizacji sprawdzać z **włączoną grą i wolnym pobieraniem** (ponad 8 s) oraz przy **drugim starcie**; sama próba pobrania tego błędu nie wykrywa.
- U Jakuba poprawka jest zainstalowana przez podmianę `resources/app.asar` (program 1.2.1 z grą 3.48.3). Instalator 1.2.1 powstał 26.12.2026 i ma go Jakub (złożony na Windows bez wine: pliki zainstalowanego programu, nowy `app.asar` i NSIS); w repozytorium go nie ma. Stary instalator 1.2.0 nadal zawiera błąd.

## Wyprawa 3.4.0 – Parth Galen, różne rzeki, więcej miejsc (28.12.2026, robiona na komputerze Jakuba)
- Wydanie obejmuje też 3.3.0, które było tylko na komputerze Jakuba: chata Toma Bombadila i Pagórek z Bag End na mapie, Góry Białe kończące się przed Andrastem (da się je obejść), „Entowa Rzeka”, poprawiona polszczyzna pytań, trudniejsze prawda/fałsz, nocą wojska przy ogniskach i łodzie na kotwicy.
- Życzenia Jakuba do 3.4: rzeki mają się od siebie różnić, chata Toma i Kurhany mają łączyć się ze Starym Lasem, w Emyn Muil nie może stać cała Drużyna, więc doszedł etap Parth Galen.
- Etapy: `shire starylas bree wichrowy rivendell moria lorien parthgalen emynmuil bagna ithilien mordor`. Zapis ma `v:3`; `nowszy()` przerabia `v:1` (9 etapów) i `v:2` (11), Parth Galen wraca jako „do nadrobienia”. Szesnaście zadań o całej Drużynie przeszło z `emynmuil` na początek `parthgalen`, na ich numerach stoją nowe; użyte zadania rozdziela `podziel()`.
- Skład na mapie (`KTO`, `GDZ`, `ktoIdzie` w `mapa.js`): ósemka ostatni raz na Parth Galen, przez jezioro i w Emyn Muil tylko Frodo i Sam (`lodz4`), od Bagien z Gollumem. `lodz` w `mapa-dane.js` ma cztery liczby.
- Rzeki: każda ma w `rzeki.py` własną szerokość, zakola, barwę, żwir i bystrza. Nie mogą być brązowe, bo z bliska wyglądają jak drogi. Po zmianie ich biegu uruchom `konce.py` i `spojne.py`: wykrywają rzeki urwane przed ujściem. Po małej poprawce `wklej.py` i `ktore.py` pozwalają przeliczyć tylko kilka kawałków. Skrypty: `malarz/mapa-3.1-skrypty.zip` (nazwa została, zawartość jest z 3.4).
- Nowe miejsce w silniku: dopiski w `ozywienie.json` (`modul`, `zycie`) i `odglosy.json` (`sceny`, `kroki`), klucz w `K` w `zbuduj.py`. Miniatur etapów jest 13, liczbę zna też `.pasek i` w `wyglad.css`.
- Złożone na paczce teł Wielkiego Quizu sprzed 3.48.2, żeby Shire i Bree wyglądały tak jak na komputerze Jakuba. Uwaga o nowszych tłach z sekcji 3.2.0 obowiązuje dalej: przy składaniu z obecnego `game/` wejdą nowe.
- `edycja/` ma nadal pliki i `version.json` z 2.2.0 (wydanie przez stronę GitHuba), aktualne jest tylko `edycja/AGENTS.md`. Przy wydaniu przez git zapisz całe `edycja/`.
- Sprawdzone: `sprawdz.cmd` na komputerze, wszystkie etapy i finał w układzie aplikacji (390×844, atrapa `WQApp`) i w układzie plików z Claude, przeróbka zapisów `v:1` i `v:2`. Nie sprawdzano na prawdziwym telefonie.

## Wyprawa 3.5.0 – Jaskinia Szeloby, Cirith Ungol, ekran główny (28.12.2026, robiona na komputerze Jakuba)
- Życzenia Jakuba: dwa nowe etapy (Cirith Ungol i jaskinia Szeloby) oraz ekran główny jak na początku gry (start, wczytaj itd.) z planszą w tle.
- Etapy: `shire starylas bree wichrowy rivendell moria lorien parthgalen emynmuil bagna ithilien szeloba cirith mordor`. Zapis ma `v:4`; `nowszy()` przerabia też `v:3` (12 etapów): kto stał przed Mordorem, idzie teraz najpierw do Szeloby, a kto był w środku Mordoru, zostaje w nim i ma oba nowe etapy „do nadrobienia”.
- Skład na mapie: z Gollumem do jaskini Szeloby, na Cirith Ungol sam Sam, do Mordoru znowu Frodo i Sam. `bok` w `mapa-dane.js` przesuwa znacznik etapu w bok, żeby nie zasłaniał budowli.
- Ekran główny: `tytul()` w `gra.js`, tłem jest `MAPA.wstaw(..., true)` z kamerą płynącą po `LOT`. Główny przycisk musi mieć `id="go"`. W aplikacji Wstecz idzie: miejsce, mapa, ekran główny, pytanie o zamknięcie (`wqWstecz`).
- Klucz `tytul` ma tylko muzykę i odgłosy, bez tła i zadań, dlatego w `zbuduj.py` nie ma go w `K`, tylko w `KD`. `zrodlo.html` zaczyna od `data-w="tytul"`.
- Miniatur etapów jest 15 (`malarz/medaliony.py`), liczbę zna też `.pasek i` w `wyglad.css`. Skrypty z 3.5 są w `malarz/mapa-3.1-skrypty.zip` (`miejsca35.py`, `budowle.py`, `medaliony15.py`, `muzyka/muzyka10.py`, `CZYTAJ-3.5.txt`).
- Złożone na tej samej paczce teł co 3.4.0 (uwaga o nowszych tłach obowiązuje dalej). `edycja/` ma nadal pliki i `version.json` z 2.2.0, aktualne jest tylko `edycja/AGENTS.md`.
- Sprawdzone: `sprawdz.cmd` na komputerze, wszystkie etapy, finał i przycisk Wstecz w układzie aplikacji (390×844, atrapa `WQApp`) i w układzie plików z Claude, przeróbka zapisów `v:1`, `v:2` i `v:3`. Nie sprawdzano na prawdziwym telefonie.

## Wersja 3.49.0 (31.12.2026, robiona na komputerze Jakuba wprost w `game/index.html`)
- Życzenia Jakuba: **przeciwnik komputerowy na 3 poziomach**, odświeżone stoły, **Sylwester motywem dnia od 29 grudnia do 2 stycznia** (`dayTbl()`; 24–28.12 i 3–6.01 to nadal Święta).
- **Komputer**: gracz z polem `bot` (1 łatwy, 2 średni, 3 trudny), zawsze ostatni na liście, tylko na jednym urządzeniu, nigdy online, przy najwyżej 5 osobach. Kod pod komentarzem „przeciwnik komputerowy (3.49.0)”. Gra tymi samymi funkcjami co człowiek (`roll`, `move`, `ask`), a klika za niego `kompZa()`; odłożony ruch przepada, gdy zmieniła się tura albo gra. W jego turze kliknięcia człowieka nic nie robią, poza „Dalej”, które przyspiesza.
- Trafność w `KPS`: 45, 60 i 70%. Średni i trudny celują w pola z trójkącikami (`kompOcena`, `kompPole`), trudny wybiera na finał najsłabszą kategorię gracza (`kompKat`). Z symulacji: ktoś, kto zna 60% odpowiedzi, wygrywa z łatwym ok. 93%, ze średnim 53%, z trudnym 28% partii. Przy 78% trudny był nie do pokonania, nie podnosić.
- Komputer nie trafia do statystyk ogólnych, Pojedynków ani odznak i nie sypie się konfetti, gdy wygra. Pamiętają go zapis gry, rewanż i „Nowa gra”. Nie ma limitu czasu, bo czeka, aż lektor skończy czytać.
- **Nowe tła**: wiosna, lato, jesień, las (Las nocą). Źródła w `grafika/pory-roku/zrodla/` (generator Z-Image Turbo), obróbka w `pory.py`, maski ruchu i życia w `maski.py` (sam numpy; uruchamiać z `malarsko.py` z `grafika/shire/`, ścieżki są z katalogu roboczego na komputerze Jakuba). To zastępuje dawne sceny z `sc_f.py`.
- Jesień jest **bez dyń** (Jakub uznał, że w parku wyglądają źle); nie dodawać ich z powrotem. Latarnia przeniesiona za ławkę, żeby było ją widać obok planszy (x ok. 1206 z 1600); tak samo skadrowany jest księżyc w lesie (x ok. 1132).
- Wiosna ma teraz `zyc-wiosna` (płynący strumień); grzyby w lesie pulsują. Płatki i liście w powietrzu rysuje gra, z obrazu są usunięte. Tła są w `grafika.js`, maski ruchu w `grafika2.js`.
- Sprawdzone: przejście roku w Pojedynkach (puchar grudnia, wynik 0:0 od 1.01.2027, „Mistrz roku” dopiero po 31.12.2027), pełne partie z komputerem (1 i 2 osoby, wygrana obu stron, zapis i wznowienie), 1600×900 i 375×812, tryb aplikacji. Nie sprawdzano na prawdziwym telefonie.
