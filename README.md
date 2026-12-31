# lib-track

**Tracking:** wspólna biblioteka do śledzenia obiektów, osób, punktów i trajektorii w czasie. Celem jest utrzymywanie tożsamości śledzonego obiektu na podstawie kolejnych obserwacji, w 2D lub 3D, niezależnie od konkretnego silnika wizji, robota lub symulatora.

**Status: EXPERIMENTAL_TRACKING_2D / NOT_RELEASED.** Zaimplementowano `TrackObservation`, `TrackState` oraz `PointTracker2D`: deterministyczne kojarzenie punktów, lokalne ID i cykl active/lost/terminated. Opcjonalna predykcja stałej prędkości (CV) jest zaimplementowana; geometria 3D i historia trajektorii pozostają planowane. Pakiet można budować lokalnie z manifestu Python; biblioteka pozostaje niewydana.

## Moduły

| Moduł | Odpowiedzialność | Status |
| --- | --- | --- |
| [core](src/lib_track/core/README.md) | `TrackObservation` dla punktu 2D w pikselach; niemutowalny stan śledzenia | IMPLEMENTED / EXPERIMENTAL |
| [detections](src/lib_track/detections/README.md) | Normalizacja detekcji 2D/3D, punktów kluczowych i pomiarów | PLANNED |
| [association](src/lib_track/association/README.md) | Kojarzenie punktów według odległości i utrzymanie lokalnych ID | EXPERIMENTAL |
| [motion](src/lib_track/motion/README.md) | Predykcja CV; filtrowanie trajektorii planowane | EXPERIMENTAL |
| [geometry](src/lib_track/geometry/README.md) | Transformacje współrzędnych i fuzja źródeł | PLANNED |
| [trajectories](src/lib_track/trajectories/README.md) | Historia położeń, życia i zdarzeń ścieżki | PLANNED |
| [evaluation](src/lib_track/evaluation/README.md) | Ewaluacja jakości śledzenia | PLANNED |

`lib-track` obsługuje **tracking**, nie ogólne przetwarzanie obrazu (`lib-vis`), biosygnały i DSP (`lib-sig`), transport ROS2 (`lib-ros`) ani inferencję multimodalnych modeli (`lib-vlm`). `lib-eye` utrzymuje semantykę pomiarów spojrzenia; `lib-track` może udostępniać ogólne mechanizmy kojarzenia obserwacji bez kopiowania algorytmów okulograficznych.

Przykładowe zastosowania to analiza ruchu awatarów, śledzenie sylwetek i dłoni, analiza trajektorii obiektów robota oraz śledzenie plamki świetlnej. Istniejący projekt `alf-light-tracking` pozostaje właścicielem swojego zastosowania ROS2.

[Architektura](ARCHITECTURE.md) · [kontrakty](docs/contracts.md) · [testy](docs/testing.md) · [roadmap](docs/roadmap.md) · [prywatność](docs/privacy.md).

Kanoniczne eksperymentalne API 0.2.0 obejmuje `TrackObservation`, `TrackState` i `PointTracker2D` (Python 3.11+). Dostępne są testy syntetyczne, w tym przypadek przełączenia ID przy przecięciu ścieżek. Weryfikacja rzeczywistych odbiorców pozostaje otwarta. Build i clean-install są kontrolowane w CI dla konkretnego SHA. Instrukcja: [instalacja](docs/installation.md). Wydanie i witryna GitHub Pages nie są publikowane.

## Licencja

Kod własny i własna dokumentacja: [Apache-2.0](LICENSE). Materiały zewnętrzne zachowują własne warunki. Licencja nie oznacza zatwierdzonego wydania.
