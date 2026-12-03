# Roadmap lib-track

| Etap | Wynik | Status |
| --- | --- | --- |
| T0 | Architektura, moduły, kontrakt, granice | IN_PROGRESS |
| T1 | Core: `TrackObservation` zaimplementowany; stan ścieżki planowany | IN_PROGRESS |
| T2 | Algorytm association i model ruchu | NOT_STARTED |
| T3 | Trajektorie, geometria i ocena jakości | NOT_STARTED |
| T4 | Testy syntetyczne z określonym GT | NOT_STARTED |
| T5 | Integracja z uprawnionym źródłem i konsumentem | NOT_STARTED |

Wdrożenie nie wymaga nowej kolejki agentów ani serwera. Testy modeli/robotów są oddzielną bramką od walidacji dokumentacji. Release i Pages są osobno zatwierdzane.

## Najbliższe pakiety prac

**Wersja planu:** 1.1.0 · **Data:** 2026-12-03 · **Priorytet:** P2 (po źródle danych i benchmarku)

### Stan i dowody

[MSC-RGBT-P06](https://github.com/MatPomGit/msc-rgbt/blob/fd4657c81a05c4f9fb01bf51cd15b47de592e8f9/ROADMAP.md) planuje ocenę utrzymania tożsamości. Sama obecność `TrackObservation` nie potwierdza trackera ani danych.

### Następny pakiet prac

Wybrać test offline z legalnym źródłem i prawdą odniesienia. Dopiero potem doprecyzować stan i asocjację 2D; klatki są po stronie `lib-vis`, tożsamość ścieżek po stronie `lib-track`.

### Kryterium odbioru

Zapisać dokładne rewizje, polecenie i zakres faktycznie wykonanego testu. Walidacja sprzętu, zgoda na badanie i wydanie pozostają odrębnymi bramkami, jeśli dotyczą zadania.
