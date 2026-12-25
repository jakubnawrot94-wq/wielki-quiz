# Wyprawa przez Śródziemie – instrukcja dla AI, które zmienia tę grę

Quiz dla jednej osoby o świecie Tolkiena: dziewięć etapów od Shire do Mordoru, gra po polsku.
Właściciel gry: Jakub. Odpowiadaj mu po polsku, krótko i bez żargonu.

To zwykły HTML, CSS i JavaScript bez bibliotek i **bez składania**: zmieniasz plik w `gra/`, a zmianę widać po wciśnięciu **F5** w grze.

## Co gdzie jest

| Plik | Co zawiera |
|---|---|
| `gra/pytania.js` | 1000 zwykłych pytań w 6 działach (`MEQ`) |
| `gra/zadania.js` | zadania przypisane do miejsc (`MEZ`): wybór, prawda/fałsz, kolejność, pary, poszlaki |
| `gra/miejsca.js` | nazwy, położenie, opisy i trudność dziewięciu etapów (`MES`), nazwy działów (`MEC`) |
| `gra/wyglad.css` | cały wygląd; główne kolory i pismo są na górze, w `:root` |
| `gra/gra.js` | przebieg gry: ekrany, pytania, czas, serca, gwiazdki, pomoce, zapis postępu, ustawienia |
| `gra/panorama.js` | długi obraz szlaku: przesuwanie, światełko, pogoda, znaczniki etapów |
| `gra/panorama-dane.js` | wymiary panoramy i przebieg szlaku; pasują do obrazów `pan-*.webp`, więc nie zmieniaj ich osobno |
| `gra/podstawy.js` | dźwięk włączony/wyłączony, zapis ustawień, drobne narzędzia, kamera w scenach |
| `gra/silnik/grafika.js`, `grafika.css` | tła miejsc i wszystko, co się na nich rusza |
| `gra/silnik/dzwiek.js` | muzyka i odgłosy; `SCENY` mówi, co słychać w którym miejscu |
| `gra/grafika/` | obrazy: `tlo-<miejsce>.webp` (tła), `ruch-*` i `zyc-*` (co ma się na nich ruszać), `pan-*` (panorama), `medaliony.webp` |
| `gra/audio/` | `m-*` muzyka miejsc, `o-*` odgłosy w tle, `j-*` pojedyncze dźwięki |
| `program/` | program, który uruchamia grę; do zmian w grze go nie ruszaj |
| `kopie/` | kopie działających wersji, robione samoczynnie; nie zmieniaj ich |

Kolejność plików w `gra/index.html` ma znaczenie: dane są wczytywane przed `gra.js`.

Klucze miejsc: `shire bree rivendell moria lorien emynmuil bagna ithilien mordor`. Łączą obraz, muzykę i zadania, więc ich nie zmieniaj.

W `gra.js` szukaj: `render` (szlak i panel), `rusz` (ekran miejsca), `zacznij` i `ask` (pytanie), `dajPomoc`, `end` (koniec etapu), `win`, `lose`, `ustawienia`.
Dźwięk do gry wpisuje się tak: `MUSIC.start()` włącza muzykę bieżącego miejsca (`TBL`).

## Zasady, których trzeba się trzymać

1. **Pytania i zadania dopisuj tylko na końcu działu albo miejsca. Niczego nie usuwaj i nie przestawiaj.** Postęp gracza pamięta ich numery. Błędne pytanie popraw w tym samym miejscu.
2. **Pierwsza odpowiedź na liście jest dobra**, gra sama miesza kolejność. Wszystkie cztery muszą być różne, a złe nie mogą być po prostu innym zapisem dobrej.
3. Pytanie nie może podpowiadać odpowiedzi ani powtarzać istniejącego innymi słowami. Najpierw przeszukaj oba pliki.
4. Fakty sprawdzaj w źródłach (np. Tolkien Gateway). Pytaj własnymi słowami, **bez cytatów z książek**.
5. **Żadnych wymyślonych krain, miejsc ani nazw.** Nazwy jak w polskim tłumaczeniu, zgodnie z tym, co już jest w plikach.
6. Nie odtwarzaj książkowej mapy Śródziemia ani kadrów i postaci z filmów: są chronione prawem autorskim. Własne obrazy krajobrazów są w porządku.
7. Obrazy mają być malarskie i ruszać się powoli, bez rozpraszania. Bez szybkiego migania: najwyżej dwa rozbłyski naraz i kilka sekund przerwy (padaczka światłoczuła).
8. Wszystkie pliki zapisuj w UTF-8. Gra działa bez internetu, więc nie dokładaj bibliotek ani czcionek z sieci.
9. Gra ma działać na komputerze i na telefonie (390×844).

## Jak wyglądają pytania i zadania

W `pytania.js`: `[pytanie, dobra, zła, zła, zła]`

```js
["W którym roku Trzeciej Ery odbyło się pożegnalne przyjęcie urodzinowe Bilba?", "3001", "3018", "2941", "2989"],
```

W `zadania.js` każde zadanie kończy się krótkim wyjaśnieniem:

```js
["w","Pytanie z wyborem?",["Dobra","Zła","Zła 2","Zła 3"],"Wyjaśnienie."],
["pf","Zdanie do oceny.",0,"Wyjaśnienie."],                                    // 1 = prawda, 0 = fałsz
["kol","Ułóż od najwcześniejszego",["Pierwsze","Drugie","Trzecie","Czwarte"],"Wyjaśnienie."],
["par","Połącz ród z jego domem",[["A","1"],["B","2"],["C","3"],["D","4"]],"Wyjaśnienie."],
["kto","Kto to?",["Trudna poszlaka","Łatwiejsza","Najłatwiejsza"],["Dobra","Zła","Zła 2","Zła 3"],"Wyjaśnienie."],
```

## Podmiana obrazu albo muzyki

- Tło miejsca: zapisz nowy obraz pod tą samą nazwą `gra/grafika/tlo-<miejsce>.webp` (16:9, najlepiej 1920×1080). Pliki `ruch-` i `zyc-` mówią, które fragmenty **starego** obrazu się ruszają, więc do nowego trzeba zrobić nowe albo je wyłączyć.
  `ruch-<miejsce>.webp`: 480×270, czerwony = kołysanie roślin, zielony = woda, niebieski = niebo z płynącymi chmurami, czarny = nic. Panorama szlaku ma własne obrazy (`pan-*`) i sama się nie zmieni.
- Muzyka: podmień `gra/audio/m-<miejsce>.mp3`, a w `silnik/dzwiek.js` popraw przy niej `[plik, początek pętli, koniec pętli]` w sekundach (`MUZ`).

## Sprawdzenie po zmianach

Uruchom **`sprawdz.cmd`** (około minuty, bez otwierania okna gry). Sprawdza składnię i pytania, przechodzi wszystkie dziewięć miejsc i zapisuje:

- `sprawdzenie/wynik.txt` – ma się zaczynać od `OK`; inaczej lista błędów z nazwą pliku i wierszem,
- `sprawdzenie/szlak.png`, `miejsce.png`, `pytanie.png`, `telefon.png` – obejrzyj je, jeśli zmieniasz wygląd.

Gdy nie możesz uruchamiać programów, poproś Jakuba o F5 w grze. Jeśli gra nie wstanie, pokaże opis błędu do skopiowania.
Do prób w konsoli gry (Ctrl+Shift+I): `WYP.skacz(3)` przenosi do czwartego etapu, ale kasuje trwającą wyprawę, `WYP.klucz()` podaje dobrą odpowiedź.

## Kopie i nowe wersje

- Po każdym udanym uruchomieniu zmienionej gry program odkłada kopię w `kopie/` (ostatnie 12). Przywracanie: klawisz Alt w grze → Gra → „Przywróć wersję z…”.
- Nowe wersje z GitHuba program pobiera sam tylko wtedy, gdy pliki w `gra/` nie były zmieniane. W przeciwnym razie najpierw pyta. Nie zmieniaj `program/wersja.json`, bo to po nim poznaje zmiany.
- **Zmiany w tym folderze działają tylko na tym komputerze.** Wersja na telefonie i w Claude powstaje z repozytorium `github.com/jakubnawrot94-wq/wielki-quiz`, katalog `wyprawa/`, gdzie te same pliki mają te same nazwy (`pytania.js`, `zadania.js`, `miejsca.js`, `wyglad.css`, `gra.js`, `panorama.js`, `podstawy.js`). Żeby zmiana trafiła wszędzie, trzeba ją tam przenieść i wydać według `CLAUDE.md` z repozytorium.
  `gra/silnik/` powstaje tam z modułów wspólnych z drugą grą (`grafika/modul.html`, `grafika/zycie.js`, `dzwiek/modul.html`), więc takie zmiany przenosi się ręcznie.
