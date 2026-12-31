# Architektura lib-track

`lib-track` zapewni dziedzinowo neutralną warstwę śledzenia w czasie: obserwacje z detektora → kojarzenie międzyklatkowe → filtr stanu ruchu → zarządzanie trajektoriami → ocena jakości.

```text
Camera / LiDAR / pose detector / ROS2 / synthetic observations
                       |
                  detections
                       |
                core + geometry
                       |
             association + motion
                       |
               trajectories
                       |
                 evaluation
                       |
          consumer (robot / XR / experiment)
```

Obserwacje są dostarczane przez konsumenta lub istniejące biblioteki. `lib-track` nie odczytuje kamer, nie uruchamia modeli detekcyjnych, nie steruje aktuatorami ani nie utrzymuje infrastruktury agenta. Własność generowania klatek ma `lib-vis`, transportu ROS2 `lib-ros`, interpretacji spojrzenia `lib-eye`, a kontraktów sprzętu prywatny `devices`.

Docelowy kontrakt wymaga jawnego identyfikatora strumienia, monotonicznego timestampu wraz z `clock_domain`, `frame_id`, jednostki pozycji, jawnej informacji o dostępności niepewności oraz przejść statusów tracku. Implementacja 0.2.0 obsługuje punktową geometrię 2D w pikselach oraz stany active/lost/terminated bez kowariancji, w obrębie jednej domeny zegara, ramki i strumienia. Brak kowariancji oznacza niepewność nieznaną, a kojarzenie pomiarów z różnych zegarów wymaga zweryfikowanej transformacji czasów. Funkcje wymagające kalibracji lub transformacji między układami odniesienia nie mogą jej domniemywać.

Moduł `src/lib_track/core/observation.py` zawiera obecnie eksperymentalne, importowalne API `TrackObservation`. Moduły `core/state.py` i `association/tracker.py` dostarczają niemutowalne migawki oraz zachłanne, deterministyczne kojarzenie według ostatniej zmierzonej pozycji. Opcjonalny model CV wykorzystuje dwa ostatnie pomiary do asocjacji, bez zmiany semantyki pozycji mierzonej. Pełna historia, metryki i obsługa 3D pozostają planowane. Szczegóły: [komponenty](docs/architecture/components.md), [przepływy](docs/architecture/data-flow.md), [kontrakt](docs/contracts.md) i [ADR-0004](docs/adr/0004-tracking-boundaries.md).
