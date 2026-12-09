# Dystrybucja

Pakiet Python lib-track, źródła w src/lib_track/. Manifest pyproject.toml określa wersję 0.2.0 i PEP 517 backend setuptools. CI buduje sdist, wheel z sdist oraz instaluje wheel w pustym venv; weryfikuje import kontraktu, zawartość, licencję i sumy SHA-256. Brak zależności runtime i publikacji. Dowód wymaga logu CI dla exact SHA.

Przed wydaniem: niezależna recenzja, audyt licencji i supply chain, testy odbiorców, autoryzacja dystrybucji. Integracje sprzętowe i Pages mają odrębne bramki.
