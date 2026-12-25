# Instrukcja dla AI pracujących w tym repozytorium

Są tu dwie gry Jakuba: **Wielki Quiz** (`game/`) i **Wyprawa przez Śródziemie** (`wyprawa/`). Rozmawiaj z nim po polsku.

- Pełne zasady, budowanie i wydawanie: `CLAUDE.md` (obowiązuje każde AI, nie tylko Claude).
- Budowa Wyprawy, format pytań i zasady treści: `wyprawa/edycja/AGENTS.md`.
- Wyprawę zmieniaj w źródłach (`wyprawa/*.js`, `wyprawa/wyglad.css`, `wyprawa/zrodlo.html`), nigdy w `wyprawa/gra/` ani `wyprawa/edycja/gra/`: te katalogi tworzy `python3 wyprawa/zbuduj.py`.
- Repozytorium jest publiczne: żadnych haseł, kluczy ani kodów synchronizacji.
