# Wyprawa przez Śródziemie – instrukcja dla AI, które zmienia tę grę

Quiz dla jednej osoby o świecie Tolkiena: czternaście etapów od Shire do Mordoru, gra po polsku.
Właściciel gry: Jakub. Odpowiadaj mu po polsku, krótko i bez żargonu.

To zwykły HTML, CSS i JavaScript bez bibliotek i **bez składania**: zmieniasz plik w `gra/`, a zmianę widać po wciśnięciu **F5** w grze.

## Co gdzie jest

| Plik | Co zawiera |
|---|---|
| `gra/pytania.js` | 1060 zwykłych pytań w 6 działach (`MEQ`) |
| `gra/zadania.js` | zadania przypisane do miejsc (`MEZ`): wybór, prawda/fałsz, kolejność, pary, poszlaki |
| `gra/miejsca.js` | nazwy, położenie, opisy i trudność czternastu etapów (`MES`; kolejność na liście to kolejność w grze), nazwy działów (`MEC`) |
| `gra/wyglad.css` | cały wygląd; główne kolory i pismo są na górze, w `:root` |
| `gra/gra.js` | przebieg gry: ekran główny (`tytul`), pozostałe ekrany, pytania, czas, serca, gwiazdki, pomoce, zapis postępu, zapisy gry (`zapisGry`), ustawienia |
| `gra/mapa.js` | mapa wyprawy i żywe tło ekranu głównego: przesuwanie, przybliżanie, wędrówka drużyny, fale, chmury, lawa, ptaki, znaczniki etapów, spis miejsc, podziałka |
| `gra/punkty.js` | miejsca na mapie poza etapami: nazwa, rodzaj, ważność, opis (`MEP`) oraz napisy krain, gór i rzek (`MEO`) |
| `gra/mapa-zycie.js` | co się na mapie rusza: oddziały, wędrowcy, statki, orły, nazgûle, wici Gondoru, noc ze światłami; podpisy postaci (`OPIS`), składy grup (`GRUPY`) i to, kto w nocy staje na postój (`NOCA`) |
| `gra/mapa-dane.js` | wymiary mapy, przebieg szlaku i tras, położenie etapów, punktów, świateł i dymów; pasują do obrazów mapy, więc nie zmieniaj ich osobno |
| `gra/panorama.js`, `gra/panorama-dane.js` | dawny długi obraz szlaku (do wersji 2.2); gra go już nie używa, ale `sprawdz.cmd` wymaga, żeby te pliki i obrazy `pan-*` były na miejscu, więc ich nie usuwaj |
| `gra/podstawy.js` | dźwięk włączony/wyłączony, zapis ustawień, drobne narzędzia, kamera w scenach |
| `gra/silnik/grafika.js`, `grafika.css` | tła miejsc i wszystko, co się na nich rusza |
| `gra/silnik/dzwiek.js` | muzyka i odgłosy; `SCENY` mówi, co słychać w którym miejscu |
| `gra/grafika/` | obrazy: `tlo-<miejsce>.webp` (tła), `ruch-*` i `zyc-*` (co ma się na nich ruszać), `mapa*` i `mapa/` (mapa), `zycie/` (ruchome postacie na mapie), `pan-*` (dawna panorama), `medaliony.webp` |
| `gra/audio/` | `m-*` muzyka miejsc, `o-*` odgłosy w tle, `j-*` pojedyncze dźwięki |
| `program/` | program, który uruchamia grę; do zmian w grze go nie ruszaj |
| `kopie/` | kopie działających wersji, robione samoczynnie; nie zmieniaj ich |

Kolejność plików w `gra/index.html` ma znaczenie: dane są wczytywane przed `gra.js`.

Klucze miejsc, w kolejności etapów: `shire starylas bree wichrowy rivendell moria lorien parthgalen emynmuil bagna ithilien szeloba cirith mordor` (`wichrowy` to Amon Sûl). `tytul` to ekran główny: ma własną muzykę, ale nie ma tła, zadań ani miejsca na liście etapów. Łączą obraz, muzykę i zadania, więc ich nie zmieniaj.

W `gra.js` szukaj: `tytul` (ekran główny), `render` (mapa i panel), `rusz` (ekran miejsca), `zacznij` i `ask` (pytanie), `dajPomoc`, `end` (koniec etapu), `win`, `lose`, `ustawienia`.
Dźwięk do gry wpisuje się tak: `MUSIC.start()` włącza muzykę bieżącego miejsca (`TBL`).

## Zasady, których trzeba się trzymać

1. **Pytania i zadania dopisuj tylko na końcu działu albo miejsca. Niczego nie usuwaj i nie przestawiaj.** Postęp gracza pamięta ich numery. Błędne pytanie popraw w tym samym miejscu.
2. **Pierwsza odpowiedź na liście jest dobra**, gra sama miesza kolejność. Wszystkie cztery muszą być różne, a złe nie mogą być po prostu innym zapisem dobrej.
3. Pytanie nie może podpowiadać odpowiedzi ani powtarzać istniejącego innymi słowami. Najpierw przeszukaj oba pliki.
4. Fakty sprawdzaj w źródłach (np. Tolkien Gateway). Pytaj własnymi słowami, **bez cytatów z książek**.
5. **Żadnych wymyślonych krain, miejsc ani nazw.** Nazwy jak w polskim tłumaczeniu, zgodnie z tym, co już jest w plikach.
6. Nie odtwarzaj książkowej mapy Śródziemia ani kadrów i postaci z filmów: są chronione prawem autorskim. Własne obrazy krajobrazów są w porządku.
7. Obrazy mają być malarskie i ruszać się powoli, bez rozpraszania. Bez szybkiego migania: najwyżej dwa rozbłyski naraz i kilka sekund przerwy (padaczka światłoczuła).
8. Pytania mają być napisane dobrą polszczyzną: krótkie odpowiedzi w tym samym przypadku co pytanie, bez nawiasów z podpowiedzią i bez angielskich nazw. „Prawda czy fałsz” ma być dość trudne, a nie oczywiste. Jakubowi na tym zależy.
9. Wszystkie pliki zapisuj w UTF-8. Gra działa bez internetu, więc nie dokładaj bibliotek ani czcionek z sieci.
10. Gra ma działać na komputerze i na telefonie (390×844).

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
  `ruch-<miejsce>.webp`: 480×270, czerwony = kołysanie roślin, zielony = woda, niebieski = niebo z płynącymi chmurami, czarny = nic. Mapa ma własne obrazy (`mapa*`) i sama się nie zmieni.
- Mapa (od wersji 3.1): własny krajobraz zrobiony w Blenderze, 36 na 22,8 jednostki, jedna jednostka to 47,5 mili. Położenie miejsc, gór, rzek i brzegów sprawdzono w źródłach (m.in. Tolkien Gateway), a rysunek linii jest własny, więc nie jest to kopia mapy z książki. Dwie świadome przesady: budowle są dużo większe niż w skali, a Minas Tirith stoi trochę dalej od Anduiny.
  `mapa-mala.webp` pokazuje całość z daleka, `mapa/k-<kolumna>-<rząd>.webp` to kafle na zbliżenie (razem 8640×5472), `mapa/d-<miejsce>.webp` to dwa razy dokładniejsze budowle. `mapa-maska.webp` mówi, gdzie jest woda (czerwony), jak daleko do brzegu (zielony) i gdzie płynie lawa (niebieski), `mapa-mrok.webp`: popioły, bagna, śnieg. Wszystko liczy się razem z `mapa-dane.js`, więc nie podmieniaj ich pojedynczo. Skrypty do Blendera: `kopie/warsztat mapy 3.1/`.
- Od wersji 3.3 Góry Białe kończą się przed Andrastem, a na przylądku jest jeden niski, skalisty grzbiet i szerokie przejście dookoła. Doszły też punkty `bagend` (Pagórek) i `tom` (chata Toma Bombadila) z własną dokładną budowlą `mapa/d-tom.webp`. W nocy większość wojsk obozuje przy ogniskach, okręty stoją na kotwicy, a wozy, łódki i orły znikają do rana.
- Od wersji 3.4 każda rzeka ma własny charakter (szerokość, zakola, barwa, bystrza, żwir, trzciny), opisany w `rzeki.py` w warsztacie mapy. Rzeki nie mogą być brązowe, bo z bliska wyglądają jak drogi. Po każdej zmianie biegu rzek uruchom `konce.py` i `spojne.py` (`kopie/warsztat mapy 3.1/zmiany 3.4/`): sprawdzają, czy rzeki nie urywają się przed ujściem. Stary Las sięga teraz do chaty Toma, a Kurhany zaczynają się tuż za ostatnimi drzewami. Rauros to biały próg na Anduinie.
- Skład drużyny na mapie (`KTO`, `GDZ`, `ktoIdzie` w `mapa.js`): cała ósemka jest ostatni raz na Parth Galen, przez jezioro płyną już tylko Frodo i Sam (`lodz4`), w Emyn Muil są sami, a od Martwych Bagien idzie z nimi Gollum. `lodz` w `mapa-dane.js` ma cztery liczby: początek i koniec obu odcinków, które pokonuje się łodzią.
- Od wersji 3.5 z Gollumem idzie się aż do jaskini Szeloby, na przełęczy Cirith Ungol Sam jest sam, a do Mordoru idą znowu Frodo i Sam. Wejście do jaskini z pajęczyną i wieża są na obrazie `mapa/d-cirith.webp`. `bok` w `mapa-dane.js` przesuwa znacznik etapu w bok, żeby nie zasłaniał budowli. Cirith Ungol jest teraz etapem, więc nie ma go już w `punkty.js`.
- Nowy punkt na mapie wymaga wpisu w `punkty.js` i położenia w `mapa-dane.js` (`punkty`: ułamek szerokości, ułamek wysokości, o ile niżej wisi znaczek). Nowy podpis postaci albo jej prędkość zmienia się w samym `mapa-zycie.js`.
- Muzyka: podmień `gra/audio/m-<miejsce>.mp3`, a w `silnik/dzwiek.js` popraw przy niej `[plik, początek pętli, koniec pętli]` w sekundach (`MUZ`). Utwór Parth Galen (`m-parthgalen`) doszedł w wersji 3.4, też własny i na VSCO 2 CE. Obecne utwory (od wersji 3.0) to własne kompozycje na smyczki, flet, obój, róg i harfę, zagrane z wolnych nagrań instrumentów VSCO 2 CE (licencja CC0). Utwory Shire, Bree, Rivendell, Emyn Muil i Ithilien są od 25.12.2026 nowe: zrobione darmowym modelem ACE-Step 1.5 (licencja MIT). Moria, Lórien, Bagna, Mordor i Przystanie mają od wersji 3.1 nowe części i chór (głosy wyliczone w programie, bez nagrań). Stary Las i Amon Sûl dostały w wersji 3.2 własne utwory (`m-starylas`, `m-wichrowy`) i odgłosy (`o-szumlasu`, `o-ognisko`, `j-konary`), też wyliczone w programie i zagrane na VSCO 2 CE. Jaskinia Szeloby, Cirith Ungol i ekran główny (`m-szeloba`, `m-cirith`, `m-tytul`) mają od wersji 3.5 własne utwory zrobione tak samo. Każdy plik ma pół sekundy zapasu przed pętlą i po niej.

## Sprawdzenie po zmianach

Uruchom **`sprawdz.cmd`** (około minuty, bez otwierania okna gry). Sprawdza składnię i pytania, przechodzi wszystkie miejsca i zapisuje:

- `sprawdzenie/wynik.txt` – ma się zaczynać od `OK`; inaczej lista błędów z nazwą pliku i wierszem,
- `sprawdzenie/szlak.png`, `miejsce.png`, `pytanie.png`, `telefon.png` – obejrzyj je, jeśli zmieniasz wygląd.

Gdy nie możesz uruchamiać programów, poproś Jakuba o F5 w grze. Jeśli gra nie wstanie, pokaże opis błędu do skopiowania.
Do prób w konsoli gry (Ctrl+Shift+I): `WYP.skacz(3)` przenosi do czwartego etapu (Amon Sûl), a `WYP.skacz(7)` do Parth Galen, ale kasuje trwającą wyprawę, `WYP.tytul()` pokazuje ekran główny, `WYP.klucz()` podaje dobrą odpowiedź.

## Ekran główny (od wersji 3.5)

- Gra zaczyna się od niego. `tytul()` w `gra.js` rysuje menu, a `MAPA.wstaw(..., true)` włącza mapę jako tło: bez znaczników i przycisków, z kamerą płynącą powoli po punktach `LOT`, zaczynając od miejsca, w którym stoi drużyna.
- Główny przycisk musi mieć `id="go"`, bo czeka na niego `sprawdz.cmd`. „Wyjdź z gry” widać tylko w programie na komputerze.
- „Nowa wyprawa” prosi o drugie kliknięcie i odkłada trwającą wyprawę do zapisów („Sprzed nowej wyprawy”). Z mapy wraca się przyciskiem „Menu” albo klawiszem Esc.
- `odswiez()` rysuje na nowo to, co gracz właśnie widzi. Używaj go zamiast `render()`, gdy zmiana może przyjść także na ekranie głównym.

## Zapis postępu i etapy (od wersji 3.2)

- Postęp zapisuje się sam po każdej odpowiedzi (`localStorage`). Zapis ma numer `v:4`. Starsze przerabia `nowszy()` w `gra.js`: `v:1` to dziewięć etapów (do 3.1), `v:2` to jedenaście, bez Parth Galen (3.2 i 3.3), `v:3` to dwanaście, bez Jaskini Szeloby i Cirith Ungol (3.4). Gwiazdki trafiają do właściwych miejsc, a brakujące etapy czekają „do nadrobienia” (niebieski znacznik, przegrana nie zabiera serca).
- W wersji 3.4 szesnaście zadań o całej Drużynie przeszło z `emynmuil` na początek `parthgalen`, a na ich numerach stoją nowe. Użyte zadania rozdziela `podziel()` w `gra.js`.
- Gdy kiedyś dojdzie nowy etap: dopisz go w `MES`, zwiększ `v` i dopisz przeróbkę w `nowszy()`. Bez tego starym graczom poprzestawiają się gwiazdki. Etap potrzebuje też: `tlo-` i `ruch-` w `grafika/`, miniatury w `medaliony.webp` (15 kwadratów po 224 px, w kolejności etapów, ostatni to Przystanie; ich liczbę zna też `.pasek i` w `wyglad.css`, a liczbę etapów reguła `calc((100vw - 60px) / 14)`), zadań w `zadania.js`, muzyki i sceny w `silnik/dzwiek.js`, położenia w `mapa-dane.js` (`etapy`: numery punktów szlaku, `niz` i `bok`: gdzie wisi znacznik). Liczbę etapów zna też `program/resources/app/sprawdz.js`; o jego zmianę zapytaj Jakuba.
- Przerwany etap pamięta pytania i odpowiedzi (`S.r`), dlatego po powrocie jest to samo pytanie. Zapisy gracza (do sześciu, `wrzap`) są pod przyciskiem z dyskietką na mapie. Przed każdym wczytaniem gra sama odkłada kopię „Sprzed ostatniego wczytania”.

## Płynność mapy (od wersji 3.2) – łatwo ją zepsuć

- Krainę rysuje karta graficzna (`.zywa`), postacie, szlak, napisy oraz znaczki i nazwy punktów leżą na jednym płótnie `.pog`, rysowanym co 31–90 ms. Pomiędzy tym płótno i warstwa znaczników tylko się przesuwają (`transform`).
- Przyciski `.pkt` są przezroczyste i służą do klikania. Widoczny znaczek i nazwę rysuje `punktyR`, a wygląd bierze z `KOLP`, więc kolor punktu zmieniaj i tam, i w `wyglad.css`.
- Nie dodawaj w stylach reguł patrzących na atrybut `style` (np. `[style*=…]`): przy każdym ruchu mapy przeglądarka przeliczała przez nie wszystkie znaczniki.
- Kilkaset jednakowych rzeczy (kropki szlaku) rysuj jednym poleceniem, a nie osobnymi obrazkami. Nazwy układa `uloz()` z podziałem na kratki, więc omijają się nawzajem i stojącą drużynę.

## Kopie i nowe wersje

- Po każdym udanym uruchomieniu zmienionej gry program odkłada kopię w `kopie/` (ostatnie 12). Przywracanie: klawisz Alt w grze → Gra → „Przywróć wersję z…”. Te kopie nie zawierają dźwięków.
- `kopie/cała gra 3.4 przed Cirith Ungol 2026-12-28/` to pełna kopia folderu `gra/` z wersji 3.4 (dwanaście etapów, bez ekranu głównego).
- `kopie/cała gra 3.3 przed Parth Galen 2026-12-28/` to pełna kopia folderu `gra/` z wersji 3.3 (jedenaście etapów).
- `kopie/cała gra 3.2 przed poprawkami 2026-12-26/` to pełna kopia folderu `gra/` z wersji 3.2.
- `kopie/cała gra 3.1 przed nowymi etapami 2026-12-26/` to pełna kopia folderu `gra/` z wersji 3.1 (dziewięć etapów, bez zapisów gry).
- `kopie/cała gra 3.0 przed dokładną mapą 2026-12-25/` to pełna kopia folderu `gra/` z wersji 3.0 (pierwsza, uproszczona mapa).
- `kopie/cała gra przed nową mapą 2026-12-25/` to pełna kopia folderu `gra/` razem z dźwiękami, sprzed wersji 3.0 (panorama i stara muzyka). Żeby do niej wrócić, trzeba podmienić cały folder `gra/`.
- Nowe wersje z GitHuba program pobiera sam tylko wtedy, gdy pliki w `gra/` nie były zmieniane. W przeciwnym razie najpierw pyta. Nie zmieniaj `program/wersja.json`, bo to po nim poznaje zmiany.
- **Zmiany w tym folderze działają tylko na tym komputerze.** Wersja na telefonie i w Claude powstaje z repozytorium `github.com/jakubnawrot94-wq/wielki-quiz`, katalog `wyprawa/`, gdzie te same pliki mają te same nazwy (`pytania.js`, `zadania.js`, `miejsca.js`, `wyglad.css`, `gra.js`, `podstawy.js`). Wersja 3.5 jest tam od 28.12.2026: pliki `mapa.js`, `mapa-zycie.js`, `punkty.js` i `mapa-dane.js` mają te same nazwy, obrazy mapy leżą w `obrazy/mapa-*.zip`, utwory i ich pętle w `muzyka.json`, odgłosy i sceny nowych miejsc w `odglosy.json`, a to, co się w nich rusza, w `ozywienie.json`. Żeby kolejna zmiana trafiła wszędzie, trzeba ją tam przenieść i wydać według `CLAUDE.md` z repozytorium.
  `gra/silnik/` powstaje tam z modułów wspólnych z drugą grą (`grafika/modul.html`, `grafika/zycie.js`, `dzwiek/modul.html`), więc takie zmiany przenosi się ręcznie.
