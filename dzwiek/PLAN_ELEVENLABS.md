# Plan: cała muzyka z ElevenLabs

**Życzenie Jakuba (22.12.2026, 23:25):** muzyka do wszystkich motywów ma być z ElevenLabs. Zrobić to, gdy odnowi się darmowy limit: **piątek 25.12.2026, ok. 20:31** (czas polski), dla wszystkich motywów, które jeszcze jej nie mają.

## Limit i koszt (sprawdzone 22.12.2026)
- 10 000 kredytów miesięcznie, odnawia się 25. dnia ok. 20:31. Zużyte 9 966. Przed pracą i w trakcie sprawdzać `account_get_usage`.
- Muzyka (`eleven_music_v2_5`, 40 s): **ok. 549 kredytów** (`estimate_only`), czyli **najwyżej 18 utworów na jedno odnowienie**. Zostawić zapas na jedną poprawkę.
- Konto ma oznaczenie „payg” (płatność za użycie), więc przekroczenie limitu mogłoby kosztować. **Nie przekraczać bez wyraźnej zgody Jakuba**, nie zakładać innych kont.
- Do zrobienia jest 50 motywów + Stary Las = 51, czyli **trzy odnowienia**: 25.12, 25.01 i 25.02. Po każdej turze ustawić przypomnienie na następną.

## Jak
1. Przepływ „Wielki Quiz – dźwięki i muzyka motywów” na koncie Jakuba; `creative_generate_in_flow`, `node_type: music`, `duration_seconds: 40`, `instrumental: true`, jedna wersja. Nie ponawiać tego samego wywołania (nalicza się drugi raz). `estimate_only` zostawia w przepływie pusty węzeł, więc nie używać go bez potrzeby.
2. `creative_get_generations` → `full_res_url` → `curl` do `/home/claude/audio/el_muz/<motyw>.mp3` (z tego środowiska działa).
3. `dzwiek/zrob_el.py <motywy>` (w `BPM` dopisać tempo; utwory z zakończeniem do `KONIEC`) → `dzwiek/dodaj.py m:<motyw>=…wav` → `dzwiek/szwy.py`.
4. Testy, wydanie, artefakt, `ZRODLA.md` (przenieść motyw na listę ElevenLabs). Dotychczasowa muzyka własna zostaje w historii repozytorium, gdyby Jakub wolał starą wersję.

## Tura 1 (25.12.2026) – gwiazdy, pociągi i reszta Śródziemia
Każdy opis kończyć: „Soft dynamics, constant calm energy from first bar to last, starts immediately with no intro, no climax, no ending or fade-out, loopable, instrumental.”

| motyw | tempo | opis |
|---|---|---|
| peron | 80, 3/4 | Nostalgic slow waltz for a snowy winter night: felt piano, solo violin and cello, a distant harmonica, tiny celesta notes. Tender, wistful and warm, F major |
| wydmy | 68 | Nocturnal desert ambient folk: oud and duduk melody in Hijaz mode on D, soft frame drum at a camel walking pace, santur sparkles, low warm drone. Vast, starry and meditative |
| tundra | 60 | Sparse arctic ambient: single felt piano notes with long silences, bowed cello, distant wordless choir, glassy pads and tiny bells. Cold, vast and peaceful, E minor |
| jezioro | 60 | Midnight lake nocturne: slow classical guitar and harp arpeggios, soft clarinet, warm string pad, very quiet low bells. Still, mysterious and tender, D minor |
| meteory | 72 | Gentle night music full of wonder: celesta and harp cascades, soft piano, airy strings, light wooden flute. Dreamy and hopeful, G major with lydian colour |
| pociag | 104 | Small 1930s train lounge jazz: muted trumpet, clarinet, vibraphone, upright bass and brushed drums in a steady rolling rhythm. Relaxed, elegant and smoky, late evening mood |
| korytarz | 108 | Intimate old tango: bandoneon, violin, piano and double bass, restrained staccato accompaniment. Mysterious, elegant and slightly melancholic, A minor |
| nocne | 60 | Deep starry-sky ambient: warm analog pads, slow piano, soft shimmering bells, gentle low drone. Calm, spacious and nostalgic |
| zorza | 62 | Northern lights ambient: slowly shifting glassy synth pads, bowed strings, soft harp harmonics, distant wordless female voice. Cold yet radiant, B minor to D major |
| fantasy | 84, 3/4 | Fairy-tale castle music: lute, wooden flute, soft horns, oboe and light strings. Noble, warm and adventurous but gentle, D major |
| bree | 96 | Cosy inn folk music: fiddle, wooden whistle, bouzouki, soft bodhran, a hint of accordion. Friendly, rustic and warm, moderate jig feel, never loud |
| ithilien | 66 | Woodland pastoral fantasy: alto flute, classical guitar, harp and light strings, airy and fragrant. Green, hopeful with a touch of sadness, A major |
| przystanie | 58 | Farewell by the sea at sunset: solo cello, harp, soft horns, distant wordless choir, slow swells like waves. Bittersweet, luminous and serene, D major |
| puszcza | 58 | Dark enchanted forest ambient: low clarinet, bowed double bass, muted harp, uneasy wooden clicks, faint whispering strings. Tense, damp and mysterious, but quiet |
| isengard | 70 | Cold industrial fantasy: low brass ostinato, deep anvil-like metallic pulses, dark strings, distant machinery rhythm. Menacing but restrained |
| emynmuil | 56 | Bleak rocky wasteland ambient: lonely duduk, low string drone, sparse frame drum, wind-like textures. Weary, empty and desolate |
| bagna | 52 | Ghostly marsh ambient: detuned glass harmonica, hushed wordless voices, low strings, slow dripping harp notes. Eerie, sad and hypnotic |
| starylas | 60 | Ancient living forest: low woodwinds, creaking bowed bass, slow harp, soft hand drum like a heartbeat, distant humming. Drowsy, old and enchanted, slightly uneasy |

## Tury 2 i 3 (25.01 i 25.02.2027)
Na początek tury 2: `starylasnoc` (60, 3/4) – Ancient forest waking up at night: low alto flute, clarinet, slow harp and celesta like flickering stars, contrabass and bassoon in slow heavy steps as if trees were walking, distant humming. Mysterious, enchanted and calm, D minor.
wood felt biblioteka kosmos kosmos2 czarnadziura mars stacja wiosna lato jesien szaruga zima gory swieta jarmark mikolajki sylwester walentynki marzanna wielkanoc zaduszki las night retro synthwave arcade cyberpunk teleturniej szachy steampunk grabow niepodleglosc

**Zapytać Jakuba przed turą 3** o motywy ze znaną melodią: `swieta` (Cicha noc), `jarmark` (Deck the Halls), `mikolajki` (Jingle Bells), `sylwester` (Auld Lang Syne), `biblioteka` (Bach), `szaruga` (Satie), `niepodleglosc` (polonez „Pożegnanie Ojczyzny”). Generator nie zagra wiernie konkretnej melodii, więc trzeba by z niej zrezygnować albo zostawić obecne wykonanie.

## Stan po 25.12.2026
- Zużyte 9975 z 10 000 kredytów (stan na 26.12.2026); odnowienie 25.01.2027 ok. 9:38. Prawdziwy koszt to 15 kredytów za sekundę (40 s = 600, 50 s = 750), więcej, niż pokazuje `estimate_only`.
- Gotowe i w grze (3.48.0, a `nocne` od 3.48.1): nocne, gory, jarmark, jezioro, korytarz, meteory, mikolajki, peron, pociag, swieta, sylwester, tundra, wydmy, zima, zorza. W świątecznych czterech (swieta, jarmark, mikolajki, sylwester) nowy utwór gra na zmianę z dotychczasową melodią.
- Z rundy 1 zostają na następne odnowienie: fantasy, bree, ithilien, przystanie, puszcza, isengard, emynmuil, bagna, starylas.
