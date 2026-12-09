# Kompatybilność

| Środowisko | Zakres | Status |
| --- | --- | --- |
| Python 3.11 / Linux | Testy źródłowe, wheel/sdist, clean-install, import i smoke | Wynik według exact SHA w CI |
| Python >3.11 / Windows | Import i testy syntetyczne | NOT_RUN |
| OpenCV / NumPy / SciPy | Potencjalne adaptery | NOT_RUN |
| ROS2, Unity, Unreal, kamery i roboty | Integracja odbiorcy | NOT_RUN |

API TrackObservation zachowano. Pakiet deklaruje Python >=3.11 i nie zawiera zależności runtime. Brak potwierdzonego wsparcia sprzętowego i odbiorców.
