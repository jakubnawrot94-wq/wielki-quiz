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
`scripts/build-win.sh` (Linux + wine64). Wynik `app/dist/WielkiQuiz-Instalator-*.exe`;
do wysłania przez czat pakuj w .zip (czat nie pozwala pobrać .exe).

## Stan projektu (notatka robocza, 12.12.2026)
- Gra: wersja 3.15.0 – 13 200 pytań (6 × 2200), tryb „Wyprawa przez Śródziemie” (20 s na pytanie,
  pytania `MEQ` – 1000 szt., etapy `MES`: Shire, Bree, Rivendell, Moria, Lórien, Emyn Muil, Martwe Bagna, Ithilien, Mordor), 72 flagi, zgłaszanie błędnych pytań (w Claude: db `reports`; w aplikacji: przycisk „Wyślij do Claude” otwiera issue na GitHubie – czytaj `gh api repos/jakubnawrot94-wq/wielki-quiz/issues`), łączenie graczy w statystykach, czat w grze online (kolekcja `rooms/KOD/chat`, skrypt „Czat w grze online” przed </body>), pojedynki (bilans gier 1 na 1, `wrduel`, karta „⚔️ Pojedynki” na górze statystyk ogólnych), stałe profile graczy `PROF` (Kuba, Mikołaj – przyciski na ekranie imion), lektor pytań (w Claude: capability tts, poza Claude: speechSynthesis; `wrtts`, przełącznik w panelu Ustawienia).
- Gra online poza Claude (3.14.0): host i gość łączą się równolegle przez publiczne brokery MQTT po WebSocket (`MQB`: HiveMQ wss:8884, EMQX wss:8084; tematy `wielkiquiz-jn7/KOD/h` i `/c/<gid>`, własny klient `mqClient`) oraz przez WebRTC/PeerJS; wygrywa pierwsza droga, która odeśle stan pokoju (`NET.via`). Powód: WebRTC nie przechodził przez NAT u Jakuba i Mikołaja (timeout 20 s). Test lokalny: `python3 /home/claude/work/net/mqt.py mq|both|rtc` (broker amqtt `net/broker.py` na ws://127.0.0.1:18832, PeerServer `cd desk && npx peerjs --port 9000 --path / --host 127.0.0.1`). Nadpisanie listy brokerów: localStorage `wrmqb`. Test czatu (też po ponownym dołączeniu): `python3 net/chat.py mq --rejoin`.
- Okno „Gra online” (3.15.0): wybór trybu (normalny/szybki) i czasu odpowiedzi (`oModeUI`, `oModeSave`); organizator zapisuje `qm`/`tm` w dokumencie pokoju, goście widzą je tylko do odczytu; przy starcie `P[0].qm`, `P[0].tm`, `P[0].gid`, `P[0].t0` (online timer bierze `G.p[0].tm`, nie lokalne TMS). Czat w poczekalni jest wbudowany w okno (`#olc`, klasa `#chp.inl`), po starcie gry wraca jako pływający przycisk. Test: `python3 net/lob.py`.
- Nowe pytania dodawane są blokiem `const ADDQ=[...]` tuż przed linią `Q.forEach(...hk(...))`.
- Testy Playwright: /home/claude/work (qn, kb, endt, fitst, rt4, hdr3t, svdel, thc, mus, me/t2.py, rp/t.py, rp/mg.py);
  przed testami `cp game/index.html /home/claude/work/game.html`.
- Narzędzie do wykrywania duplikatów pytań: /home/claude/work/add/dd.py <plik> <kategoria>.
- Artefakt: slug bf3bae24-d7c5-4502-8ec9-3b6ad15a2d53 (wersję bazową bierz z get_artifact).
- Instalator 12.12.2026: app/dist/WielkiQuiz-Instalator-1.1.0.exe (gra 3.2.0), zip w /home/claude/work.
  Sprawa zamknięta – Jakub ma instalator.
