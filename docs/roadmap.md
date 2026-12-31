# Roadmap lib-track

| Etap | Wynik | Status |
| --- | --- | --- |
| T0 | Architektura, moduły, kontrakt, granice | IN_PROGRESS |
| T1 | Core: `TrackObservation` zaimplementowany; stan ścieżki zaimplementowany | IMPLEMENTED |
| T2 | Bazowa asocjacja 2D zaimplementowana, opcjonalny CV zaimplementowany; testy oczekują weryfikacji | IN_PROGRESS |
| T3 | Trajektorie, geometria i ocena jakości | NOT_STARTED |
| T4 | Fixture i testy syntetyczne bazowego trackera dodane; szersza ewaluacja planowana | IN_PROGRESS |
| T5 | Integracja z uprawnionym źródłem i konsumentem | NOT_STARTED |

Wdrożenie nie wymaga nowej kolejki agentów ani serwera. Testy modeli/robotów są oddzielną bramką od walidacji dokumentacji. Release i Pages są osobno zatwierdzane.

## Najbliższe pakiety prac

**Wersja planu:** 1.2.0 · **Data:** 2026-12-09 · **Priorytet:** P2 (po źródle danych i benchmarku)

### Stan i dowody

[MSC-RGBT-P06](https://github.com/MatPomGit/msc-rgbt/blob/fd4657c81a05c4f9fb01bf51cd15b47de592e8f9/ROADMAP.md) planuje ocenę utrzymania tożsamości. Sama obecność `TrackObservation` nie potwierdza trackera ani danych.

### Następny pakiet prac

Dodano deterministyczne fixture generowane w testach, bez danych zewnętrznych. Dodano manifest Python i automatyczną bramkę wheel/sdist, clean-install oraz test zainstalowanego API. Wyniki dla aktualnego SHA są rejestrowane w CI. Dodano opcjonalny CV i syntetyczne porównania identyfikatorów; wyniki testów wymagają weryfikacji na dokładnym SHA.

### Kryterium odbioru

Zapisać dokładne rewizje, polecenie i zakres faktycznie wykonanego testu. Walidacja sprzętu, zgoda na badanie i wydanie pozostają odrębnymi bramkami, jeśli dotyczą zadania.
