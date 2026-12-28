/* Miejsca wyprawy – tu zmienia się nazwy, opisy i trudność etapów.

   MEC – działy pytań z pliku pytania.js, w tej samej kolejności: [nazwa działu, kolor].

   MES – etapy w kolejności szlaku:
     k     klucz miejsca; łączy obraz, muzykę i zadania (zadania.js), więc go nie zmieniaj
     n     nazwa miejsca na ekranie
     do    nazwa odmieniona do przycisku „Wyrusz …”
     g     gdzie to miejsce leży (prawdziwe położenie według książek)
     d     krótki opis, co się tu dzieje
     q     ile pytań ma etap
     need  ile dobrych odpowiedzi trzeba, żeby go zaliczyć
     c     z których działów MEC losować zwykłe pytania (numery od 0) */
const MEC = [
  ["Hobbici i Shire", "#8fc45a"],
  ["Elfowie", "#6fb2e8"],
  ["Krasnoludy i „Hobbit”", "#d39a4c"],
  ["Ludzie Rohanu i Gondoru", "#e3c04a"],
  ["Czarodzieje i Pierścienie", "#b39af0"],
  ["Sauron i siły ciemności", "#ee6a55"]
];
const MES = [
  {
    k: "shire",
    g: "W Eriadorze, na północnym zachodzie Śródziemia. Przez środek biegnie Wielki Gościniec Wschodni, a wschodnią granicą jest rzeka Brandywina.",
    q: 7,
    need: 5,
    n: "Shire",
    do: "z Shire",
    d: "Wszystko zaczyna się w Bag End. Gandalf wraca z ponurą wieścią, a złoty pierścień Bilba okazuje się czymś znacznie groźniejszym.",
    c: [0]
  },
  {
    k: "starylas",
    g: "Tuż za wschodnią granicą Shire, za Bucklandem. Środkiem płynie leniwa rzeka Wierzbowa, na wschodnim skraju stoi dom Toma Bombadila, a za ostatnimi drzewami zaczynają się Kurhany.",
    q: 7,
    need: 5,
    n: "Stary Las",
    do: "do Starego Lasu",
    d: "Drzewa szepczą między sobą i zmieniają ścieżki. Za lasem czeka gościnny dom Toma Bombadila, a jeszcze dalej Kurhany, na których lepiej nie zasypiać.",
    c: [0]
  },
  {
    k: "bree",
    g: "Mniej więcej 40 mil na wschód od Shire, tam gdzie Gościniec Wschodni krzyżuje się z Zieloną Ścieżką. Ze Starego Lasu idzie się tu przez Kurhany.",
    q: 7,
    need: 5,
    n: "Bree",
    do: "do Bree",
    d: "Deszczowy wieczór w karczmie Pod Rozbrykanym Kucykiem. W kącie, w cieniu kaptura, ktoś przygląda się hobbitom.",
    c: [0, 3]
  },
  {
    k: "wichrowy",
    g: "Wichrowy Czub, samotne wzgórze przy Gościńcu Wschodnim, na wschód od Bree i Komarowych Bagien. Do Rivendell jest stąd jeszcze daleko.",
    q: 7,
    need: 5,
    n: "Amon Sûl",
    do: "na Amon Sûl",
    d: "Ruiny dawnej wieży strażniczej na szczycie wzgórza. Zapada noc, ognisko przygasa, a z ciemności nadchodzi pięć cieni.",
    c: [0, 5]
  },
  {
    k: "rivendell",
    g: "Dalej na wschód, w ukrytej dolinie u zachodnich stóp Gór Mglistych. Spod Amon Sûl to jeszcze dwa tygodnie marszu, a na końcu trzeba przejść Bród Bruinen.",
    q: 7,
    need: 5,
    n: "Rivendell",
    do: "do Rivendell",
    d: "Ostatni Przyjazny Dom. Elfowie, krasnoludy i ludzie zbierają się na Radzie, by zdecydować o losie Pierścienia.",
    c: [1, 4, 2]
  },
  {
    k: "moria",
    g: "Na południe od Rivendell, pod Górami Mglistymi. Śnieg na Caradhrasie zamknął przełęcz, więc Drużyna przeszła pod górami, z zachodu na wschód.",
    q: 7,
    need: 6,
    n: "Moria",
    do: "do Morii",
    d: "Ciemne korytarze dawnego królestwa krasnoludów. Gdzieś w głębi rozlega się odgłos bębnów.",
    c: [2]
  },
  {
    k: "lorien",
    g: "Po wschodniej stronie Gór Mglistych, niedaleko wschodniej bramy Morii. Las sięga aż do Anduiny, Wielkiej Rzeki.",
    q: 7,
    need: 6,
    n: "Lothlórien",
    do: "do Lothlórien",
    d: "Złoty Las i jego Pani. Chwila wytchnienia pod srebrnymi drzewami, zanim Drużyna ruszy w dół Wielkiej Rzeki.",
    c: [1]
  },
  {
    k: "parthgalen",
    g: "Na zachodnim brzegu Anduiny, nad jeziorem Nen Hithoel, u stóp wzgórza Amon Hen. Niżej rzeka spada już wodospadem Rauros.",
    q: 7,
    need: 6,
    n: "Parth Galen",
    do: "na Parth Galen",
    d: "Zielona łąka nad jeziorem, na której Drużyna po raz ostatni obozuje razem. Trzeba wybrać drogę, a Boromir nie może przestać myśleć o Pierścieniu.",
    c: [4, 3]
  },
  {
    k: "emynmuil",
    g: "Skaliste wzgórza po obu stronach Anduiny, tuż nad wodospadem Rauros. Frodo i Sam wędrują ich wschodnią częścią, za którą leżą już Martwe Bagna.",
    q: 7,
    need: 6,
    n: "Emyn Muil",
    do: "do Emyn Muil",
    d: "Frodo i Sam zostali sami. Od trzech dni błądzą wśród ostrych skał i szukają zejścia, a ktoś skrada się za nimi po nocach.",
    c: [0, 4]
  },
  {
    k: "bagna",
    g: "Na południowy wschód od Emyn Muil, w stronę Mordoru. Za bagnami jest już tylko równina Dagorlad i Czarna Brama.",
    q: 8,
    need: 7,
    n: "Martwe Bagna",
    do: "na Martwe Bagna",
    d: "Gollum prowadzi hobbitów przez mokradła. W ciemnej wodzie migoczą blade światła i twarze dawno poległych.",
    c: [5, 0]
  },
  {
    k: "ithilien",
    g: "Na południe od Czarnej Bramy, między Anduiną a Górami Cienia, które strzegą Mordoru. Za rzeką, na zachodzie, stoi Minas Tirith.",
    q: 8,
    need: 7,
    n: "Ithilien",
    do: "do Ithilien",
    d: "Zielone lasy u stóp Gór Cienia. Na drodze czają się strażnicy Gondoru, a przed hobbitami wije się ścieżka do Cirith Ungol.",
    c: [3, 5]
  },
  {
    k: "szeloba",
    g: "W Górach Cienia, wysoko nad Doliną Morgulu. Z doliny idzie się tu po stromych schodach, a tunel wychodzi tuż pod przełęczą Cirith Ungol.",
    q: 8,
    need: 7,
    n: "Jaskinia Szeloby",
    do: "do jaskini Szeloby",
    d: "Gollum prowadzi hobbitów w ciemność, z której bije okropny smród. W środku czeka coś starszego niż Barad-dûr, a jedyną nadzieją jest światło z Lórien.",
    c: [5, 1]
  },
  {
    k: "cirith",
    g: "Na przełęczy w Górach Cienia, zaraz za jaskinią Szeloby. Na zachód schodzi się stąd do Doliny Morgulu, a na wschód już do Mordoru.",
    q: 8,
    need: 7,
    n: "Cirith Ungol",
    do: "do Cirith Ungol",
    d: "Frodo leży uwięziony na szczycie wieży pełnej orków. Sam ma Pierścień, Żądło i bardzo mało czasu.",
    c: [5, 3]
  },
  {
    k: "mordor",
    g: "Na wschód od Gondoru, za górami od północy, zachodu i południa. Frodo i Sam weszli od zachodu, przez Cirith Ungol, i szli płaskowyżem Gorgoroth.",
    q: 10,
    need: 9,
    n: "Mordor",
    do: "do Mordoru",
    d: "Ostatnie kroki są najcięższe. Góra Przeznaczenia dymi, a Oko szuka Powiernika Pierścienia.",
    c: [5, 4]
  }
];
