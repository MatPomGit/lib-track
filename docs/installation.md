# Instalacja

Python 3.11+. Pakiet źródłowy jest eksperymentalny i niewydany. Z katalogu repozytorium na Linux:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --no-deps build==1.2.2.post1 setuptools==80.9.0 wheel==0.45.1 packaging==25.0 pyproject-hooks==1.2.0
python -m build --no-isolation
python -m venv /tmp/lib-track-venv
/tmp/lib-track-venv/bin/python -m pip install --no-index --no-deps dist/*.whl
/tmp/lib-track-venv/bin/python -m pip check
/tmp/lib-track-venv/bin/python -I scripts/verify_package.py "$PWD" "$PWD/dist"
```

Użyj pustego katalogu dist i nowego venv dla każdego testu. CI korzysta z osobnych katalogów tymczasowych i wykonuje weryfikację poza drzewem źródeł. Import: lib_track.core.observation.TrackObservation, lib_track.core.state.TrackState, lib_track.association.tracker.PointTracker2D. Brak zależności runtime. Pobranie narzędzi budowania wymaga dostępu do indeksu lub wcześniej przygotowanego magazynu wheel. Publikacja i weryfikacja odbiorców pozostają odrębnymi bramkami.
