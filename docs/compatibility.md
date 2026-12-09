# Kompatybilność

| Środowisko | Zakres | Status |
| --- | --- | --- |
| Python 3.11 / Linux | TrackObservation, TrackState, PointTracker2D | Testy źródłowe; wynik według exact SHA w CI |
| Python >3.11 / Windows | Import i testy syntetyczne | NOT_RUN |
| OpenCV / NumPy / SciPy | Potencjalne adaptery | NOT_RUN |
| ROS2, Unity, Unreal, kamery i roboty | Integracja odbiorcy | NOT_RUN |

API TrackObservation zachowano. Brak manifestu pakietu i testów clean-install. Nowy kod korzysta z biblioteki standardowej. Brak potwierdzonego wsparcia sprzętowego.
