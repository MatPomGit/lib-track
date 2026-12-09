# Instalacja

Eksperymentalne moduły TrackObservation, TrackState i PointTracker2D są dostępne ze źródeł. Pakiet dystrybucyjny i manifest pyproject.toml pozostają planowane.

Python 3.11+, testy źródłowe:

```bash
python -m unittest discover -s tests -v
```

Testy dodają src/ do ścieżki modułów; nie potwierdzają instalowalności. Wydanie wymaga PEP 517/518, wheel/sdist, clean-install, testu importu, przeglądu licencji i zależności.
