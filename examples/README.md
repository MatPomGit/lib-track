# Przykłady

Dane syntetyczne. Z katalogu repozytorium: PYTHONPATH=src python, następnie:

```python
from lib_track.association.tracker import PointTracker2D
from lib_track.core.observation import TrackObservation

tracker = PointTracker2D(stream_id="cam", clock_domain="clock",
                         frame_id="image", max_distance_px=5)
for t in range(3):
    point = TrackObservation(str(t), "cam", t, "clock", "image", (t, 0))
    states = tracker.update(t, [point])
    assert states[0].track_id == 1
```

Testy syntetyczne znajdują się w tests/test_tracker.py. Integracja rzeczywistego odbiorcy pozostaje planowana.
