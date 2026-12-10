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
