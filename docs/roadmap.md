# Roadmap lib-track

| Etap | Wynik | Status |
| --- | --- | --- |
| T0 | Architektura, moduły, kontrakt, granice | IN_PROGRESS |
| T1 | Core: `TrackObservation` zaimplementowany; stan ścieżki zaimplementowany | IMPLEMENTED |
| T2 | Bazowa asocjacja 2D zaimplementowana, model ruchu planowany | IN_PROGRESS |
| T3 | Trajektorie, geometria i ocena jakości | NOT_STARTED |
| T4 | Fixture i testy syntetyczne bazowego trackera dodane; szersza ewaluacja planowana | IN_PROGRESS |
| T5 | Integracja z uprawnionym źródłem i konsumentem | NOT_STARTED |

Wdrożenie nie wymaga nowej kolejki agentów ani serwera. Testy modeli/robotów są oddzielną bramką od walidacji dokumentacji. Release i Pages są osobno zatwierdzane.

## Najbliższe pakiety prac

**Wersja planu:** 1.1.0 · **Data:** 2026-12-03 · **Priorytet:** P2 (po źródle danych i benchmarku)

### Stan i dowody

[MSC-RGBT-P06](https://github.com/MatPomGit/msc-rgbt/blob/fd4657c81a05c4f9fb01bf51cd15b47de592e8f9/ROADMAP.md) planuje ocenę utrzymania tożsamości. Sama obecność `TrackObservation` nie potwierdza trackera ani danych.

### Następny pakiet prac

Dodano deterministyczne fixture generowane w testach, bez danych zewnętrznych. Kolejny pakiet: weryfikacja CI, dystrybucja Python (wheel/sdist i clean-install), następnie model ruchu i porównanie jakości identyfikatorów.

### Kryterium odbioru

Zapisać dokładne rewizje, polecenie i zakres faktycznie wykonanego testu. Walidacja sprzętu, zgoda na badanie i wydanie pozostają odrębnymi bramkami, jeśli dotyczą zadania.
