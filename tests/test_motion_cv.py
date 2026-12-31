import unittest
import sys
import unittest
from dataclasses import FrozenInstanceError
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from lib_track.core.observation import TrackObservation
from lib_track.association.tracker import PointTracker2D
from lib_track.motion.constant_velocity import predict_position


def obs(t, x, name="a", stream="s"):
    return TrackObservation(name, stream, t, "clock", "frame", (x, 0))


def tracker(prediction=False):
    return PointTracker2D(stream_id="s", clock_domain="clock", frame_id="frame",
                          max_distance_px=5, use_motion_prediction=prediction)


class MotionTests(unittest.TestCase):
    def test_irregular_interval(self):
        self.assertEqual(predict_position(obs(0, 0), obs(2, 4), 5), (10, 0))

    def test_scope_and_time(self):
        with self.assertRaises(ValueError):
            predict_position(obs(0, 0), obs(1, 1, stream="other"), 2)
        with self.assertRaises(ValueError):
            predict_position(obs(1, 0), obs(1, 1), 2)
        with self.assertRaises(ValueError):
            predict_position(obs(0, 0), obs(1, 1), 0)

    def test_overflow_fallback(self):
        self.assertEqual(predict_position(obs(0, -1e308), obs(1, 1e308), 2),
                         (1e308, 0))

    def test_occlusion(self):
        for enabled in (False, True):
            tr = tracker(enabled)
            tr.update(0, [obs(0, 0)])
            tr.update(1, [obs(1, 4)])
            lost = tr.update(2, [])
            self.assertEqual(lost[0].position_px, (4, 0))
            result = tr.update(3, [obs(3, 12)])
            active = [s for s in result if s.status == "active"]
            self.assertEqual(active[0].track_id, 1 if enabled else 2)

    def test_crossing(self):
        for enabled in (False, True):
            tr = tracker(enabled)
            tr.update(0, [obs(0, 0, "a"), obs(0, 10, "b")])
            tr.update(1, [obs(1, 4, "a"), obs(1, 6, "b")])
            result = tr.update(2, [obs(2, 2, "b"), obs(2, 8, "a")])
            self.assertEqual(result[0].last_observation.observation_id,
                             "a" if enabled else "b")

    def test_invalid_frame_preserves_history(self):
        tr = tracker(True)
        tr.update(0, [obs(0, 0)])
        tr.update(1, [obs(1, 4)])
        with self.assertRaises(ValueError):
            tr.update(2, [obs(2, 8, stream="other")])
        self.assertEqual(tr.update(3, [obs(3, 12)])[0].track_id, 1)

    def test_termination(self):
        tr = tracker(True)
        tr.update(0, [obs(0, 0)])
        tr.update(1, [obs(1, 4)])
        for t in (2, 3, 4):
            result = tr.update(t, [])
        self.assertEqual(result[0].status, "terminated")
        self.assertEqual(tr.update(5, [obs(5, 20)])[0].track_id, 2)
