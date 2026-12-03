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

**Wersja planu:** 1.0.0 · **Data:** 2026-12-03 · **Priorytet:** P1 (kolejny etap po P0)
**Szacunek:** 3–4 PR do odbioru zaplanowanego zakresu. To liczba pakietów pracy, nie procent gotowości ani gwarancja wydania.

### Punkt wyjścia

Jest walidowany `TrackObservation` 2D; własna roadmapa potwierdza brak stanu ścieżki, asocjacji i dystrybucji.

Wersja źródłowa zapisana w metadanych: `0.1.0`.

Źródła: [main f293b6225e](https://github.com/MatPomGit/lib-track/commit/f293b6225e356dd46709d94f6165735db7f8049f) · [README](https://github.com/MatPomGit/lib-track/blob/f293b6225e356dd46709d94f6165735db7f8049f/README.md) · [PROJECT_STATE.yaml](https://github.com/MatPomGit/lib-track/blob/f293b6225e356dd46709d94f6165735db7f8049f/PROJECT_STATE.yaml) · [kod](https://github.com/MatPomGit/lib-track/blob/f293b6225e356dd46709d94f6165735db7f8049f/src/lib_track/core/observation.py).

### Kolejność realizacji

1. **Pierwsze zadanie.** Uzgodnić `TrackState`, domenę zegara, układ klatki i cykl życia ścieżki. Dopisać deterministyczne kojarzenie punktów 2D z bramką odległości i jawnym rozstrzyganiem remisów.
2. **Weryfikacja.** Przetestować opóźnione i brakujące obserwacje, powtórzenia ID oraz oczekiwane zmiany ID na krótkich trajektoriach ze znaną prawdą odniesienia.
3. **Odbiór i dalszy zakres.** Zbudować pakiet i uruchomić scenariusz z `lib-vis`, gdy adapter obu kontraktów będzie gotowy. Predykcję i 3D odłożyć do zgłoszonej potrzeby.

### Kryterium zamknięcia

Pakiet albo minimalny przepływ offline zweryfikowany poza checkoutem, udokumentowane testy na docelowym SHA i jeden opisany przypadek użycia. Walidacja urządzenia wyłącznie tam, gdzie jest wymagana przez zakres. Stabilne wydanie wymaga dodatkowo niezależnej recenzji, licencji, zgodności kontraktu, autoryzacji oraz testu instalacji wydanego artefaktu.
