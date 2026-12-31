# Kontrakt śledzenia

**Status: EXPERIMENTAL / PARTIALLY_IMPLEMENTED / NOT_RELEASED.** Kanoniczne `contracts/api.json` rejestruje TrackObservation, TrackState i PointTracker2D.

| Typ | Status | Pola |
| --- | --- | --- |
| `TrackObservation` | IMPLEMENTED (eksperymentalny) | `observation_id: str`, `stream_id: str`, `timestamp_monotonic_s: float`, `clock_domain: str`, `frame_id: str`, `geometry_px: tuple[float, float]`, `confidence: float | None = None` |
| `TrackState` | IMPLEMENTED | `track_id: int`, `timestamp_monotonic_s`, `last_observation`, `missed_frames: int`, `status`, `position_px` (właściwość) |
| `PointTracker2D` | IMPLEMENTED | Konstruktor z zakresem strumienia, bramką odległości i limitem braków; `update(timestamp, observations)`, `tracks` |
| `TrackTrajectory` | PROPOSED | `track_id`, `states[]`, `start_s`, `end_s?`, `lifecycle_status` |
| `CoordinateFrame` | PROPOSED | `frame_id`, `units`, `transform_ref?`, `calibration_ref?` |
| `TrackingMetrics` | PROPOSED | `metric_name`, `value`, `definition`, `matching_policy`, `dataset_ref` |
| `TrackingError` | PROPOSED | `code`, `retryable`, `details?` |

`TrackObservation` przyjmuje dwuelementową krotkę współrzędnych `geometry_px` wyrażonych w pikselach, nie dowolną geometrię 2D/3D. Pola identyfikatorów muszą być niepustymi napisami. Znacznik czasu, obie współrzędne oraz niepusty `confidence` muszą być skończonymi liczbami typu `int` lub `float`, z wyłączeniem `bool`. Wartości całkowite przekraczające zakres konwersji na `float` są odrzucane przez `ValueError`. `confidence` może wynosić `None` (nieznana pewność) albo należeć do przedziału [0, 1]. Nie są normalizowane białe znaki identyfikatorów. Klasa używa `dataclass(frozen=True, slots=True)`, ale nie narzuca unikalności identyfikatorów ani monotonicznej kolejności pomiarów w strumieniu.

`timestamp_monotonic_s` reprezentuje sekundę w lokalnej domenie zegara `clock_domain` (zegar wraz z epoką), a nie czas wykonania inferencji. Obecny konstruktor sprawdza skończoność pojedynczej wartości, lecz nie weryfikuje zgodności zegarów ani kolejności kolejnych próbek. Samo `stream_id` nie ustanawia wspólnej domeny. Przyszłe kojarzenie obserwacji z różnych zegarów wymaga jawnej transformacji czasu, z uwzględnieniem offsetu, ewentualnego dryfu, przedziału ważności i tolerancji. Tracker odrzuca inną domenę jako TIMEBASE_MISMATCH. Mapowanie zegarów pozostaje planowane.

W aktualnym `TrackObservation` nie istnieje pole `measurement_covariance`. Nie wolno interpretować jego braku jako kowariancji zerowej ani przeliczać `confidence` na wariancję. W przyszłym rozszerzeniu niepewność będzie reprezentowana w jednostkach kwadratowych układu odniesienia i walidowana pod kątem wymiaru, symetrii i dodatniej półokreśloności. Brak pola covariance w TrackState oznacza niepewność nieznaną.

Tracker zgłasza ValueError z kodami INVALID_TIMESTAMP, TIMEBASE_MISMATCH, FRAME_MISMATCH, STREAM_MISMATCH, TIMESTAMP_MISMATCH, OUT_OF_ORDER, DUPLICATE_OBSERVATION i UNSUPPORTED_OBSERVATION. Typ TrackingError pozostaje planowany. Dzisiaj niepoprawne pola `TrackObservation` powodują `ValueError`. Brak transformacji 2D/3D i nie należy domniemywać kalibracji.

Wersja `0.2.0` jest eksperymentalnym kontraktem źródłowym, bez wydania pakietu. Zgodność `contracts/api.json`, `config/component.json` i `PROJECT_STATE.yaml` musi być utrzymywana. Niezgodne zmiany udostępnionego API wymagają aktualizacji wersji SemVer, opisu migracji i testów odbiorców, zgodnie z [AGENTS.md](../AGENTS.md).

## PointTracker2D

Konstruktor przyjmuje wyłącznie argumenty nazwane: stream_id, clock_domain, frame_id (niepuste napisy), max_distance_px (skończona dodatnia liczba) oraz max_missed_frames (nieujemny int, domyślnie 2) oraz use_motion_prediction (bool, domyślnie False). Każde update dostaje czas skończony, ściśle większy niż poprzedni, oraz listę lub krotkę TrackObservation o tym samym czasie i zakresie. Pusta klatka jest dozwolona. ID obserwacji są unikalne wewnątrz klatki; mogą powtarzać się między klatkami. Odrzucone wejście nie zmienia stanu.

Kandydaci włącznie do progu odległości euklidesowej w pikselach są porządkowani według (odległość, track_id, observation_id). Zachłanne dopasowanie jeden-do-jednego nie jest globalnie optymalne. Nowe track_id są przydzielane rosnąco według observation_id, lokalnie w instancji, od 1. Stan active oznacza dopasowanie lub nową obserwację, lost oznacza brak dopasowania, terminated następuje po przekroczeniu max_missed_frames. Track może wrócić z lost do active, a zakończony ID nie jest używany ponownie. update zwraca krotkę stanów uporządkowaną według ID, w tym zakończone tylko w bieżącej klatce; tracks zwraca bieżące active/lost. TrackState jest niemutowalną migawką wyjściową; bezpośrednia konstrukcja nie jest walidatorem wejścia. position_px zawsze wskazuje ostatni pomiar, także przy lost. Confidence nie uczestniczy w koszcie. Domyślnie tracker używa ostatniego pomiaru. Opcjonalny CV ekstrapoluje z dwóch ostatnich dopasowanych pomiarów do czasu bieżącej klatki, również po okluzji. Przy braku historii lub nieskończonym wyniku obliczeń używa ostatniej pozycji. Kowariancja pozostaje nieznana. Żaden tryb nie gwarantuje zachowania ID przy skrzyżowaniach. Złożoność O(T·D log(T·D)) w najgorszym przypadku, pamięć O(T·D); praca sekwencyjna, brak gwarancji thread-safety i brak trwałego zapisu.
